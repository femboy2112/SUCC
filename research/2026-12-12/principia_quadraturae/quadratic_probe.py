"""Exact quadratic decoder, Oily determinant, and distinct-boundary tests."""
from fractions import Fraction as F
from itertools import product, permutations
from math import gcd, lcm
import json


def tr(A):
    return list(map(list, zip(*A)))


def mm(A, B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]


def mv(A, v):
    return [sum(a*b for a,b in zip(row,v)) for row in A]


def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]


def inverse_det(A):
    n=len(A)
    W=[[F(x) for x in a+b] for a,b in zip(A,eye(n))]
    det=F(1)
    for i in range(n):
        k=next(k for k in range(i,n) if W[k][i])
        if k!=i:
            W[i],W[k]=W[k],W[i];det=-det
        z=W[i][i];det*=z
        W[i]=[v/z for v in W[i]]
        for j in range(n):
            if i!=j:
                z=W[j][i];W[j]=[a-z*b for a,b in zip(W[j],W[i])]
    return [row[n:] for row in W],det


def B(w):
    return sum(e*2**j*3**sum(w[j+1:]) for j,e in enumerate(w))


def cycle(w):
    x=F(B(w),2**len(w)-3**sum(w));xs=[x]
    for e in w:
        assert x.numerator%2==e
        x=(3**e*x+e)/2;xs.append(x)
    assert xs[-1]==xs[0]
    return xs[:-1]


def var(x):
    mu=sum(x,F(0))/len(x)
    return sum((v-mu)**2 for v in x)/len(x)


def bound(xs, X, Y, bs):
    r=len(xs);assert r>=2 and len(set(xs))==r and X>Y
    assert all(X*xs[(i+1)%r]-Y*xs[i]==bs[i] for i in range(r))
    Q=lcm(*((x-xs[0]).denominator for x in xs))
    R=max(bs)-min(bs)
    dx=[xs[(i+1)%r]-xs[i] for i in range(r)]
    assert var(bs)==(X-Y)**2*var(xs)+F(X*Y,r)*sum(d*d for d in dx)
    assert var(xs)==sum((a-b)**2 for a in xs for b in xs)/F(2*r*r)
    assert Q*Q*var(xs)>=F(r*r-1,12)
    assert Q*sum(abs(d) for d in dx)>=2*(r-1)
    assert Q*Q*sum(d*d for d in dx)>=4*r-6
    assert Q*Q*var(bs)>=F((X-Y)**2*(r*r-1),12)+F(X*Y*(4*r-6),r)
    assert Q*R>=(X-Y)*(r-1)+2*Y
    assert Q*Q*R*R>=F((X-Y)**2*(r*r-1),3)+F(4*X*Y*(4*r-6),r)
    return Q,R


counts=dict(matrix=0,pairings=0,determinants=0,periodic_words=0,block_bounds=0,new_exclusions=0,sharp_travel=0,variable_blocks=0)
for p in range(1,9):
    for w in product((0,1),repeat=p):
        M=[[0]*p for _ in w]
        for j,e in enumerate(w):
            M[j][j]-=3**e;M[j][(j+1)%p]+=2
        K=mm(tr(M),M)
        inv,det=inverse_det(K)
        D=2**p-3**sum(w)
        assert det==D*D
        assert mm(mm(M,inv),tr(M))==eye(p)
        f=mv(tr(M),w);x=mv(inv,f)
        assert x==cycle(w) and mv(M,x)==list(w)
        assert sum(a*b for a,b in zip(f,x))==sum(w)
        assert lcm(*(v.denominator for v in x))==abs(D)//gcd(D,B(w))
        # Check every anchored dual basis probe, and every pairing of forcing-lattice generators.
        for j in range(p):
            assert sum(f[i]*inv[i][j] for i in range(p))==x[j]
            g=M[j]
            assert sum(a*b for a,b in zip(f,mv(inv,g)))==w[j]
            counts['pairings']+=2
        counts['matrix']+=1

for h in range(1,41):
    A=eye(h)
    for j in range(h):A[j][(j+1)%h]-=1
    K=mm(tr(A),A)
    cofactor=1 if h==1 else inverse_det([row[:-1] for row in K[:-1]])[1]
    assert cofactor*h==h*h
    counts['determinants']+=1

fixtures=[]
for p in range(1,13):
    for w in product((0,1),repeat=p):
        xs=cycle(w);counts['periodic_words']+=1
        for ell in range(1,p):
            if p%ell:continue
            k=sum(w[:ell]);X,Y=2**ell,3**k
            if X<=Y:continue
            blocks=[w[i:i+ell] for i in range(0,p,ell)]
            if any(sum(z)!=k for z in blocks):continue
            ys=xs[::ell]
            if len(set(ys))!=len(ys):continue
            bs=[B(z) for z in blocks]
            Q,R=bound(ys,X,Y,bs);counts['block_bounds']+=1
            if R>=X+Y and R<(X-Y)*(len(ys)-1)+2*Y:
                assert Q>1;counts['new_exclusions']+=1
        # Test variable-width contractive partitions with two or three blocks.
        for cuts in [(0,j,p) for j in range(1,p)]+([(0,p//3,2*(p//3),p)] if p>=3 else []):
            ys=[xs[i] for i in cuts[:-1]]
            if len(set(ys))!=len(ys):continue
            params=[(2**(j-i),3**sum(w[i:j]),B(w[i:j])) for i,j in zip(cuts,cuts[1:])]
            if any(X<=Y for X,Y,b in params):continue
            Q=lcm(*((x-ys[0]).denominator for x in ys))
            c=[F(b,X-Y) for X,Y,b in params];rho=min(F(Y,X-Y) for X,Y,b in params)
            assert Q*(max(c)-min(c))>=len(ys)-1+2*rho
            counts['variable_blocks']+=1

# Sharp cyclic travel: enumerate all permutations of 0..r-1 with zero first.
for r in range(2,9):
    best=min(sum((v[(i+1)%r]-v[i])**2 for i in range(r)) for tail in permutations(range(1,r)) for v in [(0,)+tail])
    assert best==4*r-6;counts['sharp_travel']+=1

# Holdout where the old spread bound is inconclusive.
w=tuple(map(int,'110000110000000011'));xs=cycle(w);X,Y=64,9
bs=[B(w[i:i+6]) for i in range(0,18,6)]
Q,R=bound(xs[::6],X,Y,bs)
assert R==75 and R>=X+Y and R<128 and Q>1
fixtures.append(dict(word=''.join(map(str,w)),signals=bs,Q=Q,R=R,linear_threshold=128,states=[str(x) for x in xs[::6]]))
# Hostile source: constructed contracting block system with an integral long cycle, not a literal Collatz palette.
ys=list(map(F,[0,2,3,1]));X,Y=5,2
bs=[int(X*ys[(i+1)%4]-Y*ys[i]) for i in range(4)]
assert bound(ys,X,Y,bs)[0]==1
fixtures.append(dict(abstract_integer_cycle=[str(x) for x in ys],signals=bs))
print(json.dumps(dict(counts=counts,fixtures=fixtures),indent=2))
