"""Exact active-conductor genealogy, joint decoder, unary code and recharge."""
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
from collections import Counter
import importlib.util
import json

spec=importlib.util.spec_from_file_location(
    "vc_parent",Path(__file__).resolve().parent.parent/
    "principia_vacui_conjugationis/probe.py")
vc=importlib.util.module_from_spec(spec)
spec.loader.exec_module(vc)
cr=vc.cr; oc=vc.oc


def history(N):
    a=1
    while oc.birth(a+1)<=N: a+=1
    return a


def active_window(d,b):
    """Given actual active depth/unit, recover historical window and segment."""
    assert d>=1 and 0<b<3**d and b%3
    q=3**d
    if d%2:
        if b%3==1:
            return d,(q+1)//4,(3*q+7)//8
        Q=3*q
        return d+1,(5*Q+3)//8,(3*Q+1)//4
    if b%3==1:
        return d,(q+7)//8,(q+1)//2
    return d,(q+1)//2,(5*q+3)//8


def tag(N,a,B):
    assert B and 0<B<3**a
    ell=oc.val(B,3); d=a-ell; b=B//3**ell
    h,y=cr.mark(N)
    eps=1 if b%3==y%3 else -1
    adjust=1 if eps*b%3==1 else -1
    J=oc.compiler(adjust*eps*b,adjust*y,d)
    return d,b,eps,J,h


def actual_tag(N):
    a=history(N); q=3**a; B=0
    for n in range(1,N+1):
        B=(16*B+oc.scaled_ternary_force(n,a))%q
    return tag(N,a,B)


def from_clock(N,U):
    a=history(N)
    B=3**a*U
    v=B.numerator*pow(B.denominator,-1,3**a)%3**a
    return tag(N,a,v)


