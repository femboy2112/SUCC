"""Exact two-rate chronological curvature, phase-register twist and fold."""
from fractions import Fraction as F
from collections import Counter,defaultdict
from math import isqrt
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location(
    "inc",Path(__file__).resolve().parent.parent/
    "principia_rigiditatis_inclusionis/probe.py")
inc=importlib.util.module_from_spec(spec)
spec.loader.exec_module(inc)
rw,mg,ar,cr=inc.rw,inc.mg,inc.ar,inc.cr


def stencil(A,C,u,v=None):
    a,b=16**A,16**C
    if a==b:
        return (0,u),(a**u,-1)
    assert v is not None and 0<u<v
    return (0,u,v),(a**u*b**v-a**v*b**u,a**v-b**v,b**u-a**u)


def annihilator(steps):
    """Ascending shift coefficients of product_(a distinct)(S-16^a)."""
    c=[1]
    for A in sorted(set(steps)):
        a=16**A; out=[0]*(len(c)+1)
        for j,x in enumerate(c):
            out[j]-=a*x;out[j+1]+=x
        c=out
    return c


def higher_curvature(legs,raw):
    c=annihilator([A for n,A,w in legs])
    lhs=F();mid=F();err=F()
    for n,A,w in legs:
        for j,k in enumerate(c):
            T,e=tail(n+A*j)
            lhs+=w*k*raw[n+A*j]
            mid-=w*k*T
            err+=abs(w*k)*e
    assert abs(lhs-mid)<=err
    return lhs,mid,err


def tail(N,terms=12):
    T=sum((cr.force(N+j)/16**j for j in range(1,terms+1)),F())
    return T,cr.force(N+terms+1)/(15*16**terms)


def curvature(n,m,A,C,u,v,raw,corr=None,anchors=None):
    offsets,c=stencil(A,C,u,v)
    lhs=F(); center=F(); err=F()
    for j,k in zip(offsets,c):
        N=n+A*j;M=m+C*j
        X,e=tail(N);Y,f=tail(M)
        if corr is None: lhs+=k*(raw[N]-raw[M])
        else:
            lhs+=k*(corr[N+1]-corr[M+1])/16
            X+=(anchors[N+1]-cr.force(N+1))/16
            Y+=(anchors[M+1]-cr.force(M+1))/16
        center-=k*(X-Y)
        err+=abs(k)*(e+f)
    assert abs(lhs-center)<=err
    return lhs,center,err


def distance_centers(x,Q):
    return min(mg.dist(q*x)/q for q in range(1,Q+1))


def envelope(x,K):
    return min(F(1),F(1,4*K*K)/x**2) if x else F(1)


