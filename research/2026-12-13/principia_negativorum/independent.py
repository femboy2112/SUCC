"""Independent Fraction audit: Abel coefficients, Green inversion, signed shadows."""
from fractions import Fraction as F
from math import factorial, comb
import json
import itertools


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def orbit(c):
    out=[c]; t=step(c)
    while t!=c:
        assert len(out)<100
        out.append(t); t=step(t)
    return out


def journal(n,L):
    bits=[]
    for _ in range(L):
        bits.append(n%2); n=step(n)
    return tuple(bits),n


def bernoulli(N):
    b=[F(1)]
    for n in range(1,N+1):
        b.append(-sum((comb(n+1,j)*b[j] for j in range(n)),F(0))/(n+1))
    return b


def polynomial(b,n,x):
    return sum((comb(n,j)*b[j]*x**(n-j) for j in range(n+1)),F(0))


def abel_column(L,r):
    # Divide exp(-r*t) by (1-exp(-L*t))/t in Q[[t]].
    # Output residue and the strictly negative Dirichlet values, k=1..L-1.
    a=[F((-r)**i,factorial(i)) for i in range(L+1)]
    d=[F((-1)**i*L**(i+1),factorial(i+1)) for i in range(L+1)]
    h=[]
    for i in range(L+1):
        h.append((a[i]-sum((d[j]*h[i-j] for j in range(1,i+1)),F(0)))/d[0])
    return [F(1)]+[(-1)**k*factorial(k)*h[k+1] for k in range(1,L)]


def inv(A):
    n=len(A); R=[list(map(F,row))+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for k in range(n):
        p=next(i for i in range(k,n) if R[i][k])
        R[k],R[p]=R[p],R[k]
        x=R[k][k]; R[k]=[v/x for v in R[k]]
        for i in range(n):
            if i==k: continue
            x=R[i][k]
            R[i]=[u-x*v for u,v in zip(R[i],R[k])]
    return [r[n:] for r in R]


def mv(A,w):
    return tuple(sum((a*b for a,b in zip(row,w)),F(0)) for row in A)


def spectral():
    B=bernoulli(25); entries=words=green_sites=reflections=0
    cycle_rows=[]
    for L in range(1,21):
        cols=[abel_column(L,r) for r in range(1,L+1)]
        A=list(map(list,zip(*cols)))
        for r in range(1,L+1):
            for k in range(1,L):
                assert A[k][r-1]==-F(L**k,k+1)*polynomial(B,k+1,F(r,L)); entries+=1
        Ai=inv(A)
        # Entire inverse matrix checked on basis vectors; exhaustive binary
        # decoding at small periods and deterministic held-out words at larger periods.
        for r in range(L):
            e=tuple(int(i==r) for i in range(L)); assert mv(Ai,mv(A,e))==e
        samples=itertools.product((0,1),repeat=L) if L<=9 else (tuple(int(((i+1)**2+7*j*i+3*j)%17<8) for i in range(L)) for j in range(31))
        for w in samples:
            v=mv(A,w); assert mv(Ai,v)==w; words+=1
            # Slot r=L is the marked seam, fixed by reversal.
            wr=tuple(reversed(w[:-1]))+w[-1:]
            vr=mv(A,wr)
            assert vr[0]==v[0]
            for k in range(1,L):
                assert vr[k]==(-1)**(k+1)*v[k]; reflections+=1
        C=[[F(2*(i==j)-(j==(i+1)%L)-(j==(i-1)%L))+F(1,L) for j in range(L)] for i in range(L)]
        K=[[v-F(1,L) for v in row] for row in inv(C)]
        for i in range(L):
            for j in range(L):
                expect=F(L,2)*polynomial(B,2,F((i-j)%L,L))-F(1,12*L)
                assert K[i][j]==expect; green_sites+=1
        assert sum(K[i][i] for i in range(L))==F(L*L-1,12)
    for seed in (0,1,-1,-5,-17):
        c=orbit(seed); L=len(c); w=[x%2 for x in c]
        A=[abel_column(L,r) for r in range(1,L+1)] if L>1 else None
        pot=[-F(L,2)*sum((w[(j+r)%L]*polynomial(B,2,F(r,L)) for r in range(1,L+1)),F(0)) for j in range(L)]
        mean=sum(pot,F(0))/L
        assert mean==-F(sum(w),12*L)
        for j in range(L):
            assert 2*pot[j]-pot[(j-1)%L]-pot[(j+1)%L]==-F(w[j])+F(sum(w),L)
        energy=-sum(((F(w[j])-F(sum(w),L))*pot[j] for j in range(L)),F(0))/L
        cycle_rows.append(dict(seed=seed,cycle=c,word=''.join(map(str,w)),period=L,odd=sum(w),determinant=2**L-3**sum(w),zeta_values=[str(x) for x in pot],green_action=str(energy)))
    return dict(abel_bernoulli_entries=entries,decoded_words=words,reflected_value_checks=reflections,green_inverse_entries=green_sites,cycles=cycle_rows)


def arithmetic():
    bins=[]; residues=0; rotations=0
    for L in range(1,11):
        seen=set(); count=[0,0,0]
        for n in range(2**L):
            w,y=journal(n,L); assert w not in seen; seen.add(w); residues+=1
            s=sum(w); D=2**L-3**s
            B=2**L*y-3**s*n
            c=F(B,D)
            assert (c-n).numerator%(2**L)==0
            # Independently replay the rational cycle via numerator and odd denominator.
            for b in w:
                assert c.numerator%2==b
                c=(3*c+1)/2 if b else c/2; rotations+=1
            assert c==F(B,D)
            count[1 if B==0 else 0 if D<0 else 2]+=1
        bins.append(dict(L=L,negative=count[0],zero=count[1],positive=count[2]))
    exits=steps=0; max_exit_exponent=0
    for seed in (-1,-5,-17):
        for c in orbit(seed):
            for K in range(1,18):
                w,y0=journal(c,K); s=sum(w); scale=2**K; modulus=3**s
                if s==0 or s>8 or scale<=abs(c): continue
                # Independent brute force of the small ternary exponent class.
                if y0%2:
                    e=1
                    while pow(2,e,modulus)!=y0%modulus: e+=1
                    y=2**e
                    tail=e
                else:
                    e=1
                    while pow(4,e,3*modulus)!=(3*y0+1)%(3*modulus): e+=1
                    y=(4**e-1)//3
                    tail=2*e
                h=(y-y0)//modulus
                assert h*modulus==y-y0 and h%2
                n=c+scale*h; assert n>0
                ww,end=journal(n,K); assert ww==w and end==y and y%2!=y0%2
                if tail<=200:
                    for _ in range(tail): y=step(y)
                    assert y==1
                else:
                    assert (end&(end-1)==0) if y0%2 else (3*end+1==4**e)
                exits+=1;steps+=K;max_exit_exponent=max(max_exit_exponent,e)
    return dict(residue_cylinders=residues,rational_rotation_steps=rotations,counts=bins,explicit_terminating_exits=exits,exit_prefix_steps=steps,max_exit_exponent=max_exit_exponent)


if __name__=='__main__':
    print(json.dumps(dict(**spectral(),**arithmetic()),indent=2))
