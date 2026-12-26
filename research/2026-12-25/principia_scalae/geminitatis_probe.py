"""Native twin candidate lane, signed Green energy, and exact sieve checks.

Primality here is a finite deterministic control, not a conjecture proof.
The selected phase probe uses the inherited literal BBP primary history.
"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd,isqrt,lcm
from collections import Counter
import cmath
import importlib.util
import json

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("aphexi_probe",HERE/"aphexi_probe.py")
AP=importlib.util.module_from_spec(spec);spec.loader.exec_module(AP)
AU,DC,RP=AP.AU,AP.AU.DC,AP.AU.RP

def factor(n):
    out={}
    d=2
    while d*d<=n:
        while n%d==0:out[d]=out.get(d,0)+1;n//=d
        d+=1
    if n>1:out[n]=out.get(n,0)+1
    return out

def primes(z):
    return [n for n in range(2,z+1) if factor(n)=={n:1}]

def crt(rs,ms):
    return AP.crt(rs,ms)

def literal_pair(k):
    n=3*k
    i,w=next((i,w) for i,w in DC.POLES if i==4)
    den=(8*n-i,8*(n+1)-i)
    m=(6*k-1,6*k+1)
    assert den==tuple(4*x for x in m)
    values=tuple(F(w,d) for d in den)
    assert values==tuple(-F(1,2*x) for x in m)
    assert values[1]-values[0]==F(1,m[0]*m[1])
    assert (m[0]*m[1])%12==11
    sign=1 if k%2==0 else -1
    odd=6*k+sign;other=6*k-sign
    off=7 if odd%8==1 else 3
    assert 8*((odd+off)//8)-off==odd
    assert 8*((other+1)//4)-2==2*other
    return n,m,den,values

def first_prime_birth(p):
    if p%4==1:
        off=7 if p%8==1 else 3
        return ((p+off)//8,off)
    return ((p+1)//4,2)

def native_checks(N):
    counts=Counter()
    first={}
    for n in range(1,3*N+2):
        for i,w in DC.POLES:
            for p in factor(8*n-i):
                if p>=5:first.setdefault(p,(n,i))
    for p,mark in first.items():
        assert first_prime_birth(p)==mark
        counts["first_birth_checks"]+=1
    for k in range(1,N+1):
        n,m,den,values=literal_pair(k)
        fs=list(map(factor,m))
        for j in range(2):
            assert gcd(m[j],6)==1
            assert factor(den[j])=={2:2,**fs[j]}
            # p>=5 divisors of lane (4,-2) cannot coincide with another lane.
            raw=DC.r(n+j)
            for p,v in fs[j].items():
                assert AU.vp(raw.denominator,p)==v
                assert sum((8*(n+j)-i)%p==0 for i,w in DC.POLES)==1
                counts["isolated_primary_valuations"]+=1
            counts["lane_rows"]+=1
        assert len(set(fs[0])&set(fs[1]))==0
        twin=all(len(f)==1 and next(iter(f.values()))==1 for f in fs)
        z=isqrt(m[1])
        assert twin==all((m[0]*m[1])%p for p in primes(z) if p>=5)
        counts["twin"]+=twin
        counts[f"class_{k%4}_twin"]+=twin
    return {**dict(counts),"first_13":first[13],"first_11":first[11]}

def B(x):
    x%=1
    return x*x-x+F(1,6)

def K(x):
    return B(x)-B(2*x)/4-B(3*x)/9+B(6*x)/36

def energy():
    poles=[(F(i,8),w) for i,w in DC.POLES]
    parts=Counter()
    for a,w in poles:
        for b,v in poles:
            parts["odd_eighth" if int(8*(a-b))%2 else "even_eighth"]+=w*v*K(a-b)
    assert parts["even_eighth"]==F(40,12) and parts["odd_eighth"]==F(25,12)
    # Global finite Green operators on the common 24-grid, no forced phase.
    G=[B(F(x,24))-F(1,6*24**2) for x in range(24)]
    def proj(g,j):return g[j%24]-(g[j%24]+g[(j+12)%24])/2-(g[j%24]+g[(j+8)%24]+g[(j+16)%24])/3+sum(g[(j+4*t)%24] for t in range(6))/6
    projected=sum(w*v*proj(G,int(24*(a-b))) for a,w in poles for b,v in poles)
    assert projected==sum(parts.values())==F(65,12)
    return {**{k:str(v) for k,v in parts.items()},"primitive_total":str(projected),"coefficient":65}

def admissible(k,ps):
    return all((6*k-1)%p and (6*k+1)%p for p in ps)

def sieve_checks(ps):
    Q=1
    for p in ps:Q*=p
    hist=Counter(k%4 for k in range(4*Q) if admissible(k,ps))
    expect=1
    for p in ps:expect*=p-2
    assert all(hist[r]==expect for r in range(4))
    return {"primes":ps,"Q":Q,"survivors_per_clock_class":dict(hist),"density":str(F(expect,Q))}

def reference_green(ps,clock_class=None):
    Q=1
    for p in ps:Q*=p
    N=Q if clock_class is None else 4*Q
    pts=[k for k in range(N) if admissible(k,ps) and (clock_class is None or k%4==clock_class)]
    diffs=Counter((k-j)%N for k in pts for j in pts)
    E=sum(c*B(F(d,N)) for d,c in diffs.items())/len(pts)**2
    p=max(ps);bound=F(1,6)*(F(4,(p-2)**2)+F(1,p*p))
    assert 0<=E<=bound
    return {"ps":ps,"clock_class":clock_class,"N":N,"survivors":len(pts),"green":str(E),"bound":str(bound)}

def hostile(ps,period=12,r=2):
    a,b=next_two_primes(max(ps+[period]))
    ms=[period,*ps,a,b]
    rs=[r,*[0]*len(ps),pow(6,-1,a),-pow(6,-1,b)%b]
    # ps coincide with period only for 2,3 which never occur here.
    k=crt(rs,ms)+lcm(*ms)
    assert k%period==r%period and admissible(k,ps)
    assert (6*k-1)%a==0 and (6*k+1)%b==0
    assert 6*k-1>a and 6*k+1>b
    return {"ps":ps,"period":period,"clock_class":r,"center_k":k,"endpoints":[6*k-1,6*k+1],"hidden_divisors":[a,b]}

def next_two_primes(n):
    out=[]
    while len(out)<2:
        n+=1
        if factor(n)=={n:1}:out.append(n)
    return out

def selberg(R,X):
    # Exact finite quadratic form certificate of the optimizing weights.
    ds=[d for d in range(1,R+1) if gcd(d,6)==1 and all(v==1 for v in factor(d).values())]
    def mu(d):return (-1)**len(factor(d))
    def rho(d):return 2**len(factor(d))
    def g(d):return F(rho(d),d)
    def h(d):
        t=F(1)
        for p in factor(d):t*=F(p-2,2)
        return t
    G=sum(1/h(d) for d in ds)
    y={d:F(mu(d),1)/h(d)/G for d in ds}
    L={d:sum(mu(m//d)*y[m] for m in ds if m%d==0)/g(d) for d in ds}
    assert L[1]==1
    assert all(abs(L[d])<=d for d in ds)
    assert all(sum(L[d]*g(d) for d in ds if d%r==0)==y[r] for r in ds)
    assert sum(L[d]*L[e]*g(lcm(d,e)) for d in ds for e in ds)==1/G
    actual=F(0);survivors=0
    for k in range(1,X+1):
        P=36*k*k-1
        actual+=sum(L[d] for d in ds if P%d==0)**2
        survivors+=admissible(k,[p for p in primes(R) if p>=5])
    error=sum(abs(L[d]*L[e])*rho(lcm(d,e)) for d in ds for e in ds)
    assert survivors<=actual and abs(actual-F(X)/G)<=error
    return {"R":R,"X":X,"weights":len(ds),"G":str(G),"main":float(F(X)/G),"actual_majorant":float(actual),"survivors":survivors,"error_bound":float(error)}

def numerical_selected(B,ps):
    rec,qs=AU.modular_born(B)
    # Identical inherited primary phases, no altered or sampled history.
    d,q=AU.A.RN.full_lift(B,1);start=B-1-d-1
    mods=rec["moduli"];sums=Counter();counts=Counter()
    for j,(a,b) in enumerate(qs):
        n=start+j
        if n%3:continue
        k=n//3
        if not admissible(k,ps):continue
        phase=cmath.exp(2j*cmath.pi*(a/mods[5]+b/mods[11]))
        counts[k%4]+=1;sums[k%4]+=phase
    return {"B":B,"sieve":ps,"cell_counts":dict(counts),"conditional_mean_abs":{str(r):abs(sums[r]/c) for r,c in counts.items()},"calibration_only":True}

def main():
    print(json.dumps({"status":"native twin admissibility, exact carried sieve and upper bound; infinitude and full cofactor OPEN",
        "native":native_checks(1024),"green":energy(),"sieves":[sieve_checks([5,7]),sieve_checks([5,7,11,13])],
        "reference_green":[reference_green(ps,c) for ps in ([5],[5,7],[5,7,11],[5,7,11,13]) for c in (None,2)],
        "mutations":[hostile([5,7,11,13],12,r) for r in range(4)],
        "selberg":[selberg(R,2048) for R in (7,17,31)],
        "selected":[numerical_selected(B,[5,7,11]) for B in (65536,262144)]},indent=2,sort_keys=True))
if __name__=="__main__":main()
