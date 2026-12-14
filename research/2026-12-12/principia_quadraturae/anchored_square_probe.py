"""Exact discriminant gluing, weighted block variance, golden clock and finite palette closure."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
import json


def T(x):
    e=x.numerator%2
    return (3**e*x+e)/2


def B(w):
    return sum(e*2**j*3**sum(w[j+1:]) for j,e in enumerate(w))


def cycle(w):
    x=F(B(w),2**len(w)-3**sum(w));out=[]
    for e in w:
        assert x.numerator%2==e
        out.append(x);x=T(x)
    assert x==out[0]
    return out


def cmat(w):
    p=len(w);C=[]
    for i in range(p):
        v=w[i:]+w[:i];row=[0]*p
        for j in range(p):row[(i+j)%p]=2**j*3**sum(v[j+1:])
        C.append(row)
    return C


def dot(x,y):return sum(a*b for a,b in zip(x,y))


counts=dict(gluing=0,anchored_coordinates=0,isotropic_pairs=0,weighted_partitions=0,greedy_partitions=0,golden=0,palettes=0,palette_seeds=0,palette_edges=0,palette_cycles=0)
examples={}
for p in range(1,11):
    for w in product((0,1),repeat=p):
        D=2**p-3**sum(w);d=abs(D);C=cmat(w)
        # C = D M^-1; independent check by actual equations.
        for i in range(p):
            assert [2*C[(i+1)%p][j]-3**w[i]*C[i][j] for j in range(p)]==[D*int(i==j) for j in range(p)]
        J=[[dot(u,v) for v in C] for u in C] # adj(M^T M)
        g=gcd(d,dot(C[0],C[0]))
        assert gcd(*(j for row in J for j in row))==g
        assert d%g==0 and (d*d//g)%g==0
        xs=cycle(w)
        # H^-1 M^T e = C e / D, with all self-pairings integral.
        f=[2*w[(i-1)%p]-3**w[i]*w[i] for i in range(p)]
        for i,x in enumerate(xs):
            assert F(dot(J[i],f),d*d)==x
            assert x.denominator==d//gcd(d,B(w))
            counts['anchored_coordinates']+=1
        assert dot(f,xs)==sum(w)
        # The embedded arithmetic forcing subgroup is isotropic.
        for i in range(p):
            for j in range(p):
                assert (2*2*J[(i+1)%p][(j+1)%p]-2*3**w[j]*J[(i+1)%p][j]-2*3**w[i]*J[i][(j+1)%p]+3**(w[i]+w[j])*J[i][j])==d*d*int(i==j)
                counts['isotropic_pairs']+=1
        counts['gluing']+=1
        word=''.join(map(str,w))
        if word in ('00011011','00101101','00110101','0000011','0000101'):
            examples[word]=dict(D=d,q=xs[0].denominator,gluing=g,invariants=[g,d*d//g])
        if D<=0:continue
        # Rotate to the largest prefix ratio, greedily close minimal contractive blocks.
        ratios=[F(2**j,3**sum(w[:j])) for j in range(p)]
        a=max(range(p),key=ratios.__getitem__);v=w[a:]+w[:a]
        assert all(2**(p-j)>3**sum(v[j:]) for j in range(p))
        cuts=[0];start=0
        for end in range(1,p+1):
            if 2**(end-start)>3**sum(v[start:end]):cuts.append(end);start=end
        assert cuts[-1]==p
        assert 2**len(cuts[1:])*3**sum(v)>=2**p
        counts['greedy_partitions']+=1
        ys=cycle(v)
        # Use greedy and all two-block partitions; exact weighted variance identity.
        for c in [cuts]+[[0,j,p] for j in range(1,p)]:
            r=len(c)-1
            if r<2:continue
            blocks=[v[i:j] for i,j in zip(c,c[1:])]
            XY=[(2**len(z),3**sum(z)) for z in blocks]
            if any(X<=Y for X,Y in XY):continue
            z=[ys[i] for i in c[:-1]]
            rho=[F(Y,X-Y) for X,Y in XY];eta=[1/u for u in rho]
            cs=[F(B(wi),X-Y) for wi,(X,Y) in zip(blocks,XY)]
            nxt=z[1:]+z[:1];ds=[a-b for a,b in zip(nxt,z)]
            W=sum(eta);mu=dot(eta,nxt)/W
            assert dot(eta,cs)/W==mu
            V=dot(eta,[(u-mu)**2 for u in cs])
            assert V==dot(eta,[(u-mu)**2 for u in nxt])+sum((1+t)*d*d for t,d in zip(rho,ds))
            Q=lcm(*((u-z[0]).denominator for u in z))
            if len(set(z))==r:
                lower=min(eta)*F(r*(r*r-1),12)+(1+min(rho))*(4*r-6)
                assert Q*Q*V>=lower
                assert Q*Q*W*(max(cs)-min(cs))**2>=4*lower
                assert Q*(max(cs)-min(cs))>=r-1+2*min(rho)
            counts['weighted_partitions']+=1

# Fibonacci point configurations and exact return-trace scale matching.
a,b=1,0;f0,f1=0,1
for m in range(1,101):
    a,b=a+b,a+2*b
    f0,f1=f1,f0+f1;f0,f1=f1,f0+f1
    assert (a,b)==(f1-f0,f0)
    assert a*a+a*b-b*b==1
    counts['golden']+=1

# Uniform palette closure for every number of equal-count blocks, ell <= 40.
# Positive integer boundaries must lie in the finite fixed-point interval.
# This is a test of this compiler, not an improvement on known seed bounds.
for ell in range(1,41):
    X=2**ell
    for k in range(1,ell):
        Y=3**k
        if X<=Y:continue
        bmin=Y-2**k;bmax=2**(ell-k)*bmin;D=X-Y
        lo=max(1,(bmin+D-1)//D);hi=bmax//D
        counts['palettes']+=1
        counts['palette_seeds']+=max(0,hi-lo+1)
        edges={}
        for n in range(lo,hi+1):
            x=n;s=0
            for j in range(ell):
                e=x&1;s+=e
                if s>k or s+ell-j-1<k:break
                x=(3*x+1)//2 if e else x//2
            else:
                if s==k and lo<=x<=hi:edges[n]=x
        counts['palette_edges']+=len(edges)
        done=set()
        for n in edges:
            path=set();x=n
            while x in edges and x not in path and x not in done:
                path.add(x);x=edges[x]
            if x in path:
                z=x;cc=[z];z=edges[z]
                while z!=x:cc.append(z);z=edges[z]
                assert set(cc)<={1,2}
                counts['palette_cycles']+=1
            done.update(path)

print(json.dumps(dict(counts=counts,examples=examples),indent=2))
