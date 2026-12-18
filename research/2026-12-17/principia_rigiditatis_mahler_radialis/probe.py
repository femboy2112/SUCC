"""Exact native rational Mahler clocks and radial/binary rectangle checks."""
from collections import Counter
from fractions import Fraction as F
from math import comb, factorial, gcd, lcm
from bisect import bisect_right
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location(
    "rp",Path(__file__).resolve().parent.parent/"principia_rigiditatis_riesz_pascalis/probe.py")
rp=importlib.util.module_from_spec(spec);spec.loader.exec_module(rp)


def v2(n):
    if isinstance(n,F):return v2(n.numerator)-v2(n.denominator) if n else float("inf")
    if not n:return float("inf")
    n=abs(n);return (n&-n).bit_length()-1


def residue(x,Q):
    return x.numerator*pow(x.denominator,-1,Q)%Q


def clock(raw,cohort,gamma,v,m):
    A,C=rp.coh.steps(cohort);n0,m0=cohort[0][:2]
    a2,c2=v2(A),v2(C);assert a2>c2>=1
    out=[]
    for s,a,b in [(1,gamma[0],gamma[1]+v),(-1,gamma[0]+v,gamma[1])]:
        e1,e2=v2(a)+m*a2,v2(b)+m*c2
        def omega(i):
            N,M=n0+A*i,m0+C*i
            assert 0<=min(N,M) and max(N,M)<len(raw)
            return a*raw[N]+b*raw[M]
        def back(i,mod_one=False):
            z=[omega(i-j) for j in range(m)]
            if mod_one:z=[x%1 for x in z]
            return sum((-1)**(m-1-j)*comb(m-1,j)*x for j,x in enumerate(z))
        if e1==e2:
            # At the resonance the two minimal binary terms are odd,
            # hence cancel at the predicted minimum valuation.
            vmin=m-1+v2(factorial(m))+e1
            assert v2(back(1)-back(0))>vmin
            out.append(None);continue
        k=m-1+v2(factorial(m))+min(e1,e2)
        Z=[(back(i)-back(0))/2**k for i in range(len(cohort))]
        for i,x in enumerate(Z):
            assert x.denominator%2
            for j in range(i):
                assert v2(x-Z[j])==v2(i-j)
        q=(len(Z)-1).bit_length();Q=2**q
        labels=[residue(z,Q) for z in Z]
        assert len(set(labels))==len(Z)
        # Reduced real phases generally cannot replace rational lifts.
        bad=sum(v2((back(i,True)-back(0,True))/2**k)!=v2(i) for i in range(1,len(Z)))
        out.append(dict(s=s,scale=k,phases=[omega(i)%1 for i in range(len(Z))],
                        marks=Z, reduced_phase_failures=bad,labels=labels))
    return out


def add(a,b,scale=1):
    for k,v in b.items():a[k]+=scale*v
    return a


def clean(a):return {k:v for k,v in a.items() if v}


def pair(a,b,q=None,cross=False):
    out=Counter()
    for s,x,l in a:
        for t,y,k in b:
            if q is not None:
                if (l-k)%2**q:continue
                if cross and (l-k)%2**(q+1)==0:continue
            out[(x-y)%1]+=s*t
    return out


