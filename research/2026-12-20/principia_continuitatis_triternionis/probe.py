"""Finite exact checks for graded triternion geometry and authentic fractional orders.

All certificates use Fraction, integer square-root intervals and truncated
formal quaternion power series. No approximate quaternion exponentials,
pi digits, or fractional-domain decisions by floating-point convergence.
"""
from fractions import Fraction as Q
from itertools import product
from math import factorial, isqrt
from pathlib import Path
import json
import sys

PARENT=Path(__file__).resolve().parents[2]/"2026-12-19"/"principia_elliptica_spectralis"
sys.path.insert(0,str(PARENT))
from shear_probe import source, control, mul


def wedge(p,q):
    return p[0]*q[1]-p[1]*q[0]


def hmul(p,q):
    return p[0]+q[0],p[1]+q[1],p[2]+q[2]+wedge(p,q)/2


def hfold(vs):
    p=(Q(0),)*3
    for v in vs:
        p=hmul(p,(v[0],v[1],Q(0)))
    return p


def imul(p,q):
    x,y,c=p
    a,b,d=q
    return x+a,y+b,c+d+x*b


def iinv(p):
    x,y,c=p
    return -x,-y,-c+x*y


def comm(p,q):
    return imul(imul(imul(p,q),iinv(p)),iinv(q))


def idilate(p,n):
    return p[0]*n,p[1]*n,p[2]*n*n


def coset(p,n):
    x,y,c=p
    q,a=divmod(x,n)
    r,b=divmod(y,n)
    s,d=divmod(c-a*n*r,n*n)
    return (a,b,d),(q*n,r*n,s*n*n)


