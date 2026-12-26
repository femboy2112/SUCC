"""Exact arithmetic checks; analytical infinite statements proved in accompanying notes."""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
from itertools import product
from math import comb
from random import Random
import json, sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'principia_convolutionis_causalis'))
import convolution as cc

q=F(3,4)

def direct(x):
    n=3*x+1; a=0
    while n%2==0:n//=2;a+=1
    return n,a

def energy_bound(seed,steps=150):
    x=seed; P=1; A=0; X=F(x); Q=F(1); dissip=0; seen=set(); total=cert=0
    for n in range(1,steps+1):
        if x==1 or x in seen:break
        seen.add(x)
        y,a=direct(x);A+=a;P*=2**a
        newQ=Q*F(2)**(a-2); newX=newQ*y
        assert newX==q*X+Q/4
        dissip+=Q*(x-1)/4
        assert newX+dissip==seed
        assert newX<X
        if x>=5:assert newX<=F(4,5)*X
        # Exact distinct-prefix rational bound (all previous states above 1).
        assert (newX/(q**n*(seed+F(1,3))))**9<=3*n-2
        if F(P,3**n)**9>(3*n-2)*(1+F(1,3*seed))**9:
            assert y<seed;cert+=1
        X,Q,x=newX,newQ,y
        total+=1
    return total,cert

def sheet_checks():
    count=0
    for n in range(7):
        for word in product(range(1,5),repeat=n):
            l,A,C,_,_=cc.mark(word);P=2**A
            # Complex rational coordinates; reference affine composition and
            # independent normalized Gamma recurrence.
            z=F(7,3);im=F(5,7);X=z;Q=F(1);Im=im
            for a in word:
                z=(3*z+1)/2**a;im=3*im/2**a
                X=q*X+Q/4;Q*=F(2)**(a-2);Im*=q
            assert z==F(3**n,P)*F(7,3)+F(C,P)
            assert Q*z==X and Q*im==Im==q**n*F(5,7)
            count+=1
    # Explicit rational period, exact local valuation closure.
    w=(2,3); x=F(7,23)
    def v2(z):return cc.valuation(z.numerator)-cc.valuation(z.denominator)
    for _ in range(30):
        for a in w:
            assert v2(3*x+1)==a
            x=(3*x+1)/2**a
        assert x==F(7,23)
    # Unmarked affine mutation must not select a different branch.
    wrong=0
    for x in range(1,512,2):
        y,a=direct(x)
        w=a+1
        assert (3*x+1)%2**w!=0
        wrong+=1
    return count,wrong

def poly_transfer(coeff):
    out=[F(0)]*len(coeff)
    for k,c in enumerate(coeff):
        for j in range(k+1):
            out[j]+=c*F(comb(k,j)*3**j,2**(k+1)-1)
    return out

def poly_checks():
    cases=0
    for k in range(11):
        for x in [F(-3,5),F(0),F(1),F(7,3),F(10)]:
            # evaluate finite a=1..B exactly plus fitted geometric tail,
            # compared to the triangular operator formula.
            B=12
            partial=sum((F(1,2**a)*((3*x+1)/2**a)**k for a in range(1,B+1)),F())
            tail=(3*x+1)**k*F(1,2**((k+1)*B)*(2**(k+1)-1))
            coeff=poly_transfer([F(0)]*k+[F(1)])
            assert sum((c*x**j for j,c in enumerate(coeff)),F())==partial+tail
            cases+=1
    # Construct exact monic eigenpolynomials via triangular back substitution.
    modes={}
    for k in range(2,13):
        rho=F(3**k,2**(k+1)-1);p=[F(0)]*k+[F(1)]
        for j in range(k-1,-1,-1):
            p[j]=poly_transfer(p)[j]/(rho-F(3**j,2**(j+1)-1))
        assert poly_transfer(p)==[rho*c for c in p]
        modes[k]=[str(c) for c in p]
    assert modes[2]==['4','3','1'] and modes[3]==['31/12','9/2','7/2','1']
    return cases,modes

def shell(m):
    n=m//4;N=2**(m-2);count=Counter();desc=0;certified=0
    for x in range(2**(m-1)+1,2**m,2):
        y=x;word=[]
        for _ in range(n):y,a=direct(y);word.append(a)
        A=sum(word)
        if A<=m-2:
            count[tuple(word)]+=1;certified+=1
        desc+=(y<x)
    for w,num in count.items():
        assert num==N//2**sum(w)
    expected=N*sum((F(comb(A-1,n-1),2**A) for A in range(n,m-1)),F())
    assert certified==expected
    # Rational loose upper bound on the proven failure probability.
    # sqrt(2)<3/2, sqrt(3)<1733/1000, sqrt(2)>1414/1000 ⇒ rho_(1/2)<19/20.
    assert F(1733,1000)**2>3 and F(1414,1000)**2<2
    assert F(1733,1000)<F(19,20)*(2*F(1414,1000)-1)
    bound=F(3,4)**(m-1)*2**n+F(3,2)*F(19,20)**n+F(n,3*N)
    assert F(N-desc,N)<=bound
    # Exact negative-binomial tails avoid vacuous small-shell Chernoff constants.
    tail=1-sum((F(comb(A-1,n-1),2**A) for A in range(n,m-1)),F())
    Amax=(2*3**n).bit_length()-1
    slope=sum((F(comb(A-1,n-1),2**A) for A in range(n,Amax+1)),F())
    exact_bound=tail+slope+F(n,3*N)
    assert F(N-desc,N)<=exact_bound
    return dict(m=m,n=n,N=N,certified=certified,certified_words=len(count),descended=desc,
                bound=str(bound),exact_finite_bound=str(exact_bound))

def run():
    total=cert=0
    for x in range(3,10000,2):
        t,c=energy_bound(x);total+=t;cert+=c
    runway=0
    for m in range(1,129):
        x=2**(m+1)-1;Q=F(1);X=F(x)
        for _ in range(m):
            y,a=direct(x);assert a==1 and y>x
            Q/=2;newX=Q*y
            assert newX<X
            X,x=newX,y;runway+=1
    # Repeated word rational function numerator/denominator checked by direct
    # coefficient recurrence; analytic theorem itself is proved in ANALYTIC.md.
    count,mut=sheet_checks()
    pc,modes=poly_checks()
    shells=[shell(m) for m in [8,12,16,18]]
    # Verify every small cylinder count by brute force independent of model.
    cylinder_count=0
    for L in range(1,11):
        for k in range(1,min(L,5)+1):
            counts=Counter()
            for x in range(1,2**(L+1),2):
                y=x;w=[]
                for _ in range(k): y,a=direct(y);w.append(a)
                if sum(w)<=L:counts[tuple(w)]+=1
            for w,v in counts.items():assert v==2**(L-sum(w))
            assert len(counts)==sum(comb(A-1,k-1) for A in range(k,L+1))
            cylinder_count+=len(counts)
    return dict(distinct_steps=total,descent_certificates=cert,ascending_negative_control_steps=runway,
                complex_patch_words=count,mutated_branches_rejected=mut,polynomial_values=pc,eigenmodes=modes,
                finite_cylinder_counts=cylinder_count,shells=shells)

if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
