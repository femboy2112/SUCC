#!/usr/bin/env python3
"""Exact BBP interference stress, seam transport, and sliding-window sweep."""
from fractions import Fraction as Q
from math import lcm, gcd
from bisect import bisect_left,bisect_right
from pathlib import Path
from collections import Counter
import json, random
B0=16
HERE=Path(__file__).resolve().parent
def frac(x):return x%1
def force(n):
    s=8*n-7
    return Q(4,s)-Q(2,s+3)-Q(1,s+4)-Q(1,s+5)
def K(x):
    t=frac(x);return t*t-t+Q(1,6)
def mean(xs):return sum(xs,Q(0))/len(xs)
def variance(xs):
    z=mean(xs);return mean([(x-z)**2 for x in xs])
def energy(xs):return sum((K(y-x) for x in xs for y in xs),Q(0))/len(xs)**2
def ranks(xs):
    N=len(xs);c=Counter(xs);r={};k=0
    for x in sorted(c):
        r[x]=Q(2*k+c[x],2*N);k+=c[x]
    avg=mean(xs);d=[x-avg+Q(1,2)-r[x] for x in xs]
    floor=Q(sum(v**3 for v in c.values()),6*N**3)
    J=energy(xs)
    assert mean(d)==0 and J==2*mean([x*x for x in d])+floor
    return d,J,floor
def seam(t,delta):
    assert -1<delta<1
    if t==0:return abs(delta)
    return 2*max(Q(0),-t-delta,t+delta-1)
def winding(t,delta):
    u=t+delta
    return Q(u.__floor__())-Q(int(frac(u)==0)-int(t==0),2)
def work(xs,qs):
    N=len(xs);xs=list(map(frac,xs))
    assert max(qs)-min(qs)<1
    d,J,floor=ranks(xs);qbar=mean(qs)
    cv=mean([(q-qbar)*x for q,x in zip(qs,d)])
    var=variance(qs)
    loss=Q(0);current=Q(0);flux=[Q(0)]*N
    for i in range(N):
        for j in range(i+1,N):
            t=frac(xs[j]-xs[i]);delta=qs[j]-qs[i]
            kp=2*t-1 if t else 0
            defect=seam(t,delta)
            assert K(t+delta)-K(t)==kp*delta+delta**2-defect
            loss+=2*defect/N**2
            w=winding(t,delta);flux[j]+=w;flux[i]-=w
            current+=2*abs(w)/N**2
    ys=[frac(x+q) for x,q in zip(xs,qs)]
    d2,J2,floor2=ranks(ys);W=J2-J
    dd=[u-v for u,v in zip(d2,d)]
    assert dd==[q-qbar-w/N for q,w in zip(qs,flux)] and sum(flux)==0
    l1=mean(list(map(abs,dd)));l2=mean([z*z for z in dd])
    drift=mean([abs(q-qbar) for q in qs])
    assert l2<=l1<=drift+current
    assert W==4*cv+2*var-loss
    assert cv*cv<=var*(J-floor)/2
    # Lipschitz bound for the square root of excess above the universal
    # equal-weight floor, verified without taking floating square roots.
    for E,F in [(J-Q(1,6*N*N),J2-Q(1,6*N*N)),
                (J2-Q(1,6*N*N),J-Q(1,6*N*N))]:
        z=F-E-2*var
        assert z<=0 or z*z<=8*var*E
    return W,4*cv,2*var,loss,l1,l2,current,drift

