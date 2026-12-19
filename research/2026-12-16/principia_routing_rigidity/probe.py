#!/usr/bin/env python3
"""Native P/Q carry routing, Hodge triangle compensation, temporal rank gate."""
from fractions import Fraction as Q
from math import lcm,gcd
from collections import Counter
from pathlib import Path
from itertools import product
import importlib.util, json
HERE=Path(__file__).resolve().parent
P=HERE.parent/"principia_stress_transport"/"probe.py"
sp=importlib.util.spec_from_file_location("it_donor",P)
it=importlib.util.module_from_spec(sp);sp.loader.exec_module(it)
b=16
def frac(x):return x%1
def mean(xs):return sum(xs,Q(0))/len(xs)
def dot(x,y):return mean([a*c for a,c in zip(x,y)])
def aedge(t):
    t=frac(t)
    return t-Q(1,2) if t else Q(0)
def pq(n):
    h=2*n-1
    P=Q(4,8*n-7)-Q(1,2*h)-Q(1,8*n-3)-Q(1,2*(4*n-1))
    R=Q(2,4*n-3)+Q(2,8*n-5)+Q(1,2*h)-Q(1,2*(8*n-1))
    EP=lcm(h,4*n-1,8*n-7,8*n-3)
    EQ=lcm(h,4*n-3,8*n-5,8*n-1)
    g=gcd(EP,EQ);L=lcm(EP,EQ);A=EP//g;C=EQ//g
    assert g==lcm(3,h)
    s=(P-R)*L;assert s.denominator==1
    gamma=Q((int(s)*pow(C,-1,A))%A,EP) if A>1 else Q(0)
    assert 0<=gamma<Q(1,g)
    assert P-gamma==(3 if n==1 else 0)
    return P,R,gamma,g