def pair_screen(phases,Q,K,rho):
    hits=0; total=F()
    for a in phases:
        for b in phases:
            d=distance_centers(a-b,Q)
            hits+=d<=rho
            total+=envelope(d,K)
    return dict(entries=len(phases),Q=Q,K=K,rho=str(rho),
                contacts=hits,normalized_envelope_upper=str(F(-(-(total*10**8/len(phases)**2)//1),10**8)))


def theta(hist,phases):
    return sum((charge*phases[n] for n,charge in hist.items()),F())%1


def twist(hist,q,phases,inverse=False):
    return (q+(-1 if inverse else 1)*theta(hist,phases))%1


def fold_probability(phases,signs):
    bins=Counter()
    for x,s in zip(phases,signs):bins[x%1]+=s
    return F(sum(c*c for c in bins.values()),len(phases)**2)


def tagged_polynomial(phases,signs,v,K):
    """Group-algebra coefficients for the bright path port (no trig floats)."""
    # Marginalize the two charge registers separately.
    out=defaultdict(int)
    for a in range(K):
        for b in range(K):
            h=v+a-b
            for x,s in zip(phases,signs):
                for y,t in zip(phases,signs):
                    out[(h*(x-y))%1]+=s*t
    den=K*K*len(phases)**2
    return {p:F(c,den) for p,c in out.items() if c}


def gate_polynomial(phases,signs,v,K):
    out=defaultdict(int)
    for x,s in zip(phases,signs):
        for y,t in zip(phases,signs):
            for h in range(1-K,K):
                out[((v+h)*(x-y))%1]+=(K-abs(h))*s*t
    den=K*K*len(phases)**2
    return {p:F(c,den) for p,c in out.items() if c}


def alien_edit(rows,raw,edit_at=10,bits=5,margin=6):
    """One alien force; all later recurrence and local binary/ternary labels kept."""
    N=[r[0] for r in rows];M=[r[1] for r in rows]
    assert edit_at<=min(M) and max(M)+margin<min(N)
    J=max(N)+1
    alpha=sum((F(1,16**i) for i in range(min(M),max(M)+margin+1)),F())
    target=(16**(J-1)*alpha-raw[J])/16**(J-edit_at)
    L=6*16**(J-edit_at+margin+3)+1
    m=(target*L/2**bits+F(1,2))//1
    edit=F(2**bits*m,L)
    def at(n):return raw[n]+16**(n-edit_at)*edit if n>=edit_at else raw[n]
    for n in N+M:
        assert inc.mark(at(n))==inc.mark(raw[n])
        assert rw.vc.residue(at(n),bits)==rw.vc.residue(raw[n],bits)
    assert at(edit_at)-16*at(edit_at-1)==cr.force(edit_at)+edit
    for n in range(edit_at+1,J+1):
        assert at(n)-16*at(n-1)==cr.force(n)
    selected=sum((w*(rw.p(at(M))-rw.p(at(N))) for N,M,_,w in rows),F())/len(rows)
    return at,selected,edit


def receipt():
    raw,corr,anchors=rw.sew(1100)
    results=[]
    for a,b,word in ((11,41,(1,1)),(61,92,(1,2)),(92,365,(3,2)),(547,821,(3,2))):
        rows=rw.cohort(a,b,word)
        if not rows:continue
        N=[x[0] for x in rows];M=[x[1] for x in rows];B=len(rows)
        phases=[raw[n]%1 for n in N+M]
        Q=max(1,isqrt(B));K=16**(max(2,B.bit_length()//2+2))
        rho=F(1,100*a*a)
        results.append(dict(lo=a,hi=b,word=word,B=B,screen=pair_screen(phases,Q,K,rho),
             exact_infinite_bright=str(fold_probability(phases,[-1]*B+[1]*B))))
    rows=rw.cohort(547,821,(3,2));N0,M0=rows[0][:2]
    cert=[]
    for A,C,n,m in ((32,12,N0,M0),(32,32,N0,N0+32),(12,32,M0,N0)):
        for folded in (False,True):
            lhs,mid,err=curvature(n,m,A,C,1,2,raw,corr if folded else None,anchors if folded else None)
            cert.append(dict(A=A,C=C,n=n,m=m,folded=folded,
                sign=(lhs>0)-(lhs<0),interval_excludes_zero=abs(mid)>err,
                exact_nonzero=bool(lhs)))
    fn,W,edit=alien_edit(rows,raw)
    mutated=[fn(n)%1 for row in rows for n in row[:2]]
    signs=[-1,1]*len(rows)
    return dict(parent="c0c758cc69678ea65804b1e5fcfa48bb95843beb",
        screens=results,curvature=cert,higher_order=[dict(steps=steps,degree=len(annihilator(steps))-1) for steps in ((1,2,3),(2,4,6,8),(1,1,2,3))],alien=dict(B=len(rows),edit_nonzero=bool(edit),
        edit_at=10,normalized_work_upper=str(F(-9)),
        normalized_work_below_bound=W<F(-9),exact_equality_port=str(fold_probability(mutated,signs))))


if __name__=="__main__":
    print(json.dumps(receipt(),indent=2))