def arithmetic(N):
    # One common denominator, exact modular integer replay.
    rs=[Q(0)]+[force(n) for n in range(1,N+1)]
    hs=[1];h=3
    for n in range(1,N+1):
        h=lcm(h,2*n-1);hs.append(h)
    D=lcm(h,*(r.denominator for r in rs))
    x=[0];v=[0];aa=[0];qs=[Q(0)]
    for n in range(1,N+1):
        x.append((16*x[-1]+int(D*rs[n]))%D)
        assert D%hs[n]==0
        unit=D//hs[n]
        v.append(x[n]//unit*unit)
        aa.append(x[n]-v[n])
        q=rs[n]+Q(16*aa[n-1]-aa[n],D)
        qs.append(q)
        assert (16*v[n-1]+int(D*q))%D==v[n]
        assert 0<=aa[n]<unit
    return D,x,v,hs,qs,rs

def independent_small(N):
    D,x,v,H,q,rs=arithmetic(N)
    X=Q(0);h=3
    for n in range(1,N+1):
        # independent split-pole recurrence, not common denominator source
        y=8*n-7
        f=Q(6,y*(y+3))+Q(4,y*(y+4))+Q(5,y*(y+5))
        X=frac(16*X+f);h=lcm(h,2*n-1)
        assert X==Q(x[n],D) and Q((h*X).__floor__(),h)==Q(v[n],D)
    return N

def refractory(A,b=16):
    assert 0<A<1
    # Largest R>=0 for which A(1+b+...+b^R)<1.
    R=0;s=A
    while b*s+A<1:
        s=b*s+A;R+=1
    return R

def lag_probe(xs,qs,B,m=1):
    # xs, qs indexed by clock; current windows j=0..B-1 move one step.
    # Each lag has its own force difference bound.
    total=Q(0);events=0;bounds=[];cross=Q(0);cur=Q(0);curbound=Q(0)
    for lag in range(1,B):
        nn=range(B,3*B-1-lag)
        a=[m*(qs[n+1]-qs[n+lag+1]) for n in nn]
        assert min(a)>0 and max(a)<1
        A=max(a);R=refractory(A)
        prev=None;count=0
        for n,an in zip(nn,a):
            t=frac(16*m*(xs[n+lag]-xs[n]))
            assert frac(m*(xs[n+lag+1]-xs[n+1]))==frac(t-an)
            w=max(0,min(B-1,n-B)-max(0,n+lag-(2*B-1))+1)
            defect=seam(t,-an)
            total+=Q(2*w,B*B)*defect
            wn=winding(t,-an);assert wn<=0
            cur+=Q(2*w,B*B)*abs(wn)
            if t<an:
                assert defect>0
                if prev is not None:assert n-prev>=R+1
                prev=n;count+=1;events+=1
            else:assert defect==0
        limit=1+(len(a)-1)//(R+1)
        assert count<=limit
        cross+=Q(4,B)*A*limit
        curbound+=Q(2,B)*(2*limit+1)
        bounds.append(R)
    assert total<=cross and cur<=curbound
    return total,events,min(bounds),cross,cur,curbound

def direct_transport(B,kind,m):
    D,x,v,H,qs,rs=arithmetic(3*B+1)
    xs=[Q(i,D) for i in (x if kind=="raw" else v)]
    q=rs if kind=="raw" else qs
    # Cofactor eventual monotonicity is an asymptotic theorem; finite
    # checks run only at declared B where positive lag shear is observed.
    lagloss,ev,R,bnd,cur,cub=lag_probe(xs,q,B,m)
    sums=[Q(0)]*8;S=Q(0);Jsum=Q(0)
    for j in range(B):
        ids=range(B+j,2*B+j)
        w=work([frac(m*16*xs[n]) for n in ids],[m*q[n+1] for n in ids])
        sums=[s+t for s,t in zip(sums,w)]
        J=energy([frac(m*xs[n]) for n in ids]);Jsum+=J
        S+=J-Q(1,256)*energy([frac(m*16*xs[n]) for n in ids])
    J0=energy([frac(m*xs[n]) for n in range(B,2*B)])
    Jd=energy([frac(m*xs[n]) for n in range(2*B,3*B)])
    assert S==Q(255,256)*Jsum+Q(1,256)*(J0-Jd+sums[0])
    assert sums[3]==lagloss and sums[6]==cur
    assert sums[5]<=sums[4]<=sums[7]+cub
    return {"B":B,"kind":kind,"m":m,"seam_events":ev,"minimum_refractory":R,
            "work":repr(float(sums[0])),"bulk_covariance":repr(float(sums[1])),
            "quadratic":repr(float(sums[2])),"seam_loss":repr(float(sums[3])),
            "seam_upper":repr(float(bnd)),"stress":repr(float(S)),
            "rank_l1":repr(float(sums[4])),"rank_l2_squared":repr(float(sums[5])),
            "rank_current":repr(float(cur)),"rank_current_upper":repr(float(cub))}
class Sweep:
    """Compressed rank tree: O(log B) queries, exact integer numerators."""
    def __init__(self,allxs,D,tent=False):
        self.z=sorted(set(allxs));self.idx={x:i+1 for i,x in enumerate(self.z)}
        self.fc=[0]*(len(self.z)+1);self.fs=[0]*(len(self.z)+1)
        self.D=D;self.N=0;self.s=0;self.s2=0;self.abs2=0;self.g=0;self.tent=tent
    def pref(self,i):
        c=s=0
        while i:
            c+=self.fc[i];s+=self.fs[i];i-=i&-i
        return c,s
    def interval(self,a,b):
        if a>b:return 0,0
        c,s=self.pref(bisect_right(self.z,b))
        e,t=self.pref(bisect_left(self.z,a))
        return c-e,s-t
    def distance(self,x):
        c,s=self.pref(bisect_right(self.z,x))
        return x*c-s+(self.s-s)-x*(self.N-c)
    def tent_cross(self,x):
        D=self.D;R=D//16;result=0
        for shift in (-D,0,D):
            c,s=self.interval(x-R-shift,x-shift)
            result+=c*D-16*(x*c-s-shift*c)
            c,s=self.interval(x+1-shift,x+R-shift)
            result+=c*D-16*(s+shift*c-x*c)
        return result
    def change(self,x,sgn):
        assert sgn in (1,-1)
        dis=self.distance(x);self.abs2+=sgn*2*dis
        if self.tent:
            c=self.tent_cross(x)
            self.g+=sgn*2*c+self.D
        i=self.idx[x]
        while i<len(self.fc):
            self.fc[i]+=sgn;self.fs[i]+=sgn*x;i+=i&-i
        self.N+=sgn;self.s+=sgn*x;self.s2+=sgn*x*x
    def Jnum(self):
        N=self.N;D=self.D
        return N*N*D*D+12*(N*self.s2-self.s*self.s)-6*D*self.abs2

def sweep(xs,D,B,check=False):
    x=xs[B:3*B-1];y=[16*a%D for a in x]
    A=Sweep(x,D,True);C=Sweep(y,D)
    for a,c in zip(x[:B],y[:B]):A.change(a,1);C.change(c,1)
    SN=GN=JN=0;den=6*B*B*D*D
    for j in range(B):
        jn=A.Jnum();kn=C.Jnum();JN+=jn
        SN+=256*jn-kn;GN+=A.g
        if check:
            xx=[Q(a,D) for a in x[j:j+B]]
            yy=[Q(a,D) for a in y[j:j+B]]
            assert Q(jn,den)==energy(xx) and Q(kn,den)==energy(yy)
            G=sum((max(Q(0),1-16*min(frac(s-t),frac(t-s))) for s in xx for t in xx),Q(0))
            assert Q(A.g,D)==G
        if j+1<B:
            A.change(x[j],-1);C.change(y[j],-1)
            A.change(x[j+B],1);C.change(y[j+B],1)
    S=Q(SN,256*den);G=Q(GN,D)
    excess=16*G/(B*B)-B
    assert 8*S<=excess<=512*S
    return S,G,Q(JN,den)

def primes_to(n):
    prime=bytearray(b'\x01')*(n+1);prime[0:2]=b'\x00\x00'
    for p in range(2,int(n**.5)+1):
        if prime[p]:prime[p*p:n+1:p]=bytes((n-p*p)//p+1)
    return prime
def birth_checks(B,D,x,m=1,full=False):
    P=primes_to(24*B+8)
    births={t:[p for p in (8*t-7,8*t-3) if P[p] and m%p]
            for t in range(B,3*B)}
    block={};j=0
    for t in range(B,3*B):
        if births[t]:j+=1
        block[t]=j
    # Exact tie floor on all overlapping windows, measured independently
    # of the prime-birth upper bound.
    max_tie=max_block=0;max_floor=Q(0);pairchecks=0
    scaled=[m*a%D for a in x]
    for j in (range(B) if B<=257 else (0,B//2,B-1)):
        ids=range(B+j,2*B+j)
        phases=[scaled[n] for n in ids]
        cnt=Counter(phases);bc=Counter(block[n] for n in ids)
        groups={}
        for n,a in zip(ids,phases):
            if a in groups:assert groups[a]==block[n]
            else:groups[a]=block[n]
        max_tie=max(max_tie,max(cnt.values()));max_block=max(max_block,max(bc.values()))
        floor=Q(sum(c**3 for c in cnt.values()),6*B**3)
        assert floor<=Q(sum(c**3 for c in bc.values()),6*B**3)
        max_floor=max(max_floor,floor)
    if full:
        for n in range(B,2*B):
            for l in range(n+1,n+B):
                mark=[p for t in range(n+1,l+1) for p in births[t]]
                if mark:
                    den=D//gcd(D,m*(x[l]-x[n]))
                    assert all(den%p==0 for p in mark)
                    pairchecks+=1
    return {"max_tie":max_tie,"max_birth_block":max_block,
            "max_tie_floor":str(max_floor),"exact_pair_den_checks":pairchecks}

def enclose(q,scale=10**12):
    z=q*scale;a=z.__floor__();return [a,a if z==a else a+1]
def summaries(B):
    D,x,v,H,qs,rs=arithmetic(3*B+1)
    h=H[-1]
    vv=[a//(D//h) for a in v]
    S,G,J=sweep(vv,h,B,check=B<=16)
    # Exact input variance budget at linear depth, rank telescoping.
    # rolling integer first/second moments in common denominator D
    qi=[int(D*q) for q in qs]
    assert all(Q(i,D)==q for i,q in zip(qi,qs))
    w=qi[B+1:2*B+1];s=sum(w);s2=sum(a*a for a in w);V=0
    for j in range(B):
        V+=B*s2-s*s
        if j+1<B:
            a=qi[B+1+j];c=qi[2*B+1+j]
            s+=c-a;s2+=c*c-a*a
    varsum=Q(V,B*B*D*D)
    ans={"B":B,"conductor_bits":h.bit_length(),"stress":repr(float(S)),
         "weighted_tent_excess_per_depth":repr(float(16*G/B**3-1)),
         "average_J":repr(float(J/B)),
         "B_cubed_kick_variance":repr(float(B**3*varsum)),
         "exact_enclosures_units_1e_minus_12":{
             "stress":enclose(S),"tent_excess_per_depth":enclose(16*G/B**3-1),
             "average_J":enclose(J/B),"B_cubed_kick_variance":enclose(B**3*varsum)},
         "raw_birth_control":birth_checks(B,D,x,full=B<=67)}
    if B<=512:
        # Same literal forcing, exact rational wrong origin from terminal zero.
        # Independent raw backward finite lock, sufficient to falsify
        # local-force work => selected stress.
        # Grow a rational tail backwards directly (not modular inverse).
        tt=Q(0)
        phases=[Q(0)]*(3*B+2)
        for n in range(3*B,0,-1):
            tt=(tt+rs[n])/16;phases[n-1]=frac(-tt)
        DD=lcm(*(p.denominator for p in phases))
        zz=[int(DD*p) for p in phases]
        W,GW,JW=sweep(zz,DD,B,check=False)
        for n in range(B,3*B-1):
            assert frac(16*phases[n]+rs[n+1])==phases[n+1]
        # Raw wrong-origin near-coincident lower bound, exact.
        eps=rs[B+1]/15
        assert W/B>=Q(255,1536)-2*eps
        ans["wrong_origin_stress_per_depth"]=repr(float(W/B))
        ans["wrong_origin_enclosure_units_1e_minus_12"]=enclose(W/B)
    return ans

def controls():
    cases=0
    rng=random.Random(1216)
    for N in range(1,12):
        for _ in range(12):
            xs=[Q(rng.randrange(16),16) for _ in range(N)]
            qs=[Q(rng.randrange(-7,8),32) for _ in range(N)]
            work(xs,qs);cases+=1
    # seam, no seam, tie, and common translations
    work([Q(0),Q(1,32)],[Q(0),-Q(1,16)])
    work([Q(0),Q(0)],[Q(0),-Q(1,16)])
    work([Q(0),Q(1,4)],[Q(1,8),Q(1,8)])
    # Oscillating shear refutes refractory assertion without sign.
    # At t=0 a negative kick crosses; next positive kick restores
    # zero; then another negative kick crosses, with arbitrarily small A.
    a=Q(1,16**7);z=Q(0)
    z=frac(16*z-a);assert z==1-a
    z=frac(16*z+16*a);assert z==0
    assert frac(16*z-a)==1-a
    return cases+3

def run():
    C=controls();N=independent_small(97)
    trans=[]
    for B,kind,m in [(8,"raw",1),(16,"raw",16),(31,"raw",1),
                     (16,"cofactor",1),(31,"cofactor",16),(47,"cofactor",1)]:
        trans.append(direct_transport(B,kind,m))
    D,x,v,H,q,r=arithmetic(3*31+1)
    marked=birth_checks(31,D,x,m=16*257*269,full=True)
    return {"rank_work_controls":C,"independent_source_clocks":N,"masked_births":marked,
            "transport":trans,"sweeps":[summaries(B) for B in [8,16,31,67,128,257,512,1024,2048]]}
if __name__=="__main__":
    out=run()
    (HERE/"probe.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out,indent=2))
