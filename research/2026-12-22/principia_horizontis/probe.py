"""Exact boundary-fibre and zero-origin BBP rival construction.

Only the binary64 comparison uses host float. All proofs' finite receipts
use Fraction, including the moment constraints and ties-even quantizer.
"""
from fractions import Fraction as Q
from math import factorial, comb, isfinite, inf
from pathlib import Path
from hashlib import sha256
import importlib.util
import json

_path = Path(__file__).resolve().parents[2]/"2026-12-21/principia_frontis/probe.py"
_spec = importlib.util.spec_from_file_location("horizon_front", _path)
front = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(front)


def trim(a):
    a = list(map(Q, a))
    while len(a)>1 and a[-1]==0:
        a.pop()
    return a


def add(a,b):
    c=[Q(0)]*max(len(a),len(b))
    for i,x in enumerate(a):
        c[i]+=x
    for i,x in enumerate(b):
        c[i]+=x
    return trim(c)


def mul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                c[i+j]+=x*y
    return trim(c)


def scale(a,c):
    return trim([Q(c)*x for x in a])


def power_one_minus(k):
    return [Q((-1)**j*comb(k,j)) for j in range(k+1)]


def jet_in_u(k):
    # R(1-u)=u/(1+2u+2u^3-u^4).
    d=[1,2,0,2,-1]
    a=[]
    for j in range(k+1):
        a.append(Q(j==1)-sum(d[i]*a[j-i] for i in range(1,min(j,4)+1)))
    return a


def from_u(a):
    r=[Q(0)]
    for k,c in enumerate(a):
        if c:
            r=add(r,scale(power_one_minus(k),c))
    return r


def basis(n):
    # f_0=1; f_j=t^(8(j-1))*(16-t^8).
    out=[[Q(1)]]
    for j in range(1,n+1):
        f=[Q(0)]*(8*j+1)
        f[8*(j-1)]=Q(16)
        f[8*j]=Q(-1)
        out.append(f)
    return out


def moment(a, shift=0):
    return sum((x/Q(i+shift+1) for i,x in enumerate(a)),Q())


def beta(a,b):
    return Q(factorial(a)*factorial(b),factorial(a+b+1))


def gram(f,g,k,lower=-1):
    # Independent analytic moment formula, not expanded polynomial integration.
    return sum((a*b*beta(i+j+lower+1,k+1) for i,a in enumerate(f) if a
                for j,b in enumerate(g) if b), Q())


def solve(A,b):
    """Exact Gauss-Jordan; reject singular systems."""
    n=len(b)
    rows=[list(map(Q,r))+[Q(y)] for r,y in zip(A,b)]
    for i in range(n):
        p=next(j for j in range(i,n) if rows[j][i])
        rows[i],rows[p]=rows[p],rows[i]
        c=rows[i][i]
        rows[i]=[x/c for x in rows[i]]
        for j in range(n):
            if j!=i and rows[j][i]:
                c=rows[j][i]
                rows[j]=[x-c*y for x,y in zip(rows[j],rows[i])]
    return [r[-1] for r in rows]


def jet_at_zero(k):
    # R(t)=(1-t)/(4-4t+2t^3-t^4).
    d=[4,-4,0,2,-1]
    a=[]
    for j in range(k+1):
        a.append((Q(j==0)-Q(j==1)-sum(d[i]*a[j-i]
                 for i in range(1,min(j,4)+1)))/4)
    return a


def hermite(k,lower):
    j=from_u(jet_in_u(k))
    w=power_one_minus(k+1)
    c=[]
    for i,a in enumerate(jet_at_zero(lower)):
        c.append(a-(j[i] if i<len(j) else 0)-sum(w[l]*c[i-l]
                   for l in range(1,min(i,len(w)-1)+1)))
    return add(j,mul(w,c)) if c else j


def weight(k,lower):
    return [Q(0)]*(lower+1)+power_one_minus(k+1)