def lattice():
    arith=0
    for m,n in product(range(-8,9),repeat=2):
        result=comm((m,0,0),(0,n,0))
        assert result==(0,0,m*n)
        if m:
            assert result[2]//m==n
        assert comm((m+1,0,0),(0,n,0))[2]-result[2]==n
        arith+=1
    assert comm((0,0,0),(0,100,0))==(0,0,0)
    rows=[]
    for N in (1,2,3,5,7,9):
        reps=set(product(range(N),range(N),range(N*N)))
        assert len(reps)==N**4
        for r in reps:
            assert coset(r,N)==(r,(0,0,0))
        count=0
        for p in product(range(-5,6),range(-5,6),range(-8,9)):
            r,h=coset(p,N)
            assert r in reps and imul(r,h)==p
            assert h==idilate((h[0]//N,h[1]//N,h[2]//(N*N)),N)
            for q in ((-2,1,3),(1,-3,-4)):
                assert coset(imul(p,idilate(q,N)),N)[0]==r
            count+=1
        if N>1:
            q=imul(imul((1,0,0),(0,N,0)),(-1,0,0))
            assert q==(0,N,N) and q[2]%(N*N)!=0
        rows.append(dict(N=N,coset_count=len(reps),negative_holdout_points=count))
    # Powers and dilation differ even on the same triternion.
    g=(Q(2),Q(3),Q(5))
    assert hmul(g,g)==(4,6,10)
    assert (2*g[0],2*g[1],4*g[2])==(4,6,20)
    return dict(commutator_arithmetic_checks=arith,weighted_lattice=rows,
                zero_divisor_control=True,power_dilation_distinct=True)


ZERO=(Q(0),)*4
ONE=(Q(1),Q(0),Q(0),Q(0))
DEG=4


def qadd(a,b):
    return tuple(x+y for x,y in zip(a,b))


def qscale(a,c):
    return tuple(x*c for x in a)


def qmul(a,b):
    r,i,j,k=a
    s,u,v,w=b
    return (r*s-i*u-j*v-k*w,r*u+i*s+j*w-k*v,
            r*v-i*w+j*s+k*u,r*w+i*v-j*u+k*s)


def padd(a,b):
    return [qadd(x,y) for x,y in zip(a,b)]


def pscale(a,c):
    return [qscale(x,c) for x in a]


def pmul(a,b):
    out=[ZERO]*(DEG+1)
    for i,x in enumerate(a):
        if x==ZERO:
            continue
        for j,y in enumerate(b[:DEG+1-i]):
            if y!=ZERO:
                out[i+j]=qadd(out[i+j],qmul(x,y))
    return out


def pexp(a):
    power=[ONE]+[ZERO]*DEG
    out=power[:]
    for n in range(1,DEG+1):
        power=pmul(power,a)
        out=padd(out,pscale(power,Q(1,factorial(n))))
    return out


def plog(a):
    v=a[:]
    assert v[0]==ONE
    v[0]=ZERO
    out=[ZERO]*(DEG+1)
    power=[ONE]+[ZERO]*DEG
    for n in range(1,DEG+1):
        power=pmul(power,v)
        out=padd(out,pscale(power,Q((-1)**(n+1),n)))
    return out


def qchart(g):
    x,y,z=g
    return pexp([ZERO,(Q(0),x/2,y/2,Q(0)),
                 (Q(0),Q(0),Q(0),z/2),ZERO,ZERO])


def qcheck(L):
    for n,a in enumerate(L):
        assert a[0]==0
        if n%2:
            assert a[3]==0
        else:
            assert a[1]==a[2]==0


def quaternion_checks():
    vals=list(product(map(Q,(-1,0,1)),repeat=3))
    charts=[qchart(p) for p in vals]
    for p,A in zip(vals,charts):
        for q,B in zip(vals,charts):
            L=plog(pmul(A,B))
            qcheck(L)
            r=hmul(p,q)
            assert (2*L[1][1],2*L[1][2],2*L[2][3])==r
    # Independently check scaled Lie brackets at rational epsilon.
    for e in map(Q,("1/8","1/3","1","5/2")):
        X=(Q(0),e/2,Q(0),Q(0))
        Y=(Q(0),Q(0),e/2,Q(0))
        Z=(Q(0),Q(0),Q(0),e*e/2)
        def bracket(p,q):
            return qadd(qmul(p,q),qscale(qmul(q,p),-1))
        assert bracket(X,Y)==Z
        assert bracket(Y,Z)==qscale(X,e*e)
        assert bracket(Z,X)==qscale(Y,e*e)
    rows=[source(n) for n in range(1,129)]
    P=[ONE]+[ZERO]*DEG
    H=(Q(0),)*3
    shells=[]
    for n,v in enumerate(rows,1):
        P=pmul(P,qchart((*v,Q(0))))
        H=hmul(H,(*v,Q(0)))
        if n in (1,2,4,8,16,32,64,128):
            L=plog(P)
            qcheck(L)
            assert (2*L[1][1],2*L[1][2],2*L[2][3])==H
            # Explicit Cauchy bound: e^1/4<4/3, q<1/3,
            # sup |k log|<= X'/(2B), so a4 <=128 X' B^3.
            B=(H[0]+H[1])/2
            assert abs(L[4][3])<=128*(H[0]/2)*B**3
            shells.append(dict(N=n,area_1e8=bucket(H[2]),
                               scaled_fourth_coefficient_1e8=bucket(2*L[4][3])))
    def word(vs):
        r=[ONE]+[ZERO]*DEG
        for v in vs:
            r=pmul(r,qchart((*v,Q(0))))
        return plog(r)
    forward=word(rows[:16])
    reverse=word(reversed(rows[:16]))
    assert forward[2][3]>0 and reverse[2][3]==-forward[2][3]
    assert word([(x,x) for x,y in rows[:16]])[2][3]==0
    assert word([(Q(0),y) for x,y in rows[:16]])[4][3]==0
    return dict(local_formal_products=len(vals)**2,
                bracket_checks=12,chronological_source_times=len(rows),
                quaternion_word_prefixes=shells,sign_and_rank_one_controls=3)


class Box:
    def __init__(self,lo,hi=None):
        self.lo=Q(lo)
        self.hi=Q(hi) if hi is not None else self.lo
        assert self.lo<=self.hi
    def __add__(self,b):
        if not isinstance(b,Box):
            b=Box(b)
        return Box(self.lo+b.lo,self.hi+b.hi)
    def __mul__(self,b):
        if not isinstance(b,Box):
            b=Box(b)
        c=(self.lo*b.lo,self.lo*b.hi,self.hi*b.lo,self.hi*b.hi)
        return Box(min(c),max(c))
    def __sub__(self,b):
        return self+b*(-1)
    def __truediv__(self,b):
        if not isinstance(b,Box):
            b=Box(b)
        assert b.lo>0
        return self*Box(1/b.hi,1/b.lo)
    def overlaps(self,b):
        return max(self.lo,b.lo)<=min(self.hi,b.hi)
    def includes(self,a):
        return self.lo<=a<=self.hi
    def scaled(self):
        return [bucket(self.lo)[0],bucket(self.hi)[1]]


def bucket(v):
    q=v*10**8
    return [q.numerator//q.denominator,-((-q.numerator)//q.denominator)]


def sqrt_box(d):
    scale=10**36
    k=isqrt(d*scale*scale)
    return Box(Q(k,scale),Q(k+1,scale))


def weight(d,order):
    # Integral of t^(8s+k) (-8 log t)^rho divided by Gamma(1+rho).
    if order.denominator==1 and order>=0:
        return Box(Q(8**int(order),d**(int(order)+1)))
    if order==Q(-1,2):
        return Box(1)/sqrt_box(8*d)
    if order==Q(1,2):
        return Box(Q(8,d))/sqrt_box(8*d)
    raise ValueError("unsupported exact order")


def normalized(p,s,order):
    result=Box(0)
    if order==Q(-5,2):
        # Twice by parts after zeroth and first endpoint cancellations.
        assert sum(p)==sum(k*c for k,c in enumerate(p))==0
        for k,c in enumerate(p):
            d=8*s+k+1
            result=result+sqrt_box(8*d)*Q(c*d,384)
        return result
    if order==Q(-3,2):
        # Sum rail only. Integrate by parts, divide by Gamma(1/2).
        # Integral of u^-3/2 f(u) = 2 integral u^-1/2 f'(u).
        assert sum(p)==0
        for k,c in enumerate(p):
            result=result+sqrt_box(8*(8*s+k+1))*Q(-c,32)
        return result
    for k,c in enumerate(p):
        if c:
            result=result+weight(8*s+k+1,order)*c
    return result


def source_box(p,s,order,rho):
    ctrl=normalized(p,s,order)
    assert ctrl.lo>0
    return Box((1-rho)*ctrl.lo,ctrl.hi)


def tail_oracle(s,J=48):
    # Independent exact forcing-series enclosure of the 0-order tails.
    S=D=Q(0)
    for n in range(1,J+1):
        x,y=source(s+n)
        S+=x/16**n
        D+=y/16**n
    m=8*(s+J)
    return (Box(S,S+Q(1,16**J*(m+1)*(m+2))),
            Box(D,D+Q(1,16**J*(m+1))))


def polydiff(p,q):
    out=[Q(0)]*max(len(p),len(q))
    for i,c in enumerate(p):
        out[i]+=c
    for i,c in enumerate(q):
        out[i]-=c
    return out


def relative_orders():
    K=24
    S,D,rho,_=control(K)
    lam=Q(K*(K+1),2**(K+1))/(1-rho)
    result=[]
    for M in (1,2,4,8,16):
        p,q,_,_=control(M)
        a=polydiff(p,S)
        b=polydiff(q,D)
        assert sum(a)==sum(k*c for k,c in enumerate(a))==0
        assert sum(b)==0
        records=[]
        for s in (0,4,37):
            # Endpoints cancel before integration; compare M to K,
            # then enclose K−actual by the proved derivative bound.
            da=normalized(a,s,Q(-5,2))
            db=normalized(b,s,Q(-3,2))
            ea=normalized([Q(1),Q(-2),Q(1)],s,Q(-5,2))*(2*lam)
            eb=normalized([Q(1),Q(-1)],s,Q(-3,2))*(2*lam)
            assert ea.lo>0 and eb.lo>0
            sa=Box(da.lo,da.hi+ea.hi)
            co=Box(db.lo,db.hi+eb.hi)
            assert sa.lo>0 and co.lo>0
            records.append(dict(s=s,sum_order_minus_5over2_1e8=sa.scaled(),
                                contrast_order_minus_3over2_1e8=co.scaled()))
        result.append(dict(M=M,source_enclosure_depth=K,tail_relative_readings=records))
    return result


def fractional():
    M=20
    S,D,rho,_=control(M)
    F=[Q(16)]+[Q(0)]*7+[Q(-1)]
    FS,FD=mul(F,S),mul(F,D)
    assert sum(S)==sum(FS)==0
    assert sum(D)==Q(1,2) and sum(FD)==Q(15,2)
    assert sum(k*c for k,c in enumerate(S))==-1
    assert sum(k*c for k,c in enumerate(FS))==-15
    orders=list(map(Q,("-1/2","0","1/2","1","2")))
    times=(0,1,4,16,37,64,113)
    diagnostics=[]
    previous={}
    recurrence=order_checks=time_checks=oracle_checks=0
    for s in times:
        res={}
        for key,p1,p2 in (("tail",S,D),("force",FS,FD)):
            ratios=[]
            for r in orders:
                x=source_box(p1,s,r,rho)
                y=source_box(p2,s,r,rho)
                ratio=x/y
                ratios.append(ratio)
                if (key,r) in previous:
                    assert previous[key,r].lo>ratio.hi
                    time_checks+=1
                previous[key,r]=ratio
                if key=="force":
                    xn=source_box(S,s,r,rho)*16-source_box(S,s+1,r,rho)
                    yn=source_box(D,s,r,rho)*16-source_box(D,s+1,r,rho)
                    assert xn.overlaps(x) and yn.overlaps(y)
                    recurrence+=2
                if r==0:
                    if key=="tail":
                        a,b=tail_oracle(s)
                        assert x.overlaps(a) and y.overlaps(b)
                    else:
                        a,b=source(s+1)
                        assert x.includes(a) and y.includes(b)
                    oracle_checks+=2
            for a,b in zip(ratios,ratios[1:]):
                assert a.hi<b.lo
                order_checks+=1
            # Beyond common-domain threshold: selected order -3/2 exists.
            sum_only=source_box(p1,s,Q(-3,2),rho)
            res[key]=dict(angle_ratios_1e8=[x.scaled() for x in ratios],
                          time_scaled_angle_1e8=[(x*s).scaled() for x in ratios],
                          sum_only_order_minus_3over2_over_gamma_half_1e8=sum_only.scaled())
        diagnostics.append(dict(s=s,**res))
    # Hostile same-angle polynomial orders; coarser M makes
    # radial readings visibly different while preserving endpoint jets.
    mutants=[]
    for m in (1,2,4,8,16):
        p,q,rr,_=control(m)
        assert sum(p)==0 and sum(q)==Q(1,2)
        gaps=[]
        for j in (Q(-1,2),Q(0),Q(1,2)):
            a=normalized(q,4,j)
            b=source_box(D,4,j,rho)
            diff=a-b
            if m in (1,2,4,8,16):
                assert diff.lo>0
            gaps.append(diff.scaled())
        mutants.append(dict(M=m,positive_contrast_radial_gaps_at_s4_1e8=gaps))
    return dict(compiler_enclosure_depth=M,source_relative_error_bound=str(rho),
                signed_orders=[str(x) for x in orders],order_comparisons=order_checks,
                time_comparisons=time_checks,source_fractional_forcing_seams=recurrence,
                integer_source_oracle_comparisons=oracle_checks,
                sum_only_orders_beyond_contrast_boundary=2*len(times),
                finite_diagnostics=diagnostics,matched_angle_radial_controls=mutants,
                normalization="For rho>-1 divide by Gamma(1+rho); sum-only rho=-3/2 divide by Gamma(1/2).")


def discrete_half():
    K=256
    seq=[source(n) for n in range(1,K+34)]
    a=Q(1,2)
    b=Q(1)
    weights_a=[]
    weights_b=[b]
    for k in range(1,K+1):
        weights_a.append(a)
        a*=Q(2*k-1,2*(k+1))
        b*=Q(2*k-1,2*k)
        weights_b.append(b)
        assert b*b<=Q(1,k+1)
    missing=1-sum(weights_a)
    assert 0<missing<1
    root=isqrt(K)
    assert root*root==K
    results=[]
    for n in (1,4,13,32):
        entries=[]
        for j in (0,1):
            initial=seq[n-1][j]
            partial=initial-sum(a*seq[n+k-1][j] for k,a in enumerate(weights_a,1))
            deriv=Box(partial-missing*seq[n+K][j],partial)
            assert deriv.lo>0 and deriv.hi<initial
            inverse=sum(b*seq[n+k-1][j] for k,b in enumerate(weights_b))
            tail=Q(1,6*K*root) if j==0 else Q(4,root)
            integ=Box(inverse,inverse+tail)
            assert integ.lo>initial
            entries.append(dict(half_difference_1e8=deriv.scaled(),
                                half_sum_1e8=integ.scaled()))
        results.append(dict(n=n,sum_rail=entries[0],contrast_rail=entries[1]))
    return dict(K=K,coefficient_tail_mass_1e8=bucket(missing),checks=results)


def main():
    print(json.dumps(dict(status="PASS",lattice=lattice(),quaternion=quaternion_checks(),
                          fractional=fractional(),relative_orders=relative_orders(),discrete_half=discrete_half(),note="Finite exact algebra and interval witnesses only; analytical thresholds, asymptotics and completeness proved in CONTINUUM.md."),indent=2,sort_keys=True))


if __name__=="__main__":
    main()