def decode_code(code,authenticate=True):
    d,b,eps,J,h=code
    assert eps in (-1,1) and h>=1 and 0<=J<3**(d-1)
    a,lo,hi=active_window(d,b)
    q=3**d
    y=(eps*b*pow(16,J,q))%q
    assert y%3==(-1)**h%3
    if y%2==0: y+=q  # odd lift, modulo 2q
    num=1+2**(h-1)*y
    assert num%3==0
    m=2**h*3**(d-1)
    assert hi-lo<m
    N=lo+(num//3-lo)%m
    if N>=hi: raise ValueError("no positive address in native segment")
    if authenticate and actual_tag(N)!=tuple(code):
        raise ValueError("candidate does not carry supplied actual source mark")
    return N


def binary_aperture(d,b):
    _,lo,hi=active_window(d,b)
    return (hi-lo-1).bit_length()


def decode_binary(d,b,z,authenticate=True):
    a,lo,hi=active_window(d,b)
    B=binary_aperture(d,b)
    assert 0<=z<2**B
    n=oc.invert_binary(oc.f2,z,B) if B else 0
    N=lo+(n-lo)%2**B
    if N>=hi: raise ValueError("no source address in segment")
    if authenticate and actual_tag(N)[:2]!=(d,b):
        raise ValueError("invalid source phase")
    return N


def address_from_clock(U,authenticate=True):
    """Complete rational clock, NO independently supplied address."""
    assert U and U.denominator%2
    d=oc.val(U.denominator,3)-oc.val(U.numerator,3)
    assert d>=1
    q=3**d; v=q*U
    b=v.numerator*pow(v.denominator,-1,q)%q
    B=binary_aperture(d,b)
    z=vc.residue(U,B)
    N=decode_binary(d,b,z,False)
    if authenticate and vc.direct_clock(N)!=U:
        raise ValueError("not the literal zero-seeded clock at candidate")
    return N


def unary(N,B):
    """Little-endian 0^(h-1)1 unary gap code at B-bit precision."""
    if B==0: return 0
    t=(3*N-1)%2**B
    if t==0: return 0
    h=1+oc.val(t,2)
    y=(3*N-1)//2**(h-1)
    return 2**(h-1)+2**h*unary((y+1)//2,B-h)


def inverse_unary(z,B):
    if B==0: return 0
    q=2**B
    z%=q
    if z==0:return pow(3,-1,q)
    h=1+oc.val(z,2)
    y=inverse_unary(z>>h,B-h)
    return ((1+2**(h-1)*(2*y-1))*pow(3,-1,q))%q


def clock_jump(U,N,K):
    if K>N:
        for i in range(N+1,K+1): U=16*U+cr.force(i)
    else:
        for i in range(N,K,-1): U=(U-cr.force(i))/16
    return U


def norm_extrema():
    D={abs(a-b) for a,b in combinations(vc.du.E,2)}
    cuts=sorted({F(0),F(1)}|{F(j,2*d) for d in D for j in range(2*d+1)})
    vals=[(vc.gram(z,z),z) for z in cuts]
    return min(vals)[0],max(vals)[0],[(z,g) for g,z in vals if g==min(vals)[0]]


def record_table(a,verify_both=True):
    q=3**a;lo=oc.birth(a);hi=oc.birth(a+1)
    B=0;counts=Counter();ranges=[];last=None;examples=[]
    for N in range(1,hi):
        r=oc.scaled_ternary_force(N,a)
        if verify_both:assert r==oc.scaled_polynomial(N,a)
        B=(16*B+r)%q
        if N<lo: continue
        assert B
        d,b,eps,J,h=tag(N,a,B)
        ar,l,u=active_window(d,b)
        assert ar==a and l<=N<u
        assert decode_code((d,b,eps,J,h),False)==N
        z=oc.f2(N,binary_aperture(d,b))
        assert decode_binary(d,b,z,False)==N
        counts[(a-d,b%3)]+=1
        current=d,b%3
        if current!=last:
            ranges.append(dict(N=N,d=d,leading_unit=b%3))
            last=current
            examples.append(dict(N=N,code=(d,b,eps,J,h),binary_bits=binary_aperture(d,b),binary=z))
        if d<a: assert B%9==6
    return dict(a=a,start=lo,end=hi,count=hi-lo,
                counts=[(i,j,n) for (i,j),n in sorted(counts.items())],
                ranges=ranges,examples=examples)


def pole_events(a):
    """All >=a-1 depth forces before next birth, even a. Formula, not scan."""
    assert a>=2 and a%2==0
    q0=3**(a-1)
    # (linear denominator slope, offset, coefficient, j-list)
    rows=((8,-7,F(4),(3,11)),(8,-3,F(-1),(7,15)),
          (2,-1,F(-1,2),(1,3)),(4,-1,F(-1,2),(1,5)))
    out=[]
    for slope,offset,c,js in rows:
        for j in js:
            N=(j*q0-offset)//slope
            assert slope*N+offset==j*q0
            r=3*c/j
            assert r.denominator%3
            out.append((N,r.numerator*pow(r.denominator,-1,9)%9))
    return sorted(out)


def recharge(N,m,ell):
    nodes=[N]; clocks=[vc.direct_clock(N)]
    for _ in range(m+ell):
        code=from_clock(nodes[-1],clocks[-1])
        k=decode_code(code,False)
        assert k==nodes[-1]==address_from_clock(clocks[-1],False)
        K=cr.step(k,"C")
        clocks.append(clock_jump(clocks[-1],k,K));nodes.append(K)
    marks=[cr.mark(n)[0] for n in nodes[:-1]]
    depths=[sum(marks[t:t+ell]) for t in range(m+1)]
    X=vc.payloads(nodes[:m+1])
    rows=[]
    for t in range(m):
        r=vc.one_step(nodes[t],depths[t],depths[t+1],X[nodes[t]],X[nodes[t+1]])
        code=from_clock(nodes[t],clocks[t])
        assert r["new_depth"]-r["predicted"]==marks[t+ell]
        r.update(code=code,acquired_bits=marks[t+ell])
        rows.append(r)
    total=sum((F(r["acquired"])+F(r["signed_work"])-F(r["loss"])
               for r in rows),F())
    assert total==F(rows[-1]["E_new"])-F(rows[0]["E"])
    weighted=sum((F(r["acquired"])+F(r["signed_work"])-F(r["loss"]))/16**t
                 for t,r in enumerate(rows))
    rhs=-F(rows[0]["E"])+sum((15*F(rows[t]["E"])/16**t for t in range(1,m)),F())+F(rows[-1]["E_new"])/16**(m-1)
    assert weighted==rhs
    return dict(N=N,steps=m,lookahead=ell,rows=rows,acquired_bits=sum(r["acquired_bits"] for r in rows),
                total_signed=str(total),discounted_signed=str(weighted))


def receipt():
    mn,mx,loc=norm_extrema()
    return dict(parent="903d8468c8cb60d8a70e1a307774f1ceeee81634",
                active_tables=[record_table(a) for a in range(1,11)],
                pole_events=[dict(a=a,events=pole_events(a)) for a in (2,4,6,8,10,20)],
                frame_permutations=[dict(bits=B,source_to_gap=[unary(oc.invert_binary(oc.f2,z,B),B)
                                        for z in range(2**B)]) for B in (3,5,8)],
                payload_norm_min=str(mn),payload_norm_max=str(mx),
                payload_minima=[str(z) for z,_ in loc],
                recharge=[recharge(N,12,ell) for N in (1,4,16,49) for ell in (1,3)],
                scope="Exact native seam decoder and declared marked-lookahead recharge budget; no physical action or Collatz descent.")


if __name__=="__main__":
    print(json.dumps(receipt(),indent=2))