def rival(n,k,target,baseline=None,lower=-1,return_c=False):
    """Polynomial R* with identical endpoint jets, first N literal BBP
       pulses, and exact rational period target. No pi digits or float fit."""
    if n<0 or k<0 or lower< -1:
        raise ValueError("negative history or jet")
    f=basis(n)
    j=hermite(k,lower) if baseline is None else trim(baseline)
    if [jet_coeff(j,l) for l in range(k+1)]!=jet_in_u(k):
        raise ValueError("baseline lacks the marked upper jet")
    if any((j[i] if i<len(j) else 0)!=v for i,v in enumerate(jet_at_zero(lower))):
        raise ValueError("baseline lacks the marked lower jet")
    targets=[Q(target)]+[front.force(i) for i in range(1,n+1)]
    b=[y-moment(mul(j,g)) for y,g in zip(targets,f)]
    G=[[gram(g,h,k,lower) for h in f] for g in f]
    c=solve(G,b)
    correction=[Q(0)]
    for a,g in zip(c,f):
        correction=add(correction,scale(g,a))
    r=add(j,mul(weight(k,lower),correction))
    return (r,c) if return_c else r


def quotient(a,b):
    """Exact polynomial division with remainder check."""
    a=trim(a)
    b=trim(b)
    q=[Q(0)]*max(1,(len(a)-len(b)+1))
    while a!=[0] and len(a)>=len(b):
        k=len(a)-len(b)
        c=a[-1]/b[-1]
        q[k]=c
        for i,v in enumerate(b):
            a[k+i]-=c*v
        a=trim(a)
    if a!=[0]:
        raise ValueError("nonzero polynomial remainder")
    return trim(q)


def close_rival(n,k,lower,tol=Q(1,32),max_terms=500):
    """Constructive certified weighted approximation, no float estimate."""
    D=list(map(Q,[4,-4,0,2,-1]))
    j=hermite(k,lower)
    w=weight(k,lower)
    Hnum=quotient(add([1,-1],scale(mul(D,j),-1)),w)
    Hnorm=sum(map(abs,Hnum),Q())
    fs=basis(n)
    # Bound amplification in the exact Gram solve, from inverse columns.
    G=[[gram(g,h,k,lower) for h in fs] for g in fs]
    fn=[sum(map(abs,f),Q()) for f in fs]
    amp=Q()
    for i in range(n+1):
        c=solve(G,[Q(i==l) for l in range(n+1)])
        amp+=fn[i]*sum((abs(a)*m for a,m in zip(c,fn)),Q())
    M=0
    tail=Hnorm*Q(3,4)
    while (1+2*amp)*tail>tol/2:
        M+=1
        tail*=Q(3,4)
        if M>max_terms:
            raise ValueError("declared approximation budget exceeded")
    bits=1
    while (1+amp)/2**bits>tol/2:
        bits+=1
    ratio=add([1],scale(D,Q(-1,4)))
    summand=[Q(1)]
    s=[Q(1)]
    for _ in range(M):
        summand=mul(summand,ratio)
        s=add(s,summand)
    base=add(j,mul(w,mul(Hnum,scale(s,Q(1,4)))))
    target=Q((moment(base)*2**bits).__floor__(),2**bits)
    r,c=rival(n,k,target,baseline=base,lower=lower,return_c=True)
    bound=tail+sum((abs(a)*m for a,m in zip(c,fn)),Q())
    assert bound<=tol
    return r,target,bound,M,bits


def jet_coeff(a,k):
    # Coefficient of u^k in R(1-u), by binomial theorem.
    return (-1)**k*sum((v*comb(i,k) for i,v in enumerate(a) if i>=k),Q())


def pulse(a,n):
    return 16*moment(a,8*(n-1))-moment(a,8*n)


def iterate(a,n):
    u=Q()
    for j in range(1,n+1):
        u=16*u+pulse(a,j)
    return u


def native_period_dyadic(bits=16,n=8):
    u=Q()
    for j in range(1,n+1):
        u=16*u+front.force(j)
    a=u/16**n
    return Q((a*2**bits).__floor__(),2**bits)


def pow2(e):
    return Q(2**e) if e>=0 else Q(1,2**(-e))


