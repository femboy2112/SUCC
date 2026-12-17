#!/usr/bin/env python3
"""Rigorous finite scaling-clock/Weil contact probes, entirely rational intervals.

No zero positions, no floating point sign certificates, no RH assumption.
Independent exact dyadic interval implementation; source log/inverse-sqrt
intervals imported from the established certificate (read-only).
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import isqrt, factorial
from functools import lru_cache
import json
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
from observational_succ.source_prime_certificates import (
    rational_log_integer, rational_inverse_sqrt,
)

S=1<<96


def ceil(a,b):
    return -(-a//b)


@dataclass(frozen=True)
class I:
    lo: int
    hi: int
    def __post_init__(self):
        assert self.lo <= self.hi
    @classmethod
    def bounds(cls,a,b):
        a,b=Q(a),Q(b)
        return cls(a.numerator*S//a.denominator,ceil(b.numerator*S,b.denominator))
    @classmethod
    def of(cls,a):
        return a if isinstance(a,I) else cls.bounds(a,a)
    def __add__(self,b):
        b=I.of(b)
        return I(self.lo+b.lo,self.hi+b.hi)
    __radd__=__add__
    def __neg__(self):
        return I(-self.hi,-self.lo)
    def __sub__(self,b):
        return self+-I.of(b)
    def __rsub__(self,b):
        return I.of(b)+-self
    def __mul__(self,b):
        b=I.of(b)
        v=[a*c for a in (self.lo,self.hi) for c in (b.lo,b.hi)]
        return I(min(v)//S,ceil(max(v),S))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=I.of(b)
        assert not b.lo<=0<=b.hi
        vals=[Q(a,c) for a in (self.lo,self.hi) for c in (b.lo,b.hi)]
        return I.bounds(min(vals),max(vals))
    def __rtruediv__(self,b):
        return I.of(b)/self
    def sqrt(self):
        assert self.lo>=0
        lo=isqrt(self.lo*S)
        hi=isqrt(self.hi*S)
        return I(lo,hi+(hi*hi!=self.hi*S))
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        a=I.of(1)
        b=self
        while n:
            if n%2:a=a*b
            b=b*b
            n//=2
        return a
    def interval(self):
        return [str(Q(self.lo,S)),str(Q(self.hi,S))]
    def display(self,places=8):
        d=10**places
        a=self.lo*d//S;b=ceil(self.hi*d,S)
        def s(x):
            return ('-' if x<0 else '')+str(abs(x)//d)+'.'+str(abs(x)%d).zfill(places)
        return [s(a),s(b)]
    def absupper(self):
        return Q(max(abs(self.lo),abs(self.hi)),S)


@lru_cache(None)
def logint(n):
    a=rational_log_integer(n,terms=48)
    return I.bounds(a.lower,a.upper)


@lru_cache(None)
def invsqrt(n):
    a=rational_inverse_sqrt(n,places=25)
    return I.bounds(a.lower,a.upper)


def log_ratio(x):
    # 1<=x<=2; positive atanh series with certified tail.
    assert 1<=x<=2
    y=(x-1)/(x+1)
    v=sum((2*y**(2*j+1)/Q(2*j+1) for j in range(48)),Q(0))
    err=2*y**97/(97*(1-y*y))
    return I.bounds(v,v+err)


def atan(x):
    n=30
    v=sum(((-1)**k*x**(2*k+1)/Q(2*k+1) for k in range(n)),Q(0))
    e=x**(2*n+1)/Q(2*n+1)
    return I.bounds(v,v+e)  # even number of terms ends negative


@lru_cache(None)
def gamma_constant():
    pi=16*atan(Q(1,5))-4*atan(Q(1,239))
    assert 3*S<pi.lo<pi.hi<4*S
    lnpi=I(log_ratio(Q(pi.lo,2*S)).lo,log_ratio(Q(pi.hi,2*S)).hi)+logint(2)
    # 1/[2(n+1)] < H_n-log n-gamma < 1/(2n) by midpoint/trapezoid bounds.
    n=4096
    hn=sum((I.of(Q(1,k)) for k in range(1,n+1)),I.of(0))
    euler=hn-logint(n)+I.bounds(-Q(1,2*n),-Q(1,2*(n+1)))
    return -euler-pi/2-3*logint(2)-lnpi


@lru_cache(None)
def exponential(x):
    x=Q(x)
    if x<0:
        if x<=-100:
            return I.bounds(0,Q(1,2)**int(-x))  # e>2, rigorous.
        return 1/exponential(-x)
    if x>8:
        m=ceil(x.numerator,4*x.denominator)
        return exponential(x/m)**m
    v=t=Q(1)
    for k in range(1,61):
        t=t*x/k;v+=t
    nxt=t*x/61
    return I.bounds(v,v+nxt/(1-x/62))


def round_log(p,h):
    a=logint(p)/h+Q(1,2)
    lo=a.lo//S;hi=a.hi//S
    if lo!=hi:raise ValueError("unresolved rounding cell")
    return lo


def primes(n):
    return [p for p in range(2,n+1)
            if all(p%d for d in range(2,isqrt(p)+1))]


def orbit_trace(L,r):
    # Independent exact finite permutation trace, not the divisibility formula.
    return sum((j+r)%L==j for j in range(L))


def source_contacts(h,M,*,fake6=False,weight2=Q(1),phase2=0,wrong_half=False):
    # e<3, so p<=exp((M+1)h) implies p<=3^ceil((M+1)h).
    x=(M+1)*h
    horizon=3**ceil(x.numerator,x.denominator)
    assert horizon<=10000 and h<Q(1,4)
    out={}
    marks={}
    for p in primes(horizon)+([6] if fake6 else []):
        L=round_log(p,h)+(phase2 if p==2 else 0)
        assert L>0
        assert all(orbit_trace(L,r)==(L if r%L==0 else 0)
                   for r in (-L,-1,0,1,L,L+1))
        if L>M:continue
        r=1/I.of(p) if wrong_half else invsqrt(p)
        w=logint(p)*(weight2 if p==2 else 1)
        for k in range(1,M//L+1):
            j=k*L
            out[j]=out.get(j,I.of(0))+w*r**k
            marks.setdefault(j,[]).append([p,k])
    return out,marks,horizon


@lru_cache(None)
def gamma_partial(h,K,k):
    # H on normalized delta basis; infinite-line discrete resolvent.
    delta=I.of(int(k==0))
    acc=gamma_constant()*delta
    h2=h*h
    for n in range(K):
        a=Q(4*n+1,2)
        b=2+a*a*h2
        disc=I.of(b*b-4).sqrt()
        # reciprocal form avoids subtraction cancellation for large a.
        rho=2/(I.of(b)+disc)
        green=I.of(h2)/disc*rho**k
        acc+=2/a*(delta-a*a*green)
    return acc


def gamma_ladder(h,K,k):
    acc=gamma_partial(h,K,k)
    h2=h*h
    # rigorous all-ladder remainder via L_h and PSD Cauchy-Schwarz.
    a=Q(4*K+1,2)
    tail=2/h2*(2/a**3+1/(2*a*a))
    # All terms off diagonal are negative; diagonal terms nonnegative.
    return acc+(I.bounds(0,tail) if k==0 else I.bounds(-tail,0))


def complete_gram(h,K,indices,**mutation):
    M=max(indices)-min(indices)
    bank,marks,horizon=source_contacts(h,M,**mutation)
    mat=[]
    for i in indices:
        row=[]
        for j in indices:
            k=abs(i-j)
            pole=h*(exponential(k*h/2)+exponential(-k*h/2))
            row.append(pole+gamma_ladder(h,K,k)-bank.get(k,I.of(0)))
        mat.append(row)
    # Return complete source, never output a prime-only sign as Weil sign.
    return mat,marks,horizon


def gersh_lower(A):
    return min(Q(row[i].lo,S)-sum(v.absupper() for j,v in enumerate(row) if j!=i)
               for i,row in enumerate(A))


CORR=tuple(map(Q,["2048/3003","0","-512/385","0","128/105","0",
                 "-32/35","16/35","0","-4/105","0","1/385","0","-1/12012"]))
ENERGY=Q(1024,385)


def evaluate_corr(x):
    ans=I.of(0)
    for c in reversed(CORR):ans=ans*x+c
    return ans


def integral_corr(a):
    """Exact polynomial-exponential antiderivative, rational enclosures."""
    a=Q(a)
    if not a:
        return I.of(sum((c*2**(k+1)/Q(k+1) for k,c in enumerate(CORR)),Q(0)))
    e=exponential(-2*a)
    s=I.of(0); series=Q(0)
    for k,c in enumerate(CORR):
        series+=(2*a)**k/Q(factorial(k))
        if c:
            s+=c*Q(factorial(k))/a**(k+1)*(1-e*series)
    return s


def continuum_pin(K=2048):
    # Direct real-space evaluator independent of the discrete Green function.
    c0=CORR[0]
    pole=2*(integral_corr(Q(1,2))+integral_corr(Q(-1,2)))
    arch=gamma_constant()*c0
    prime=I.of(0)
    for k in range(K):
        a=Q(4*k+1,2)
        arch+=2*c0/a-2*integral_corr(a)
    for p in primes(9):
        k=1
        while (x:=k*logint(p)).lo<=2*S:
            assert x.hi<2*S
            prime+=2*logint(p)*invsqrt(p)**k*evaluate_corr(x)
            k+=1
    a=Q(4*K+1,2)
    tail=ENERGY*(2/a**3+1/(2*a*a))
    arch+=I.bounds(0,tail)
    return dict(K=K,derivative_energy=str(ENERGY),tail_upper=I.of(tail).display(12),
        pole=pole.display(12),arch=arch.display(12),prime=prime.display(12),
        value=(pole+arch-prime).display(12))


def source_contacts_linear(h,M):
    # A separate two-neighbor contact compiler. Retains original p,k mark and
    # exact weights but does not claim the two-tap translation is unitary.
    horizon=3**ceil(((M+1)*h).numerator,((M+1)*h).denominator)
    bank={}
    for p in primes(horizon):
        ell=logint(p)
        r=invsqrt(p)
        k=1
        while True:
            x=k*ell/h
            if x.lo//S>M:break
            j=x.lo//S
            assert j==x.hi//S and j>0
            t=x-j
            w=ell*r**k
            bank[j]=bank.get(j,I.of(0))+w*(1-t)
            bank[j+1]=bank.get(j+1,I.of(0))+w*t
            k+=1
    return bank


def sampled_fixed_pin(h,K,linear=False):
    """Fixed compact C^2/H^1 polynomial bump; scalar all-ladder tail."""
    n=int(1/h)
    assert n*h==1
    f={j:(1-(j*h)**2)**3 for j in range(-n+1,n)}
    # h weighted samples; correlation exact rational and symmetric.
    M=2*(n-1)
    bank,marks,horizon=source_contacts(h,M)
    if linear:bank=source_contacts_linear(h,M)
    pole=arch=prime=I.of(0)
    for k in range(M+1):
        corr=h*sum((x*f.get(j+k,0) for j,x in f.items()),Q(0))
        if not corr:continue
        factor=(1 if k==0 else 2)*corr
        pole+=factor*h*(exponential(k*h/2)+exponential(-k*h/2))
        arch+=factor*gamma_partial(h,K,k)
        prime+=factor*bank.get(k,I.of(0))
    energy=sum(((f.get(j+1,0)-f.get(j,0))**2/h for j in range(-n,n)),Q(0))
    a=Q(4*K+1,2)
    tail=energy*(2/a**3+1/(2*a*a))
    arch+=I.bounds(0,tail)
    return dict(h=str(h),K=K,linear=linear,source_horizon=horizon,
                derivative_energy=str(energy),
                tail_upper=I.of(tail).display(),
                pole=pole.display(),arch=arch.display(),prime=prime.display(),
                full_discrete_value=(pole+arch-prime).display())


def run():
    traces=0
    # Subdivision-invariant primitive orbit traces, including negative windings.
    for L in (2,3,7,11,32,79):
        for r in range(-3*L,3*L+1):
            assert orbit_trace(L,r)==(L if r%L==0 else 0)
            traces+=1
    h=Q(1,128); K=512
    labels=[0,round_log(2,h),round_log(3,h),round_log(6,h)]
    a,marks,horizon=complete_gram(h,K,labels)
    fake,badmarks,_=complete_gram(h,K,labels,fake6=True)
    assert [6,1] in badmarks[labels[-1]]
    assert [6,1] not in marks.get(labels[-1],[])
    genuine_bound=gersh_lower(a)
    fake_bound=gersh_lower(fake)
    # Tests distinguish source authenticity from positive finite Gram signs.
    assert genuine_bound>0 and fake_bound>0
    # Exact cancellation of the arch/pole when comparing source-only channels.
    source,_,_=source_contacts(h,labels[-1])
    mutant,_,_=source_contacts(h,labels[-1],fake6=True)
    delta=-(mutant[labels[-1]]-source.get(labels[-1],I.of(0)))
    expect=-logint(6)*invsqrt(6)
    assert not(delta.hi<expect.lo or expect.hi<delta.lo) and delta.hi<0
    weighted,_,_=source_contacts(h,labels[-1],weight2=Q(3,2))
    shifted,shiftmarks,_=source_contacts(h,labels[-1],phase2=1)
    wrong,_,_=source_contacts(h,labels[-1],wrong_half=True)
    k=labels[1]
    assert (weighted[k]-source[k]).lo>0
    assert (source[k]-shifted.get(k,I.of(0))).lo>0
    assert [2,1] in shiftmarks[k+1]
    assert (source[k]-wrong[k]).lo>0
    # Alternative non-Euler formal Dirichlet log: zeta(s)(1+6^(-s)).
    # In the same finite window first changed mark +log 6/sqrt 6;
    # higher composite powers outside this window. No claimed global FE.
    assert 2*round_log(6,h)>labels[-1]
    # pole-balancing multiplier: exact q=16 examples using h=log 2/m,
    # q^{r/2}=4^r and e^{h r/2}=2^{r/(2m)} at r=2m L.
    balances=[]
    for m in (1,2,4,8,16,32):
        r=2*m
        w=Q(2,1)+Q(1,2)
        w/=Q(4)**r+Q(1,4)**r
        assert (Q(4)**r+Q(1,4)**r)*w==Q(5,2)
        balances.append([m,str(w)])
    # Genuine Euler vs genuine Davenport-Heilbronn type completion, matched
    # odd Gamma^2, conductor 25, self-reciprocity; exact mod-5 coefficients.
    # chi(2)=i, epsilon=Gauss/(i sqrt(5)), Re epsilon^2=(5+sqrt(5))/10.
    re_eps=((5+I.of(5).sqrt())/10).sqrt()
    kappa2=(1-re_eps)/(1+re_eps)
    assert kappa2.lo>0
    # c2=kappa, c3=-kappa, c6=1; log_* F^2 at 6=2(1+kappa^2).
    l6=2*(1+kappa2)
    matched_contact=-l6*logint(6)*invsqrt(6)
    assert matched_contact.hi<0
    return dict(matched_conductor25=dict(kappa_squared=kappa2.display(),
            non_euler_log6=l6.display(),euler_log6=[0,0],
            composite_contact_difference=matched_contact.display()),
        fixed_pin=[sampled_fixed_pin(Q(1,N),128,linear) for N in (16,32,64,128) for linear in (False,True)],
        continuum_pin=continuum_pin(),
        h=str(h),K=K,indices=labels,source_horizon=horizon,
        genuine_marks=marks,fake_marks=badmarks,
        genuine_gram=[[v.display() for v in row] for row in a],
        fake_gram=[[v.display() for v in row] for row in fake],
        genuine_gersh_lower=str(genuine_bound),fake_gersh_lower=str(fake_bound),
        genuine_gersh_decimal=I.of(genuine_bound).display(),
        fake_gersh_decimal=I.of(fake_bound).display(),
        delta_fake_six=delta.display(),c0=gamma_constant().display(),
        mutated_prime2_weight=(weighted[k]-source[k]).display(),
        phase_shift_2_removed=(source[k]-shifted.get(k,I.of(0))).display(),
        half_density_2_removed=(source[k]-wrong[k]).display(),
        q16_pole_balancing=balances,trace_controls=traces,
        no_RH_proof=True)


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
