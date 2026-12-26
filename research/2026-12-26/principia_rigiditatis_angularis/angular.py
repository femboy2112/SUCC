"""Fixed-origin angular channel; exact rational diagnostics, not a normality proof."""
from fractions import Fraction as F
from collections import Counter, defaultdict
from itertools import combinations, product
from math import floor, comb, factorial
from pathlib import Path
import importlib.util
HERE=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location("ra_aa",HERE.parent/"principia_aperturae_ancestralis/aperture.py")
AA=importlib.util.module_from_spec(s);s.loader.exec_module(AA)
DC,HC,NC=AA.DC,AA.HC,AA.NC
P=tuple(AA.P)
POLES=tuple(HC.CC.G.POLES)

def completed_interval(rs,n,N):
    """Unwrapped completed BBP phase, with actual positive tail cap."""
    lo=rs[N]["raw"]*F(16)**(n-N)
    hi=lo+F(16)**(n-N)*NC.SRC.forcing(N+1)/15
    return lo,hi

def stable_floor(lo,hi):
    if floor(lo)!=floor(hi):raise ValueError("unresolved interval; refine, do not discard")
    return floor(lo)

def frame_aperture(xi,k,B=64):
    """Exact comparison of fixed rational frames; preserve unwrapped signed shift."""
    xi=F(xi);d=xi.denominator
    while d%2==0:d//=2
    if d==1:raise ValueError("phase-trivial frame")
    q=19**k
    L=1
    while 16**L<=d:L+=1
    if q<16**L or B<=L:raise ValueError("insufficient aperture")
    if any(xi.denominator%p==0 for p in P) or AA.local_mod(xi,19,k):
        raise ValueError("not matched primary/absolute frame")
    start=max(AA.frame_label(xi,B)["earliest"],B)
    N=start+B+20;rs=NC.journal(N);matches=[];receipts=[]
    for n in range(start,start+B):
        lo,hi=completed_interval(rs,n,N);delta=16**n*xi
        w=stable_floor(lo,hi);w1=stable_floor(lo+delta,hi+delta)
        a=AA.local_mod(delta-(w1-w),19,k)
        matches.append(a==0)
        receipts.append((n,delta,w,w1,a))
    for i in range(B-L):assert not(matches[i] and matches[i+L])
    assert 2*sum(not x for x in matches)>=B-L
    return dict(seed=xi,denominator=d,L=L,q=q,start=start,B=B,matched=sum(matches),
                mismatches=B-sum(matches),rows=receipts)

def selected_cells(B,depths,cutoffs,M=2,lag=2):
    """Actual six-way phase cells. No discarded row, no fitted residual, ledger attached."""
    if M<2 or lag<0:raise ValueError("scope")
    N=2*B+lag+20;rs=NC.journal(N)
    rows=AA.augmented_bank(B,2*B-1,depths,cutoffs);scale=16**lag
    cells=[];ledger=[]
    for r in rows:
        n=r["n"];lo,hi=completed_interval(rs,n+lag,N)
        labels=[AA.clock_label(r["augmented"][p],p,depths[p],M,scale) for p in P]
        x=sum((z["phase"] for z in labels),F())
        v=stable_floor(M*(lo-x),M*(hi-x))%M
        b=tuple(z["phase_bin"] for z in labels)+(v,)
        c=tuple(z["integer_residue"] for z in labels)
        # Single fixed report, not adaptive time partition; retained carry conditions separately.
        cells.append((0,c,b,F(1)))
        ledger.append(dict(n=n,epoch=r["epoch"],raw=r["raw"],force=r["force"],
                           complement=r["complement"],augmented=r["augmented"],
                           old=r["old"],direct=r["direct"],deliveries=r["deliveries"],
                           primary=labels,conditional_carry=c,bins=b,completion_interval=(lo,hi),
                           residual_interval=(lo-x,hi-x)))
    return cells,ledger

def interaction_energy(cells,M):
    """Exact average conditional squared top-order contrast on the uniform M^6 grid."""
    groups=defaultdict(Counter);mass=F()
    for R,c,b,w in cells:
        w=F(w)
        if w<0 or len(b)!=6 or any(not 0<=a<M for a in b):raise ValueError("cell")
        groups[(R,c)][tuple(b)]+=w;mass+=w
    if mass<=0:raise ValueError("empty measure")
    energy=F()
    for tab in groups.values():
        n=sum(tab.values());z=F()
        for j in range(7):
            for S in combinations(range(6),j):
                marg=Counter()
                for b,w in tab.items():marg[tuple(b[i] for i in S)]+=w
                z+=(-1)**(6-j)*M**j*sum(w*w for w in marg.values())/n**2
        assert z>=0
        energy+=n*z/mass
    return energy

def grid_control(M,a):
    """Haar primaries and every proper subset; mixture of diagonal locking and Haar."""
    a=F(a)
    if not 0<=a<=1:raise ValueError("weight")
    return [(0,(),b,(1-a)/M**6+(a/M**5 if sum(b)%M==0 else 0))
            for b in product(range(M),repeat=6)]

def bernoulli(n):
    b=[F(1)]
    for k in range(1,n+1):b.append(-sum(comb(k+1,j)*b[j] for j in range(k))/(k+1))
    return b

def bernpoly(n,x):
    x=F(x);b=bernoulli(n)
    return sum(comb(n,j)*b[j]*x**(n-j) for j in range(n+1))

def green(r,x):
    if r<1:raise ValueError("order")
    return (-1)**(r+1)*bernpoly(2*r,F(x)%1)/factorial(2*r)

def primitive_green(r,x):
    return sum(c*green(r,d*x)/d**(2*r) for d,c in ((1,1),(2,-1),(3,-1),(6,1)))

def chi8(a):
    return {1:1,3:-1,5:-1,7:1}.get(a%8,0)

def negative_zeta(r):
    return -bernoulli(2*r)[-1]/(2*r)

def negative_L8(r):
    return -8**(2*r-1)*sum(chi8(a)*bernpoly(2*r,F(a,8)) for a in range(1,9))/(2*r)

def pole_energy(r,poles=POLES):
    return sum(a*b*primitive_green(r,x-y) for x,a in poles for y,b in poles)

def negative_value_energy(r):
    K=(-1)**r*negative_zeta(r)/factorial(2*r-1)
    chi=(-1)**r*F(8)**(1-2*r)*negative_L8(r)/factorial(2*r-1)
    return 30*(1-F(2)**(-2*r))*(1-F(3)**(-2*r))*K+F(15,2)*(1+F(3)**(-2*r))*chi

def grid_ceiling(r,N):
    return (1-F(N)**(-2*r))*green(r,0)