def floorlog2(x):
    if x<=0:
        raise ValueError("positive only")
    e=x.numerator.bit_length()-x.denominator.bit_length()
    return e if x>=pow2(e) else e-1


def round_binary(x,p):
    """Unbounded exponent, p significand bits, ties to even."""
    x=Q(x)
    if not x:
        return x
    if x<0:
        return -round_binary(-x,p)
    e=floorlog2(x)
    q=pow2(e-p+1)
    return q*round(x/q)


def dist(x):
    x=x%1
    return min(x,1-x)


def float_from_q(x):
    try:
        return float(x)
    except OverflowError:
        return inf if x>0 else -inf


def precision_audit(nmax=258):
    U,_=front.native(nmax)
    first_integral=None
    first_overflow=None
    selected=[]
    mismatched=0
    for n in range(1,nmax+1):
        x=U[n]/16
        w=round_binary(x,53)
        fl=float_from_q(x)
        assert floorlog2(x)==4*n-7
        if isfinite(fl):
            assert Q(fl)==w
            if w.denominator==1 and first_integral is None:
                first_integral=n
            if n>=15:
                assert w.denominator==1
                mismatched+=front.z(n)!=0
        elif first_overflow is None:
            first_overflow=n
        if n in (13,14,15,16,17,30,257,258):
            selected.append(dict(n=n,exact_exponent=floorlog2(x),
                exact_binary_label=front.z(n),rounded_integer=w.denominator==1,
                circle_error=float(dist(x-w)),finite=isfinite(fl)))
    return dict(first_guaranteed_grid_integer=15,
                first_observed_integer=first_integral,
                first_binary64_overflow=first_overflow,
                nonzero_native_binary_labels_erased=mismatched,selected=selected)


def polynomial_audit(n,k,target,lower=-1):
    a=rival(n,k,target,lower=lower)
    actual=[pulse(a,j) for j in range(1,n+1)]
    assert actual==[front.force(j) for j in range(1,n+1)]
    assert moment(a)==target
    assert [jet_coeff(a,j) for j in range(k+1)]==jet_in_u(k)
    assert all((a[j] if j<len(a) else 0)==v for j,v in enumerate(jet_at_zero(lower)))
    # Independently compute recurrence and geometric-series primitive residual.
    tick=max(n+2,12)
    tail=moment(a,8*tick)
    U=iterate(a,tick)
    assert 16**tick*target-U==tail
    assert 16**(tick-1)*target%1==0
    assert dist(U/16)==dist(tail/16)
    return dict(history=n,upper_jet=k,lower_jet=lower,degree=len(a)-1,target=str(target),
                coefficient_sha256=sha256("|".join(map(str,a)).encode()).hexdigest(),
                next_pulse_equal=pulse(a,n+1)==front.force(n+1),
                verification_tick=tick,phase_distance=float(dist(U/16)),
                tail_distance=float(dist(tail/16)))


def diagnostic():
    target=native_period_dyadic()
    r,dyad,bound,M,bits=close_rival(2,2,2)
    assert moment(r)==dyad
    assert all(pulse(r,i)==front.force(i) for i in (1,2))
    assert [jet_coeff(r,j) for j in range(3)]==jet_in_u(2)
    assert r[:3]==jet_at_zero(2)
    close=dict(history=2,upper_jet=2,lower_jet=2,degree=len(r)-1,target=str(dyad),
               certified_weighted_error=float(bound),error_fraction_sha256=sha256(str(bound).encode()).hexdigest(),
               terms=M+1,target_bits=bits)
    return dict(nonnormal_rivals=[polynomial_audit(n,k,target)
                for n,k in ((0,0),(1,1),(3,3),(6,4),(8,7))],
                two_endpoint_rival=polynomial_audit(5,4,target,lower=3),
                certified_close_rival=close, precision_horizon=precision_audit(),
                scope="Exact finite controls; no claim of native residual cancellation or pi normality")


if __name__=="__main__":
    print(json.dumps(diagnostic(),indent=2,sort_keys=True))
