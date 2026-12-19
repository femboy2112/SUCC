"""Authentic prime-pole rotor blocks and conditional Fourier-bin estimates."""
from fractions import Fraction as F
from collections import Counter
from itertools import groupby
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location(
    "mang",Path(__file__).resolve().parent.parent/
    "principia_rigiditatis_mangoldtianae/probe.py")
mg=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mg)
rw,ar,cr=mg.rw,mg.ar,mg.cr
POLES=((8,-7),(8,-3),(2,-1),(4,-1))


def val(n):
    return ar.oc.val(n,3)


def residue(x,q):
    return x.numerator*pow(x.denominator,-1,q)%q


def mark(U):
    d=mg.depth(U)
    return d,residue(3**d*U,3**d)


def events(lo,hi,d,k):
    """High pole locations in (lo,hi], including potentially cancelling poles."""
    q=3**(d-k+1)
    return sorted({n for a,b in POLES for n in range(lo+1+((-b*pow(a,-1,q)-lo-1)%q),hi+1,q)})


def reconstruct(lo,hi,d,k,b):
    """Actual future coarse mark from the past boundary and sparse native events."""
    q=3**k
    B=b*pow(16,hi-lo,q)
    for N in events(lo,hi,d,k):
        r=3**d*cr.force(N)
        B+=residue(r,q)*pow(16,hi-N,q)
    return B%q


def split_segments(nodes,raw):
    def key(N):
        d,b=mark(raw[N])
        return (d,*ar.active_window(d,b))
    return [(key,list(seq)) for key,seq in groupby(nodes,key)]


def one_bound(nodes,raw,v,E,r):
    """Rigorous occupancy bound for all conditional bins in one active segment."""
    d,_=mark(raw[nodes[0]])
    count=len(nodes); A=nodes[1]-nodes[0] if count>1 else 1
    cap=min(d-1-r-val(abs(v)),d)
    best=F(count); best_k=0
    for k in range(1,cap+1):
        ev=events(nodes[0],nodes[-1],d,k)
        period=3**max(0,k-1-val(A))
        bound=F(count,period)+len(ev)+1
        if bound<best:
            best=bound;best_k=k
    return best,best_k


def frequency(U,v,E,r=0):
    d,b=mark(U)
    return (v*b*3**(E-d))%3**(E-1-r)


def profile(rows,raw,v,r):
    N=[x[0] for x in rows]; M=[x[1] for x in rows]
    E=max(mg.depth(raw[n]) for n in N+M)
    assert 0<=r<=E-1 and v
    counts=Counter(frequency(raw[n],v,E,r) for n in N+M)
    blocks=split_segments(N,raw)+split_segments(M,raw)
    estimates=[one_bound(nodes,raw,v,E,r) for _,nodes in blocks]
    bound=sum((b for b,k in estimates),F())
    assert max(counts.values())<=bound
    return dict(E=E,r=r,v=v,count=len(rows),bins=len(counts),max_bin=max(counts.values()),
        occupancy_bound=bound,precisions=[k for b,k in estimates],
        normalized_rms_sq_bound=min(F(4),2*bound/len(rows)))


def phase(U,t):
    d,b=mark(U)
    return (U+F(t*b,3**(d-1)))%1


def conditional_work(rows,raw,r,t0=0):
    N=[x[0] for x in rows];M=[x[1] for x in rows]
    E=max(mg.depth(raw[n]) for n in N+M)
    q=3**(E-1-r)
    assert 0<=t0<3**r
    values=[]
    for j in range(q):
        t=t0+3**r*j
        values.append(sum((w*(rw.p(phase(raw[M],t))-rw.p(phase(raw[N],t)))
                           for N,M,K,w in rows),F())/len(rows))
    return dict(r=r,E=E,q=q,t0=t0,mean=sum(values,F())/q,
                mean_sq=sum((v*v for v in values),F())/q,first=values[0])


def relative_rate(U,V,H,s):
    """Exact nonresonant depth offset of the relative-bin rotor difference."""
    d,b=mark(U);e,c=mark(V);D=max(d,e)
    vs=D-d+1;vt=D-e+2
    if vs!=vt:return min(vs,vt)
    return vs if (c*2**s-b*2**H)%3 else None


def divided2(values, xs):
    return sum((F(y,(x-xs[(i+1)%3])*(x-xs[(i+2)%3]))
                for i,(x,y) in enumerate(zip(xs,values))),F())


def rel_frequency(U,V,v,E,r):
    d,b=mark(U);e,c=mark(V)
    return v*(3**(E-e)*c-3**(E-d)*b)%3**(E-1-r)


def relative_profile(rows,raw,v,r):
    E=max(mg.depth(raw[n]) for row in rows for n in row[:2])
    bins=Counter(rel_frequency(raw[N],raw[M],v,E,r) for N,M,_,_ in rows)
    def key(row):
        N,M,_,_=row;d,b=mark(raw[N]);e,c=mark(raw[M])
        return d,e,ar.active_window(d,b),ar.active_window(e,c)
    bound=F()
    for (d,e,_,_),items in groupby(rows,key):
        block=list(items);D=max(d,e);best=F(len(block))
        for k in range(1,min(d,e,D-1-r-val(abs(v)))+1):
            n0,m0=block[0][:2];n1,m1=block[-1][:2]
            event_bound=1+len(events(n0,n1,d,k))+len(events(m0,m1,e,k))
            # Nonresonant classes have period >=3^(k-2).
            # Resonant classes split into j mod3 and at most two
            # residue classes mod3^u on each resulting sub-index.
            u=max(0,(k-4)//2)
            estimate=F(len(block),3**max(0,k-2))+event_bound
            estimate=max(estimate,F(2*len(block),3**u)+6*event_bound)
            best=min(best,estimate)
        bound+=best
    assert max(bins.values())<=bound
    return dict(v=v,r=r,E=E,count=len(rows),max_bin=max(bins.values()),occupancy_bound=bound,
                normalized_rms_sq_bound=min(F(1),bound/len(rows)))


def receipt():
    raw,_,_=rw.sew(1800)
    profiles=[]; records=[]
    for a in range(3,9):
        q=3**a
        cuts=[(q+1)//4,(3*q+7)//8] if a%2 else [(q+7)//8,(q+1)//2,(5*q+3)//8,(3*q+1)//4]
        for lo,hi in zip(cuts,cuts[1:]):
            for word in ((1,1),(2,1),(1,2),(3,2),(1,1,1)):
                rows=rw.cohort(lo,hi,word)
                if not rows or max(max(row[:3]) for row in rows)>1800:continue
                E=max(mg.depth(raw[n]) for row in rows for n in row[:2])
                modes=[profile(rows,raw,v,r) for v in (1,3,7,27) for r in sorted({0,(E-1)//2,E-1})]
                H=sum(word);s=H-word[0]
                rates=Counter(relative_rate(raw[N],raw[M],H,s) for N,M,_,_ in rows)
                profiles.append(dict(a=a,lo=lo,hi=hi,word=word,count=len(rows),modes=modes,
                      relative_rates={str(k):v for k,v in rates.items()},
                      relative_modes=[relative_profile(rows,raw,1,r) for r in sorted({0,(E-1)//2,E-1})]))
                if a in (3,5,7) and word==(3,2):
                    records.extend(dict(a=a,word=word,**conditional_work(rows,raw,r)) for r in sorted({0,(E-1)//2,E-1}))
    return dict(parent="0dbc701b573584945c75aeee614155e3e86c1479",profiles=profiles,conditional=records)


if __name__=="__main__":
    print(json.dumps(receipt(),default=str,indent=2))