def rectangles(blocks,B,qstar):
    D=len(blocks)
    def W(a,r):return [x for b in range(max(0,a),min(D,a+r)) for x in blocks[b]]
    cache={}
    def G(r,q):
        if (r,q) not in cache:
            out=Counter();occ=0
            for a in range(1-r,D):
                w=W(a,r);add(out,pair(w,w,q))
                c=Counter(l%2**q for _,_,l in w)
                occ+=sum(v*v for v in c.values())
            assert occ<=4*r*B*((B+2**q-1)//2**q)
            cache[r,q]=out
        return cache[r,q]
    def U(r,q):return add(Counter(),G(r,q),F(1,r*B*B))
    radii=[1]
    while radii[-1]<D:radii.append(2*radii[-1])
    total=Counter()
    for j,r in enumerate(radii):
        for q in range(qstar):
            lhs=add(Counter(),G(2*r,q))
            add(lhs,G(r,q),-2);add(lhs,G(2*r,q+1),-1);add(lhs,G(r,q+1),2)
            rhs=Counter()
            for a in range(1-2*r,D):
                left,right=W(a,r),W(a+r,r)
                add(rhs,pair(left,right,q,True));add(rhs,pair(right,left,q,True))
            assert clean(lhs)==clean(rhs)
            add(total,lhs,F(2 if j==len(radii)-1 else 1,2*r*B*B))
    # Independently compute full selected energy and corner corrections.
    flat=[x for b in blocks for x in b]
    tgt=add(Counter(),pair(flat,flat),F(1,B*B))
    add(tgt,pair(flat,flat,qstar),-F(1,B*B))
    add(tgt,U(1,0),-1);add(tgt,U(1,qstar))
    assert clean(total)==clean(tgt)
    return len(radii)*qstar


def check_joint(cohort,atoms,gamma,v,p,q):
    A,C=rp.coh.steps(cohort);D=rp.tr.order(p);Q=2**q;t=(p+1)//2
    a,b=gamma
    for ell in ((1,1),(pow(16,A,p),pow(16,C,p)),(1,2)):
        cells=Counter()
        for i,(N,M,*_) in enumerate(cohort):
            for j,(x,y) in enumerate(((a,b+v),(a+v,b))):
                z=(ell[0]*x*pow(16,N-t,p)+ell[1]*y*pow(16,M-t,p))%p
                cells[atoms[j]["labels"][i]%Q,z]+=1
        if all((x%p or y%p) for x,y in ((a,b+v),(a+v,b))):
            assert max(cells.values())<=2*max(A,C)*(1+len(cohort)//lcm(D,Q))


def receipt():
    _,raw=rp.cofactor_replay(850)
    cases=[];rectangles_count=0;mutations=0
    for lo,hi,w in [(92,121,(1,1)),(92,365,(3,2)),(599,830,(3,2))]:
        r=rp.rw.cohort(lo,hi,w);A,C=rp.coh.steps(r);B=len(r)
        # Need earlier authentic addresses even for backward high order.
        assert B>=2
        N=[v[0] for v in r];ps=[p for p in range(5,2*N[-1]+1,2) if rp.tr.prime(p)]
        bs=[bisect_right(ps,2*n-1) for n in N];bs=[b-bs[0] for b in bs];D=max(bs)+1
        mn=min(n for edge in r for n in edge[:2]);p=next(p for p in range(max(5,mn),2*mn) if rp.tr.prime(p))
        orders=[1,3]
        if lo==599:orders += [8,15]
        for m in orders:
            for gamma in [(0,0),(0,16**C)]:
                a=clock(raw,r,gamma,1,m);assert all(x is not None for x in a)
                q=(B-1).bit_length()
                check_joint(r,a,gamma,1,p,q)
                mutations+=sum(x["reduced_phase_failures"] for x in a)
                # Two distinct orders at each word; limit rectangle runtime.
                count=0
                if m in (1,3) and gamma==(0,0) and lo!=599:
                    blocks=[[] for _ in range(D)]
                    for i,b in enumerate(bs):
                        for x in a:blocks[b].append((x["s"],x["phases"][i],x["labels"][i]))
                    count=rectangles(blocks,B,q);rectangles_count+=count
                    # Same label cloud, decoupled all-positive signed amplitudes.
                    mutant=[(s,F(0) if s==1 else F(1,2),l) for block in blocks for s,x,l in block]
                    assert sum(s*(1 if x==0 else -1) for s,x,l in mutant)==2*B
                cases.append(dict(word=list(w),B=B,order=m,gamma=list(gamma),
                                  scales=[x["scale"] for x in a],p=p,rectangles=count,
                                  lost_lift_failures=sum(x["reduced_phase_failures"] for x in a)))
    r=rp.rw.cohort(599,830,(3,2));A,C=rp.coh.steps(r)
    rez=clock(raw,r,(0,16**C),1,16)
    assert rez[0] is not None and rez[1] is None
    assert mutations>0 and rectangles_count>0
    return dict(parent="29c653a0ca648c75696bb800c81bbde08061b702",
                authenticated_clocks=850,cases=cases,rectangles=rectangles_count,
                lost_lift_failures=mutations,resonance_observed=True)


if __name__=="__main__":print(json.dumps(receipt(),indent=2))