def native(N):
    # Both true source lanes and CRT null reconstruction; gamma only
    # drives the cofactor, independent direct P sequence is a check.
    rs=[Q(0)];zs=[Q(0)];H=[1];h=1
    for n in range(1,N+1):
        r,w,z,g=pq(n);rs.append(r);zs.append(z);h=lcm(h,g);H.append(h)
    D=lcm(h,*(r.denominator for r in rs),*(z.denominator for z in zs))
    X=[0];V=[0];anc=0;k=[0];c=[0]
    for n in range(1,N+1):
        X.append((b*X[-1]+int(D*zs[n]))%D)
        unit=D//H[n];an=X[n]%unit
        kick=(Q(b*anc-an,D)+zs[n])*H[n];assert kick.denominator==1
        c.append(int(kick))
        k.append((b*(H[n]//H[n-1])*k[-1]+c[-1])%H[n])
        V.append(k[-1]*unit)
        assert V[-1]+an==X[-1]
        anc=an
    return D,X,V,H,k,c,zs,rs
def independent(N):
    D,X,V,H,k,c,zs,rs=native(N)
    xp=xq=Q(0);null=Q(0)
    for n in range(1,N+1):
        r,w,gamma,_=pq(n)
        xp=frac(b*xp+it.force(n));xq=frac(b*xq+w)
        null=frac(b*null+(r-w))
        assert frac(xp-xq)==null and xp==Q(X[n],D)
        assert Q(k[n],H[n])==Q(V[n],D)
    return N
def carry_residue(n,l,H,k,c):
    z=(pow(b,l-n,H[l])-1)*(H[l]//H[n])*k[n]
    z+=sum(pow(b,l-t,H[l])*(H[l]//H[t])*c[t] for t in range(n+1,l+1))
    return z%H[l]

def edge_dot(A,C):return mean([a*z for ar,cr in zip(A,C) for a,z in zip(ar,cr)])
def div(A):return [mean([row[j] for row in A]) for j in range(len(A))]
def grad(x):return [[v-u for v in x] for u in x]
def mat_sub(A,B):return [[a-z for a,z in zip(r,s)] for r,s in zip(A,B)]
def mat_scale(A,c):return [[c*z for z in r] for r in A]
def curl(A,i,j,k):return A[i][j]+A[j][k]+A[k][i]
def rank_hodge(xs,carried=None):
    N=len(xs);ys=[frac(b*x) for x in xs]
    A=[[aedge(y-x) for y in xs] for x in xs]
    T=[[aedge(y-x) for y in ys] for x in ys]
    E=mat_sub(mat_scale(A,b),T)
    if carried is not None:
        H,k,c,start=carried
        for i in range(N):
            for j in range(i+1,N):
                n=start+i;l=start+j;R=carry_residue(n,l,H,k,c);h=H[l]
                u=Q(R,h)
                assert A[i][j]==aedge(u)
                assert gcd(h,b)==1
                assert E[i][j]==(Q((b*R)//h)-Q(b-1,2) if R else 0)
    rho,J,F=it.ranks(xs);tau,JT,FT=it.ranks(ys)
    chi=div(E)
    assert div(A)==rho and div(T)==tau and chi==[b*x-y for x,y in zip(rho,tau)]
    A0=mat_sub(A,grad(rho));T0=mat_sub(T,grad(tau));E0=mat_sub(E,grad(chi))
    assert not any(div(A0)) and not any(div(T0)) and not any(div(E0))
    curls=[];curlt=[];curle=[];flips=both=0
    for i,j,k in product(range(N),repeat=3):
        a=curl(A,i,j,k);z=curl(T,i,j,k);e=curl(E,i,j,k)
        assert a in (0,Q(1,2),-Q(1,2)) and z in (0,Q(1,2),-Q(1,2))
        assert e==b*a-z
        curls.append(a);curlt.append(z);curle.append(e)
        both+=bool(a and z);flips+=bool(a*z<0)
    p=mean([4*a*a for a in curls]);pt=mean([4*a*a for a in curlt])
    at=Q(both-2*flips,4*N**3)
    assert dot(curls,curlt)==at
    assert edge_dot(A0,A0)==p/12 and edge_dot(T0,T0)==pt/12
    assert edge_dot(A0,E0)==dot(curls,curle)/3
    assert edge_dot(E0,E0)==dot(curle,curle)/3
    assert edge_dot(E0,E0)==(b*b*p+pt-2*b*Q(both-2*flips,N**3))/12
    C=dot(rho,chi);U=dot(chi,chi);V=dot(rho,rho);VT=dot(tau,tau)
    assert 2*C==edge_dot(A,E)-edge_dot(A0,E0)
    assert 2*U==edge_dot(E,E)-edge_dot(E0,E0)
    # The oriented triangle cross moment cancels in net compensation.
    assert 2*b*C-U==b*b*V-VT
    assert 2*(2*b*C-U)==b*b*edge_dot(A,A)-edge_dot(T,T)-b*b*p/12+pt/12
    assert J-Q(1,b*b)*JT==2*Q(1,b*b)*(2*b*C-U)+F-FT/Q(b*b)
    M=dot([x-y for x,y in zip(rho,tau)],[x-y for x,y in zip(rho,tau)])
    assert C==(b-1)*V+(V-VT+M)/2
    assert U==(b-1)**2*V+(b-1)*(V-VT)+b*M
    return {"N":N,"flips":flips,"both_oriented":both,"compensated":str(2*b*C-U),"rank_mismatch":str(M)}
def fast_ranks(X,D):
    N=len(X);ct=Counter(X);i=0;RR={}
    for x in sorted(ct):
        RR[x]=2*i+ct[x];i+=ct[x]
    s=sum(X)
    # rho=(2 N x - 2 sum X + N D - 2 rank D)/(2ND)
    return [2*N*x-2*s+N*D-RR[x]*D for x in X],sum(c**3 for c in ct.values())
def interval(q,scale=10**12):
    a=(q*scale).__floor__();return [a,a if q*scale==a else a+1]
def summary(X,D,B,qs=None):
    x=X[B:2*B];Y=[b*a%D for a in x];Z=X[B+1:2*B+1]
    rho,f=fast_ranks(x,D);tau,ft=fast_ranks(Y,D);end,fn=fast_ranks(Z,D)
    den=4*B**3*D*D
    V=Q(sum(a*a for a in rho),den);VT=Q(sum(a*a for a in tau),den)
    VN=Q(sum(a*a for a in end),den)
    chi=[b*a-z for a,z in zip(rho,tau)]
    eta=[z-y for z,y in zip(end,tau)]
    M=Q(sum((a-y)**2 for a,y in zip(rho,tau)),den)
    W=Q(sum(e*e for e in eta),den)
    N=Q(sum((a-z)**2 for a,z in zip(rho,end)),den)
    C=Q(sum(a*c for a,c in zip(rho,chi)),den);U=Q(sum(c*c for c in chi),den)
    assert 2*b*C-U==b*b*V-VT
    assert C==(b-1)*V+(V-VT+M)/2
    assert U==(b-1)**2*V+(b-1)*(V-VT)+b*M
    # 3+1 Gram null, rho_next=b*rho-chi+eta, exact all coordinates.
    assert all(z==b*r-c+e for z,r,c,e in zip(end,rho,chi,eta))
    # Direct rank mapping to a standard independent exact implementation.
    if B<=16:
        rr,_,ff=it.ranks([Q(z,D) for z in x])
        assert rr==[Q(a,2*B*D) for a in rho] and ff==Q(f,6*B**3)
    return {"B":B,"D_bits":D.bit_length(),"rank_energy":interval(V),
            "rank_time_mismatch":interval(M),"rank_successor_mismatch":interval(N),
            "direct_source_rank_work":interval(W),"routing_covariance":interval(C),
            "routing_self_energy":interval(U),"net_compensation":interval(2*b*C-U),
            "neutral_residual":interval(V-VT),"tie_floor":str(Q(f,6*B**3))}
def lock(rs,B):
    # same literal forcing, choose terminal zero at 3B, exact rational seed
    t=Q(0);x=[Q(0)]*(3*B+1)
    for n in range(3*B,0,-1):
        t=(t+rs[n])/b;x[n-1]=frac(-t)
    D=lcm(*(z.denominator for z in x))
    X=[int(D*z) for z in x]
    out=summary(X,D,B)
    assert Q(out["rank_energy"][0],10**12)>Q(1,13) # near delta, internal quantile variance
    return out
def atomic_controls():
    # Exact equal spacing and period for the frozen atomic ergodic cases.
    n=0;witness=[]
    for q in (1,3,5,9,15,25,27,45,75,81):
        for c in (1,2,7):
            if gcd(q,c)!=1:continue
            x=Q(c,(b-1)*q);seq=[];y=x
            for _ in range(q):seq.append(y);y=frac(b*y)
            assert y==x and len(set(seq))==q
            rho,_,_=it.ranks(seq);assert not any(rho)
            n+=1
            if c==1:witness.append({"q":q,"root":str(x)})
    # Irregular fixed-point mixtures: temporal rank zero but stress>0.
    xs=[Q(0)]*3+[Q(1,15)]*2+[Q(7,15)]
    xx=[frac(b*x) for x in xs]
    assert xx==xs and it.energy(xs)>0
    # Distinct near-grid/near-delta approximations: exact tie-free
    # finite clouds can converge atomically. Frozen rank mismatch even
    # at nonzero rank stress, as long as order is retained.
    near=[]
    for N in (8,16,64,256):
        D=N**3*16;X=[i for i in range(N)]
        rho,f=fast_ranks(X,D);tau,ft=fast_ranks([b*x%D for x in X],D)
        V=Q(sum(x*x for x in rho),4*N**3*D*D)
        M=Q(sum((x-y)**2 for x,y in zip(rho,tau)),4*N**3*D*D)
        assert f==N and M<Q(1,N*N) and V>Q(1,13)
        near.append({"N":N,"rank_energy":interval(V),"mismatch":interval(M)})
    return {"cycles":n,"roots":witness,"fixed_point_mixture":str(it.energy(xs)),
            "near_atomic":near}
def bernoulli(p):
    # Independent closed moment calculation for a stationary non-atomic
    # Bernoulli digit law. U=distributional rank is uniform.
    assert len(p)==b and sum(p)==1 and max(p)<1
    pref=[sum(p[:i]) for i in range(b)]
    E=lambda xs:sum(w*x for w,x in zip(p,xs))
    ma=E(list(range(b)));va=E([(i-ma)**2 for i in range(b)])
    mx=ma/(b-1);vx=va/(b*b-1);ex2=vx+mx*mx
    eu=Q(1,2);eu2=Q(1,3)
    k=E(p)
    xu=(E([i*pref[i] for i in range(b)])+E([i*p[i] for i in range(b)])*eu+E(pref)*mx)/(b-k)
    V=vx+Q(1,12)-2*(xu-mx*eu)
    d=-Q(b-1,b);z=[]
    for i in range(b):
        c=Q(i,b)-pref[i];e=1-p[i]
        z.append(c*c+d*d*ex2+e*e*eu2+2*c*d*mx+2*c*e*eu+2*d*e*xu)
    M=E(z)
    return V,M
def nonatomic_controls():
    u=[Q(1,b)]*b
    biased=[Q(2,17)]+[Q(1,17)]*15
    cantor=[Q(1,2)]+[Q(0)]*14+[Q(1,2)]
    assert bernoulli(u)==(0,0)
    out=[]
    for name,p in [("haar",u),("biased_full_support",biased),("singular_two_digit",cantor)]:
        v,m=bernoulli(p)
        if name!="haar":assert v>0 and m>0
        out.append({"law":name,"rank_variance":str(v),"rank_mismatch":str(m)})
    # Mixture a*delta_0 +(1-a)*Haar with invariant quantile joining:
    # atomic rank interval is fixed; continuous branch gives M=c a²(b-1)/(6b).
    a=Q(1,3);c=1-a
    out.append({"law":"mixture_delta_haar","rank_mismatch":str(c*a*a*Q(b-1,6*b))})
    return out
def pair_integral(A,B,alpha,beta):
    if not A or not B:raise ValueError("nonzero slopes")
    d=gcd(A,B)
    return Q(d*d,2*A*B)*it.K((B*alpha-A*beta)/d)
def integral_direct(A,B,alpha,beta):
    # Direct exact piecewise polynomial integral, independent of Fourier.
    from math import floor,ceil
    knots={Q(0),Q(1)}
    for slope,shift in [(A,alpha),(B,beta)]:
        lo=min(shift,shift+slope);hi=max(shift,shift+slope)
        for j in range(floor(lo),ceil(hi)+1):
            x=(j-shift)/slope
            if 0<x<1:knots.add(x)
    knots=sorted(knots);res=Q(0)
    for lo,hi in zip(knots,knots[1:]):
        mid=(lo+hi)/2
        # product of two affine functions integrated exactly by Simpson
        def poly(s):
            return (aedge(A*mid+alpha)+A*(s-mid))*(aedge(B*mid+beta)+B*(s-mid))
        res+=(hi-lo)*(poly(lo)+4*poly(mid)+poly(hi))/6
    return res
def reference(B):
    D,X,V,H,k,c,zs,rs=native(2*B+1)
    xs=[Q(x,D) for x in X[B:2*B]]
    pw=[b**i for i in range(B)]
    VV=Q(0);VT=Q(0);cross=Q(0)
    for j in range(B):
        for i in range(B):
            if i==j:continue
            A=pw[j]-pw[i];a=xs[j]-xs[i]
            for k in range(B):
                if k==j:continue
                C=pw[j]-pw[k];c=xs[j]-xs[k]
                VV+=pair_integral(A,C,a,c)
                VT+=pair_integral(b*A,b*C,b*a,b*c)
                cross+=pair_integral(A,b*C,a,b*c)
    VV/=B**3;VT/=B**3;cross/=B**3
    V0=Q(B-1,12*B*B);K=Q(b*b*(b+1),2*(b-1)**4)
    assert abs(VV-V0)<=K/B**2 and abs(VT-V0)<=K/B**2
    assert abs(cross-V0/b)<=b*K/B**2
    return {"B":B,"V":interval(VV),"VT":interval(VT),"cross":interval(cross),
            "mismatch":interval(VV+VT-2*cross),"reference_mismatch_leading":interval(2*(1-Q(1,b))*V0)}
def reference_controls():
    checks=0
    for A,B in [(2,3),(-4,6),(15,16),(1,1),(1,16),(-5,-7)]:
        a=Q(2,7);c=Q(4,9)
        assert pair_integral(A,B,a,c)==integral_direct(A,B,a,c)
        checks+=1
    return {"piecewise_controls":checks,"reference":[reference(B) for B in (4,8,16,31)]}
def run():
    indep=independent(127);r=[]
    for B in (8,15,23):
        D,X,V,H,k,c,zs,rs=native(3*B+1)
        r.append(rank_hodge([Q(x,D) for x in V[B:2*B]],(H,k,c,B)))
    # Hostile ties, even conductor collapses under T, triple orientation flips.
    for xs in ([Q(0),Q(0),Q(1,16),Q(7,15)],
               [Q(0),Q(2,17),Q(11,17),Q(16,17)],
               [Q(0),Q(1,16),Q(1,8),Q(3,16)],
               [Q(1,3)]*4):
        r.append(rank_hodge(xs))
    samples=[]
    for B in (16,31,67,128,257,512,1024,2048):
        D,X,V,H,k,c,zs,rs=native(3*B+1)
        h=H[-1];vv=[x//(D//h) for x in V]
        rec={"raw":summary(X,D,B),"cofactor":summary(vv,h,B)}
        if B<=512:rec["wrong_origin"]=lock(rs,B)
        samples.append(rec)
    return {"independent_PQ_clocks":indep,"hodge":r,"samples":samples,
            "atomic":atomic_controls(),"nonatomic":nonatomic_controls(),"reference":reference_controls(),"enclosure_units":"1e-12"}
if __name__=="__main__":
    r=run();(HERE/"probe.json").write_text(json.dumps(r,indent=2)+"\n");print(json.dumps(r,indent=2))
