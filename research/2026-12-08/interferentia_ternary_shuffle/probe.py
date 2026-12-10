from fractions import Fraction as F
from collections import Counter
from math import gcd, lcm
import json

def frac(x): return x % 1
def dist(x):
    x = frac(x)
    return min(x,1-x)
def v2(x):
    assert x
    n,d=abs(x.numerator),x.denominator
    return (n&-n).bit_length()-(d&-d).bit_length()

def grid_test():
    identities=marginals=controls=0
    for q in (17,19,31):
        for kind in ('product','lock','resonant'):
            rows=[]
            for i in range(q):
                for y in range(q):
                    w=1 if kind=='product' else (q if (15*y+i)%q==0 else 0) if kind=='lock' else (q if y==0 else 0) if i==0 else 1
                    if w: rows.append((y,i,w))
            def h(fn):
                z=Counter()
                for y,i,w in rows:
                    a,b=fn(y,i);z[a%q,b%q]+=w
                return z
            I=h(lambda y,i:(y,i));S=h(lambda y,i:(16*y+i,i));A=h(lambda y,i:(3*y,i))
            SA=h(lambda y,i:(48*y+i,i));AS=h(lambda y,i:(48*y+3*i,i));T=h(lambda y,i:(y+2*i,i))
            assert I==S and AS==h(lambda y,i:(48*y+i+2*i,i));identities+=2
            if kind=='lock':
                assert I!=A and SA!=AS and T!=I;identities+=3
            else:
                assert I==A and SA==AS and T==I;identities+=3
                if kind=='resonant': assert len(I)<q*q;controls+=1
            for i in range(q):
                assert sum(I.get((y,i),0) for y in range(q))==q;marginals+=1
    return dict(grid_identities=identities,uniform_marginals=marginals,finite_resonant_controls=controls)

def b2(x):
    x=frac(x);return x*x-x+F(1,6)
def bern_test():
    count=0
    for m in (2,3,6,16):
        for j in range(97):
            x=F(j,97);K=m*max(1-m*dist(x),0)-1
            assert m*m*(b2(x)-(b2(x+F(1,m))+b2(x-F(1,m)))/2)==K
            assert sum(b2(x+F(a,m)) for a in range(m))==b2(m*x)/m
            count+=2
    return count

# Independent reduced-fraction recurrence from #758 diagonal_drift.py.
def source_test():
    lanes=((1,4),(4,-2),(5,-1),(6,-1));N=66
    paths=[(F(1),1+F(15*j,8),F(0),F(15)) for j,w in lanes];P=[F(0)]
    for k in range(1,N+1):
        P.append(sum(w*h/d for (_,w),(_,d,_,h) in zip(lanes,paths))/120)
        paths=[(d,((17*k+1+F(15*j,8))*d-16*k*dp)/(k+1),h,((17*k+1+F(15*j,8))*h-16*k*hp)/(k+1)) for (j,w),(dp,d,hp,h) in zip(lanes,paths)]
    Y=[16**k*p for k,p in enumerate(P)];I=[Y[k+1]-16*Y[k] for k in range(N)]
    for k in range(1,N): assert v2(I[k])==12*k-2*k.bit_count()+3
    algebra=carry=0;rows=[]
    for B in (7,17,31):
        for k in range(B,2*B):
            assert frac(16*Y[k]+I[k])==frac(Y[k+1]);carry+=1
        # Fourier sums as formal exact phase histograms; no numeric exp.
        def c(h,l):return Counter(frac(h*Y[k]+l*I[k]) for k in range(B,2*B))
        def lin(*terms):
            z=Counter()
            for h,l,w in terms:
                for x,v in c(h,l).items():z[x]+=w*v
            return {x:v for x,v in z.items() if v}
        for h in (1,2,5,-1):
            for j in range(4):
                l=(11+10*j)*h
                assert lin((240*h,(16+10*j)*h,1),(240*h,(26+10*j)*h,-1))==lin((48*5*h,l+5*h,1),(48*5*h,l+15*h,-1));algebra+=1
                # Exact projected coordinate X=15Y+I; transport through S before changing I.
                for k in range(B,2*B):
                    assert frac(240*h*Y[k]+(16+10*j)*h*I[k])==frac(15*h*Y[k+1]+(1+10*j)*h*I[k]);algebra+=1
        # signed chronological defect identity, including variable innovation shift
        for h in (1,-2,15):
            for l in (-2,0,7):
                a=(h,l,1);aa=(16*h,l+h,-1)
                # b(h,l)+a(3h,l)-a(h,l+2h)-b(16h,l+3h)
                assert lin(a,(h,l+2*h,-1))==lin(a,(3*h,l,-1),(3*h,l,1),(48*h,l+3*h,-1),(h,l+2*h,-1),(16*h,l+3*h,1),(16*h,l+3*h,-1),(48*h,l+3*h,1));algebra+=1
        rows.append({'B':B,'mean_innovation_circular_variation_rounded':float(sum(dist(I[k+1]-I[k]) for k in range(B,2*B))/B)})
    return dict(innovation_valuations=N-1,successor=carry,formal_identities=algebra,rows=rows)

def pgcd(a,b,p):
    def trim(v):
        v=[x%p for x in v]
        while v and v[-1]==0:v.pop()
        return v
    a,b=trim(a),trim(b)
    while b:
        c=a[:]
        while len(c)>=len(b):
            k=len(c)-len(b);f=c[-1]*pow(b[-1],-1,p)%p
            for j in range(len(b)):c[j+k]=(c[j+k]-f*b[j])%p
            c=trim(c)
        a,b=b,c
    return len(a)-1

def onset_test():
    checks=0;rows=[]
    for p in (2,3,5,7,11,13,17,19):
        first=None
        for L in range(1,33):
            d=16**L-1;a=[0]*L
            for t in range(1,L+1):
                for w,c in zip((4,-2,-1,-1),(7,4,3,2)):a[(8*t-c)%L]+=w*16**(L-t)
            f=[-1]+[0]*(L-1)+[1]
            integral=all(F(v,d).denominator%p for v in a)
            good=pgcd([4,-4,0,2,-1],f,p)==0
            assert good==integral;checks+=1
            if not good and first is None:first=L
        rows.append({'p':p,'first_through_32':first})
    return dict(checks=checks,rows=rows)

if __name__=='__main__':
    print(json.dumps(dict(grid=grid_test(),bernoulli=bern_test(),source=source_test(),onset=onset_test()),indent=2))
