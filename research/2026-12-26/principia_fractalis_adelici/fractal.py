"""Exact vacuum renormalization and finite marked adelic Collatz correspondences.

The real coordinate is retained. Unmarked real/quotient data are not an integer lift.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
import importlib.util

_p=Path(__file__).resolve().parent.parent/'principia_convolutionis_causalis/convolution.py'
_spec=importlib.util.spec_from_file_location('cc_native',_p)
_cc=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(_cc)
mark,step,itinerary,apply,cylinder,lattice,valuation=(_cc.mark,_cc.step,_cc.itinerary,_cc.apply,_cc.cylinder,_cc.lattice,_cc.valuation)

def defect(w):
    n,A,C,_,_=mark(w)
    return C+3**n-2**A

def defect_sum(w):
    n,A,C,P,X=mark(w)
    return sum(3**(n-1-j)*P[j]*(4-2**a) for j,a in enumerate(w))

def ren(w):
    n,A,C,_,_=mark(w)
    return F(3,4)**n,F(2**A,4**n),F(C+3**n-2**A,4**n)

def ren_compose(u,v):
    r,q,e=ren(u);s,h,f=ren(v)
    return s*r,q*h,s*e+q*f

def real_branch(a,x):
    return F(3*x+1,2**a)

def real_word(w,x):
    r,q,e=ren(w)
    return 1+(r*(x-1)+e)/q

def rational_step(x):
    x=F(x)
    if x.numerator%2!=1 or x.denominator%2!=1 or 3*x+1==0:
        raise ValueError("odd rational with defined valuation required")
    t=3*x+1
    a=valuation(t.numerator)-valuation(t.denominator)
    return t/2**a,a

def periodic(w):
    n,A,C,_,_=mark(w)
    if not n:raise ValueError("nonempty word")
    return F(C,2**A-3**n)

def filter_rows(w):
    c=F(3,4);Q=L=F(1)
    yield Q,L
    for a in w:
        L=c*L+(1-c)*Q;Q*=F(2)**(a-2)
        yield Q,L

def target_class(w):
    n,A,C,_,_=mark(w);m=3**n
    return C*pow(2**A,-1,m)%m,m

def local_mod(x,p,e):
    x=F(x);m=p**e
    if x.denominator%p==0:raise ValueError("nonintegral at local prime")
    return x.numerator*pow(x.denominator,-1,m)%m

def crt(pairs):
    z,M=0,1
    for r,m in pairs:
        if m==1:continue
        z=(z+M*((r-z)*pow(M,-1,m)%m))%(M*m);M*=m
    return z,M

def local_transport(w,residues,b,s):
    """Source reports: dict p:(residue,depth), with 2-depth b and 3-depth s.
    Return exact target finite reports, retaining w and source externally.
    """
    n,A,C,_,_=mark(w);P=2**A;B=3**n
    if b<A+1 or s<0 or residues.get(2,(None,None))[1]!=b or residues.get(3,(None,None))[1]!=s:
        raise ValueError("inadequate or inconsistent marked source aperture")
    x2=residues[2][0]%2**b;num=B*x2+C
    if num%2**(A+1)!=P:raise ValueError("word not legal in source binary cylinder")
    out={2:((num//P)%2**(b-A),b-A)}
    x3=residues[3][0]%3**s
    out[3]=((B*x3+C)*pow(P,-1,3**(s+n))%3**(s+n),s+n)
    for p,(x,e) in residues.items():
        if p in (2,3):continue
        if p<5 or e<0:raise ValueError("prime/depth")
        m=p**e
        out[p]=((B*x+C)*pow(P,-1,m)%m,e)
    return out

def local_inverse(w,reports):
    n,A,C,_,_=mark(w);P=2**A;B=3**n
    if 2 not in reports or 3 not in reports or reports[2][1]<1 or reports[3][1]<n:
        raise ValueError("inadequate target aperture")
    y2,b=reports[2];y3,s=reports[3]
    if y2%2!=1 or (P*y3-C)%B:raise ValueError("target not legal")
    out={2:((P*y2-C)*pow(B,-1,2**(b+A))%2**(b+A),b+A),
         3:((P*y3-C)//B%3**(s-n),s-n)}
    for p,(y,e) in reports.items():
        if p in (2,3):continue
        m=p**e
        out[p]=((P*y-C)*pow(B,-1,m)%m,e)
    return out

def fold_report(residues):
    return crt([(r,p**e) for p,(r,e) in sorted(residues.items())])

def make_report(x,depths):
    return {p:(local_mod(x,p,e),e) for p,e in depths.items()}

def fold_interval(residue,M,lo,hi):
    """Unique integer in closed observed interval and residue; refuse aliases."""
    lo,hi=F(lo),F(hi)
    if hi<lo or hi-lo>=M:raise ValueError("interval not injective")
    k=(lo-residue)/M
    k=-((-k.numerator)//k.denominator)
    x=residue+M*k
    if x>hi:raise ValueError("no integer consistent with aperture")
    return x

def reverse_digits(r,p,k):
    """Low-order p-adic digits plotted left-to-right, exact real coordinate."""
    t=0
    for _ in range(k):
        r,d=divmod(r,p);t=t*p+d
    return F(t,p**k)

def plot_projection(w):
    """Source and terminal finite cylinder midpoints in digit-reversal coordinates."""
    x,m=cylinder(w);A=m.bit_length()-2
    y,N=target_class(w);n=len(w)
    return reverse_digits((x-1)//2,2,A)+F(1,2**(A+1)),reverse_digits(y,3,n)+F(1,2*3**n),defect(w)

def odd_factors(n):
    if n<1 or n%2==0:raise ValueError("positive odd modulus")
    out={};p=3
    while p*p<=n:
        e=0
        while n%p==0:n//=p;e+=1
        if e:out[p]=e
        p+=2
    if n>1:out[n]=1
    return out

def native_admission(x,w,lo,hi,max_rows=96,extra_binary=0):
    """Authenticate the odd modulus from TL raw-source rows; report x via CCa paired ports.
    x is an actual marked integer probe, not an independently observed hidden state.
    """
    n,A,C,_,_=mark(w);b=A+1+extra_binary
    if not F(lo)<=x<=F(hi):raise ValueError("seed not in certified interval")
    a,m=cylinder(w)
    if x%m!=a:raise ValueError("seed not in marked word cylinder")
    from itertools import chain
    for j,R,D,K,lanes in chain([(0,F(),1,1,())],_cc.talisman_rows(max_rows)):
        if 2**b*D<=F(hi)-F(lo):continue
        reports={2:(x%2**b,b),3:(0,0)}
        for p,e in odd_factors(D).items():
            m=p**e;phase=_cc.masked_report(R,x,m)
            reports[p]=(int(phase*m),e)
        a=fold_interval(*fold_report(reports),lo,hi)
        if a!=x:raise AssertionError("source mask inconsistency")
        return j,R,D,K,lanes,reports
    raise ValueError("native conductor not yet sufficient")
