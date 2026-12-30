"""TO: reverse Gamma branch selector and source-sensitive merger capital.

All exact native/hostile branches have their own unwrapped source marks.
Haar reverse transfer is not conditional randomness on an odd conductor.
"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from math import floor, ceil, prod, lcm

from observational_succ.duck_bbp import forcing, source_tail_budget, tail_interval
from observational_succ.talisman_overlap import signed_taps, prime
from observational_succ.talisman_origin_rigidity import Word, raw_word

def radix_depth(M):
    h=0
    while M>1 and M%16==0:
        M//=16;h+=1
    if M!=1 or h<1:raise ValueError("positive radix-16 depth")
    return h

def reverse_branches(y,force,M):
    """Complete marked inverse of x -> M*x+force mod 1."""
    radix_depth(M);y=F(y);force=F(force)
    if not 0<=y<1:raise ValueError("circle representative")
    out=[]
    for j in range(M):
        x=((y-force+j)/M)%1
        k=M*x+force-y
        assert k.denominator==1 and k%M==j
        out.append((j,x,int(k),floor(M*x)))
    assert {r[-1] for r in out}==set(range(M))
    return tuple(out)

def branch_scores(hist,M):
    """Future count polynomial and its EXACT conditional moments."""
    if any(not 0<=w<M or v<0 for w,v in hist.items()):raise ValueError("histogram")
    ell=sum(hist.values());mean=F(ell,M)
    var=F(sum(v*v for v in hist.values()),M)-mean*mean
    return mean,var

def coarse_branch_census(ylo,yhi,force,M,S,offset=F(0)):
    """Exact branch/word counts conditioned on future interval [ylo,yhi).
    S odd, with a declared shifted grid. Count on unwrapped inverse pieces.
    """
    radix_depth(M);ylo,yhi=F(ylo),F(yhi);force=F(force)
    if not 0<=ylo<yhi<=1 or S<1 or S%2==0:raise ValueError("odd grid and arc")
    offset=F(offset)%F(1,S)
    # Split at y-force integer boundaries so branch label is constant.
    cuts=[ylo]+[force+j for j in range(floor(ylo-force)+1,ceil(yhi-force))]+[yhi]
    hist=Counter();marks=[]
    for lo,hi in zip(cuts,cuts[1:]):
        for j in range(M):
            a,b=(lo-force+j)/M,(hi-force+j)/M
            word=floor(M*a)%M
            # Periodically extend the shifted S-grid; each interval is <1.
            n=ceil(S*(b-offset))-ceil(S*(a-offset))
            hist[word]+=n;marks.append((j,a,b,word,n))
    total=sum(hist.values())
    # Future map permutes the grid (up to new shift), exact aggregate check.
    shift=(M*offset+force)%F(1,S)
    assert total==ceil(S*(yhi-shift))-ceil(S*(ylo-shift))
    for w in range(M):
        assert abs(F(hist[w])-F(S,M)*(yhi-ylo))<=len(cuts)-1
    return dict(count=total,hist=tuple(hist[w] for w in range(M)),marks=tuple(marks))

@dataclass(frozen=True)
class Branch:
    n:int
    h:int
    D:int
    next_D:int
    segment:int
    descendant:int
    t:int
    selected_numerator:int
    branch:int
    word:int
    winding:int

def historical_branch(a,b,segment):
    """Exact selected branch from the historical descendant and marked force.

    segment is D_(n+h) * F_(n,h), in its unwrapped integer lift.
    a and b retain full raw Q, R and winding. Reject inconsistent source.
    """
    M=a.M;h=radix_depth(M);D=a.D;C=b.D
    if b.M!=M or b.clock-a.clock!=h or C%D or D%2==0 or D<1:
        raise ValueError("historical chart")
    rho=C//D
    if b.scaled!=M*rho*a.scaled+segment:
        raise ValueError("unpaid signed Gamma segment")
    # Recover phase numerators from full quotient/remainder identity.
    A=(D*a.residue+a.remainder)//M
    Y=(C*b.residue+b.remainder)//M
    assert M*A==D*a.residue+a.remainder and M*Y==C*b.residue+b.remainder
    assert 0<=A<D and 0<=Y<C
    if (Y-segment)%rho:raise ValueError("off historical image")
    t=(Y-segment)//rho
    # Single inverse on the odd domain, independent of Haar branch averaging.
    # Solve via the SMALL radix inverse, rather than multiply two
    # huge historical numerators. Equivalent to (M^-1*t) mod D.
    v,s=divmod(t,D)
    word=(-pow(D,-1,M)*s)%M
    selected,rem=divmod(s+D*word,M)
    assert rem==0 and 0<=selected<D and selected==A and s==a.remainder
    winding=word-v
    assert M*selected-t==D*winding
    branch=(-pow(D,-1,M)*t)%M
    assert branch==winding%M and word==(branch+v)%M
    assert word==a.residue
    # All unwrapped carry is still available, not reconstructed from label.
    return Branch(a.clock,h,D,C,segment,Y,t,selected,branch,word,winding)

def atlas_capital(labels,L,M,H,lam=F(1)):
    """Reverse chronological mean-one capital on h residue classes.

    Entire finite selected score retained; log comparisons use exact rationals.
    """
    W=tuple(labels);B=len(W);h=radix_depth(M);lam=F(lam)
    if not B or L<1 or B%L or not h<=H<L or any(not 0<=w<M for w in W) or not F(-1,2)<=lam<=1:
        raise ValueError("paid atlas, lag and factor range")
    p,q=lam.numerator,lam.denominator
    grouped=[Counter() for _ in range(h)]
    marks=[];matches=0;ell_total=0
    for c in range(0,B,L):
        cell=W[c:c+L]
        future=Counter()
        # Reverse add the next admissible later clock; no future resampling.
        for i in reversed(range(L)):
            if i+H+1<L:future[cell[i+H+1]]+=1
            ell=sum(future.values());value=future[cell[i]]
            mean,var=branch_scores(future,M)
            factor=F(M*(q*L+p*value),q*M*L+p*ell)
            grouped[(c+i)%h][(value,ell)]+=1
            marks.append((c+i,cell[i],tuple(sorted(future.items())),ell,value,mean,var,factor))
            matches+=value;ell_total+=ell
    products=[]
    for group in grouped:
        # Exact factored products; avoid huge repeated GCDs.
        num=prod((M*(q*L+p*c))**j for (c,e),j in group.items())
        den=prod((q*M*L+p*e)**j for (c,e),j in group.items())
        products.append(F(num,den))
    capital=sum(products,F(0))/h
    charge=F(2*M*matches,B*L)
    mu=F(2*ell_total,B*L)
    assert mu==F((L-H-1)*(L-H),L*L)
    return dict(capital=capital,products=tuple(products),charge=charge,mu=mu,
                matches=matches,eligible=ell_total,marks=tuple(marks),
                factor_histograms=tuple(tuple(sorted(g.items())) for g in grouped))

def floor_log2(x):
    x=F(x)
    if x<=0:raise ValueError("positive capital")
    k=x.numerator.bit_length()-x.denominator.bit_length()
    if k>=0:
        if x.numerator<x.denominator<<k:k-=1
    elif x.numerator<<(-k)<x.denominator:k-=1
    return k

def tail_exponent(B,L,M,H,t):
    """P[F_B >= 2 mu + t] <= exp(-this) (Haar, exact exponent).
    Finite anchored grids add the inherited whole-epoch atom discrepancy.
    """
    h=radix_depth(M);t=F(t)
    if B%L or not h<=H<L or t<0:raise ValueError("tail domain")
    return F(B,4*M*h)*t

def centered_tail_exponent(B,L,M,H,t,*,lower=False):
    """Exact upper/lower centered tail exponent, plus the signed factor tilt.

    Haar event probability <= exp(-exponent); finite grid adds EC atom debt.
    """
    h=radix_depth(M);t=F(t)
    if min(B,L)<1 or B%L or not h<=H<L or t<=0:raise ValueError("tail domain")
    mu=F((L-H-1)*(L-H),L*L)
    if lower:
        if t>mu:raise ValueError("empty lower event")
        lam=-t/(2*mu);e=F(B,8*M*h)*t*t/mu
    else:
        lam=t/(mu+t);e=F(B,4*M*h)*t*t/(mu+t)
    return lam,e

def tagged_digits(count,h):
    """Deterministic repeated marker + injective non-1 tags.

    All digits >=1; no repeated substring of length 2*(h+k).
    """
    if count<1 or h<1:raise ValueError("positive code")
    k=1
    while 14**k < ceil(F(count,h+k)):k+=1
    P=h+k;blocks=ceil(F(count,P));assert blocks<=14**k
    digits=[]
    for i in range(blocks):
        tag=[2]*k;j=i
        for t in reversed(range(k)):
            j,a=divmod(j,14);tag[t]=a+2
        assert j==0
        digits.extend([1]*h+tag)
    return tuple(digits[:count]),k,P

def prefix_value(digits):
    p=0
    for d in digits:
        if not 0<=d<16:raise ValueError("digit")
        p=16*p+d
    return p

def code_shift(lo,hi,S,digits):
    """Grid shift certified inside a prescribed descendant-completed cylinder."""
    lo,hi=F(lo),F(hi);P=prefix_value(digits);C=16**len(digits)
    if S<1 or S%2==0 or hi<lo or hi-lo>F(1,8*C) or F(8,S)>F(1,C):
        raise ValueError("insufficient paid code precision")
    k=floor(lo)+1
    j=floor(S*(k+F(2*P+1,2*C)-lo))
    if j%S==0:j-=1
    x=F(j,S)
    a,b=lo+x-k,hi+x-k
    assert F(P,C)<a<=b<F(P+1,C) and x%1
    return x,k,(a,b)

def code_word_labels(digits,M,B):
    h=radix_depth(M)
    if len(digits)<B+h:raise ValueError("unpaid next digit")
    out=[]
    for i in range(B):out.append(prefix_value(digits[i:i+h]))
    return tuple(out)

def max_ridge(labels,L):
    """Longest consecutive equality at a fixed positive lag below L."""
    W=tuple(labels);best=0;witness=None
    for d in range(1,min(L,len(W))):
        run=0
        for i in range(len(W)-d):
            if W[i]==W[i+d]:
                run+=1
                if run>best:best=run;witness=(i-run+1,d,run)
            else:run=0
    return best,witness

def dyadic_current(hist,D,R,M,L,lam=F(1)):
    """Marked 2-primary character shells and their exact factor telescoping."""
    h=radix_depth(M);lam=F(lam)
    if D<1 or D%2==0 or not 0<=R<D or L<1 or not F(-1,2)<=lam<=1:
        raise ValueError("native remainder/tilt domain")
    ell=sum(hist.values());rows=[];before=ell
    if ell>L or any(not 0<=w<M or v<0 for w,v in hist.items()):raise ValueError("histogram")
    for j in range(1,4*h+1):
        q=2**j
        u=(-pow(D,-1,q)*R)%q
        after=sum(v for w,v in hist.items() if w%q==u)
        shell=F(q*after-(q//2)*before,M)
        factor=(1+lam*F(q*after,M*L))/(1+lam*F((q//2)*before,M*L))
        rows.append((j,q,u,before,after,shell,factor))
        before=after
    assert sum((r[-2] for r in rows),F(0))==before-F(ell,M)
    assert prod(r[-1] for r in rows)==(1+lam*F(before,L))/(1+lam*F(ell,M*L))
    return tuple(rows)

def dyadic_atlas(labels,L,M,H):
    """Exact global signed aperture-shell ledger, all long pairs."""
    W=tuple(labels);B=len(W);depth=4*radix_depth(M)
    if not B or L<1 or B%L or not 0<=H<L or any(not 0<=w<M for w in W):
        raise ValueError("atlas")
    exact=[0]*(depth+1)
    for c in range(0,B,L):
        for a in range(c,c+L):
            for b in range(a+H+1,c+L):
                x=W[a]^W[b];d=(x&-x).bit_length()-1 if x else depth
                exact[d]+=2
    vals=tuple(F((2**j)*sum(exact[j:]),B*L) for j in range(depth+1))
    increments=tuple(b-a for a,b in zip(vals,vals[1:]))
    assert sum(increments,F(0))==vals[-1]-vals[0]
    return vals,increments,tuple(exact)
