#!/usr/bin/env python3
"""Adelic affine anchor lattice, exact activation receipts, framed sphere codec."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm, log, sqrt
from functools import reduce
from pathlib import Path
import json
import cmath
HERE=Path(__file__).resolve().parent

def step(x,b): return (3**b*x+b)/2
def parity(x):
    x=Q(x)
    assert x.denominator%2
    return x.numerator%2
def trajectory(x,bits=None,n=None):
    x=Q(x);ys=[x];bs=[]
    if bits is None:bits=[None]*n
    for b in bits:
        p=parity(x)
        assert b is None or b==p
        x=step(x,p);ys.append(x);bs.append(p)
    return ys,tuple(bs)
def gcd_list(xs):return reduce(gcd,xs,0)
def anchor_lattice(xs):
    q=lcm(*(x.denominator for x in xs))
    Y=[int(q*x) for x in xs]
    d=gcd_list(abs(z-Y[0]) for z in Y)
    return q,d
def bezout_mixed(xs,bs):
    i=bs.index(0);j=bs.index(1)
    # Coefficients sum to zero: this is 1 on the original coordinates
    # and slope lambda on any affine image.
    assert -xs[i]+2*xs[i+1]-3*xs[j]+2*xs[j+1]==1
    q,d=anchor_lattice(xs)
    assert d==1
    return i,j,q

def vp(x,p):
    x=Q(x);assert x
    a,b=abs(x.numerator),x.denominator;v=0
    while a%p==0:a//=p;v+=1
    while b%p==0:b//=p;v-=1
    return v

def transformed_denom(xs,lam,t=None):
    r=xs[0] if t is None else Q(t)
    q,d=anchor_lattice(xs)
    ys=[r+lam*(x-xs[0]) for x in xs]
    check=lcm(*(y.denominator for y in ys))
    pred=lcm(r.denominator,(lam*Q(d,q)).denominator)
    assert check==pred
    return check

def anchor_probe():
    seeds=4096;prefixes=0;denom_checks=0;max_mix=0
    examples={}; primes=(2,3,5,7)
    slopes=(Q(1,2),Q(1,3),Q(2,3),Q(3,2),Q(1,5),Q(5,7),Q(6),Q(-2,5),Q(0))
    for x in range(1,seeds+1):
        run=vp(x if x%2==0 else x+1,2)
        ys,bs=trajectory(x,n=run+1)
        assert bs[:run]==(x%2,)*run and bs[run]!=bs[0]
        assert bezout_mixed(ys,bs)[2]==1
        assert run+1<=x.bit_length()+1
        max_mix=max(max_mix,run+1)
        prev=None
        for m in range(1,len(ys)):
            sub=ys[:m+1];q,d=anchor_lattice(sub)
            assert q==1 and d>0
            if m<=run:
                assert d==((x if bs[0]==0 else x+1)//2**m)
            else:assert d==1
            if prev is not None:assert prev%d==0
            prev=d
            prefixes+=1
            for lam in slopes:
                den=transformed_denom(sub,lam)
                if lam:
                    for p in primes:
                        assert vp(den,p)==max(0,-vp(lam,p)-vp(d,p))
                assert (den==1)==((lam*d).denominator==1)
                denom_checks+=1
        if x in (1,2,3,15,16,31,32,255,256,4095,4096):
            examples[str(x)]={"parity_word":"".join(map(str,bs)),
                              "activation":run+1,
                              "gcd_by_depth":[anchor_lattice(ys[:m+1])[1] for m in range(1,len(ys))]}
        # Any affine image of four mixed edge endpoints gives its slope
        # under the same integer linear functional, even when not anchored.
        i,j,_=bezout_mixed(ys,bs)
        for lam in (Q(2,3),Q(5,7),Q(11)):
            g=lambda y:lam*y+Q(7,11)
            assert -g(ys[i])+2*g(ys[i+1])-3*g(ys[j])+2*g(ys[j+1])==lam
    return {"seeds":seeds,"prefixes":prefixes,"denominator_checks":denom_checks,
            "max_first_mixed_depth":max_mix,"examples":examples}

def ledger(w):
    c=k=0
    for i,b in enumerate(w):
        if b:c=3*c+2**i;k+=1
    return k,c
def rational_cycles():
    count=0; checks=0
    for n in range(2,10):
        for w in product((0,1),repeat=n):
            k,c=ledger(w)
            D=2**n-3**k
            if not (k and D>0):continue
            x=Q(c,D)
            xs,bs=trajectory(x,bits=w)
            assert xs[-1]==x and len(set(w))==2
            q,d=anchor_lattice(xs);assert d==1 and gcd(q,6)==1
            bezout_mixed(xs,bs)
            count+=1
            for u,v in product(range(-2,3),repeat=2):
                lam=Q(2)**u*Q(3)**v
                assert transformed_denom(xs,lam)==q*2**max(0,-u)*3**max(0,-v)
                checks+=1
            # All positive affine images retaining actual marked transitions:
            # even and odd edge defects force t=0 and lambda=1.
            i,j=w.index(0),w.index(1)
            for lam,t in [(Q(1),Q(0)),(Q(2),Q(0)),(Q(1),Q(5)),(Q(2,3),Q(7,5))]:
                g=lambda y:lam*y+t
                e0=step(g(xs[i]),0)-g(xs[i+1]);e1=step(g(xs[j]),1)-g(xs[j+1])
                assert e0==-t/2 and e1==(t+1-lam)/2
                assert (e0==e1==0)==(lam==1 and t==0)
    return {"positive_rational_words_through":9,"words":count,"s_unit_denom_checks":checks}

def encode(w):
    """Exact marks of the Hopf lift: slope exponents and binary root-of-unity index.
    No trigonometric rounding in the codec.
    """
    n=k=c=r=y=0
    lifts=[]
    for b in w:
        eps=(b-y)%2
        oldr=r
        r+=2**n*eps
        y=(3**b*(y+3**k*eps)+b)//2
        c=3**b*c+b*2**n
        n+=1;k+=b
        assert (3**k*r+c)==2**n*y
        assert 0<=r<2**n and r%2**(n-1)==oldr
        lifts.append(eps)
    return (-n,k,r),tuple(lifts)
def decode(mark):
    u,k,r=mark;n=-u
    assert 0<=k<=n and 0<=r<2**n
    xs,bs=trajectory(r,n=n)
    assert sum(bs)==k
    return bs
def project(u,v):
    # Exact rational stereographic formula for rational charts. Used as
    # independent algebraic calibration of the REAL log-plane chart.
    R=1+u*u+v*v
    return 2*u/R,2*v/R,(R-2)/R
def inverse_sphere(P):
    x,y,z=P
    return x/(1-z),y/(1-z)
def numeric_hopf(mark):
    # Diagnostics only: no signs or integer reconstruction from floats.
    u,v,r=mark;n=-u;a=u*log(2);b=v*log(3)
    logvec=(a+b,-a,-b)
    X=(logvec[0]-logvec[1])/sqrt(2)
    Y=(logvec[0]+logvec[1]-2*logvec[2])/sqrt(6)
    z=complex(X,Y)
    phase=cmath.exp(2j*cmath.pi*r/2**n)
    z0=phase/sqrt(1+abs(z)**2);z1=z*z0
    P=(2*(z0.conjugate()*z1).real,2*(z0.conjugate()*z1).imag,abs(z1)**2-abs(z0)**2)
    err=max(abs(abs(z0)**2+abs(z1)**2-1),
            abs(sum(x*x for x in P)-1),abs(z1/z0-z),abs(z0/abs(z0)-phase))
    return err

def sphere_probe():
    marks=set();base_classes={};words=0;lift_steps=0;max_error=0.0
    for n in range(12):
        for w in product((0,1),repeat=n):
            mark,lifts=encode(w);u,k,r=mark
            assert mark not in marks and decode(mark)==w
            marks.add(mark)
            c=ledger(w)[1]
            assert r==(-c*pow(3**k,-1,2**n))%2**n if n else r==0
            # Independent offset check by closed formula.
            assert c==sum(2**j*3**sum(w[j+1:]) for j,b in enumerate(w) if b)
            lift_steps+=len(lifts);words+=1
            base_classes[(u,k)]=base_classes.get((u,k),0)+1
            if n<=6:max_error=max(max_error,numeric_hopf(mark))
            # Native seed lift erased by base+fiber: r and r+2^n have
            # identical history and different endpoints.
            ys,_=trajectory(r,bits=w);zs,_=trajectory(r+2**n,bits=w)
            assert zs[-1]-ys[-1]==3**k
    assert max_error<1e-12
    rational_calibrations=0
    for u,v in product([Q(-5,3),Q(-1),Q(0),Q(1,7),Q(2,1)],repeat=2):
        x,y,z=project(u,v)
        assert x*x+y*y+z*z==1 and inverse_sphere((x,y,z))==(u,v)
        rational_calibrations+=1
    # Residue digits of signed integer seeds: eventually constant, tested
    # with independent iteration of the actual parity route.
    stability=0
    for x in range(-256,257):
        n=14
        _,w=trajectory(x,n=n);mark,lifts=encode(w)
        assert mark[2]==x%2**n
        a=0 if x>=0 else 1
        B=abs(x).bit_length()
        assert all(eps==a for eps in lifts[B:])
        stability+=1
    # Exact quotient-distance arithmetic for the small arc argument.
    phase_arc_controls=0
    for n in range(1,9):
        for r in range(2**n):
            t=Q(r,2**n)
            if t<Q(1,4) or t>Q(3,4):
                for e in [0,1]:
                    t1=(t+e)/2
                    if t1<Q(1,4) or t1>Q(3,4):
                        assert (t<Q(1,4) and e==0 and t1<Q(1,4)) or (t>Q(3,4) and e==1 and t1>Q(3,4))
                        phase_arc_controls+=1
    # Stronger threshold: exact rational arc transitions at 1/3.
    sharp_arc_controls=0
    for n in range(1,10):
        for r in range(2**n):
            t=Q(r,2**n)
            if t<Q(1,3) or t>Q(2,3):
                for e in [0,1]:
                    t1=(t+e)/2
                    if t1<Q(1,3) or t1>Q(2,3):
                        assert (t<Q(1,3) and e==0 and t1<Q(1,3)) or (t>Q(2,3) and e==1 and t1>Q(2,3))
                        sharp_arc_controls+=1
    # Exact sharpness witness: 0101... LSB-first is -2/3 in Z_2;
    # subsequences converge geometrically to 2/3, 1/3.
    alternating=[]
    for j in range(1,13):
        n=2*j;r=2*(4**j-1)//3
        assert (3*r+2)%2**n==0
        t=Q(r,2**n)
        assert Q(2,3)-t==Q(2,3*4**j)
        assert Q(1,3)-t/2==Q(1,3*4**j)
        alternating.append(str(Q(2,3)-t))
    # Radial angle alone collapses scale, pure slope collapses word order.
    assert encode((1,0))[0][:2]==encode((0,1))[0][:2]
    assert encode((1,0))[0]!=encode((0,1))[0]
    # Witness omitted places: 6m+5 / 6m+1 has no 2/3 valuation
    # but nonintegral and tends to 1 in R.
    hidden=[]
    for m in [1,10,100,1000,10000]:
        x=Q(6*m+5,6*m+1)
        assert vp(x,2)==vp(x,3)==0 and x.denominator>1
        hidden.append([m,str(x),str(x-1)])
    return {"words_through":11,"words":words,"base_points":len(base_classes),
            "max_base_collision":max(base_classes.values()),"lift_steps":lift_steps,
            "rational_sphere_calibrations":rational_calibrations,
            "hopf_float_roundtrip_max_diagnostic":max_error,
            "signed_integer_seed_controls":stability,"phase_arc_controls":phase_arc_controls,
            "sharp_arc_controls":sharp_arc_controls,"alternating_even_errors":alternating,
            "hidden_prime_residuals":hidden}

def main():
    data={"activation":anchor_probe(),"rational_cycle_packets":rational_cycles(),"sphere":sphere_probe()}
    (HERE/"probe.json").write_text(json.dumps(data,indent=2)+"\n")
    print(json.dumps(data,indent=2))
if __name__=="__main__":main()
