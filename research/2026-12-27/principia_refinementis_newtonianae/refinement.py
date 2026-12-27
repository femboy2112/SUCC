"""Newton-Hensel cylinder refinement and complete finite survivor projection."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import sys
from math import gcd

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("newton_debt",
    HERE.parent/"principia_rigiditatis_exonerationis/debt.py")
D=importlib.util.module_from_spec(spec);sys.modules[spec.name]=D;spec.loader.exec_module(D)
R,GC=D.R,D.GC

def newton_inverse(A,p,n):
    """Exact doubled-digit inverse, with a replayable residual valuation."""
    if type(A) is not int or p not in (2,3) or type(n) is not int or n<1 or gcd(A,p)!=1:
        raise ValueError("unit coefficient, native prime, positive depth")
    k=1;x=pow(A,-1,p);rows=[(k,x)]
    while k<n:
        m=min(2*k,n);y=x*(2-A*x)%p**m
        assert (1-A*y-(1-A*x)**2)%p**m==0 and (A*y-1)%p**m==0
        k,x=m,y;rows.append((k,x))
    return x,tuple(rows)

def refine(f,r,a):
    """First consume exact binary rank pair. Ternary record or stable child.
    Record is a whole binary subcylinder; its subsequent phase is not guessed."""
    if type(r) is not int or type(a) is not int or min(r,a)<1:raise ValueError("positive ranks")
    L=f["L"];kappa=f["H"]+f["S"];b=f["unit_offset"];s=f["unit_slope"]
    assert s==2*3**kappa and kappa>=1
    K=2**(r+a);rhs=1+2**r*(2**a-1)
    A=3**L*s//2
    B=(rhs-3**L*b)//2
    inv,trace=newton_inverse(A,2,r+a);q0=B*inv%K
    assert (q0,K)==D.pair_cylinder(f,r,a)
    U=f["U"]+f["M"]*q0;M=f["M"]*K
    num=3**L*(b+s*q0)+2**r-1
    beta,rem=divmod(num,K)
    assert rem==0 and beta>0 and beta%2
    E=L+kappa;alpha=2*3**E
    v=R.valuation(beta,3)
    info=dict(r=r,a=a,q0=q0,K=K,U=U,M=M,beta=beta,alpha=alpha,E=E,
              binary_trace=trace,record=v>=E)
    if v<E:
        c=v;residue=(beta//3**c)%6
        mark=D.Mark(r,a,c,residue)
        child=D.cylinder(f["L0"],f["initial"],f["marks"]+(mark,))
        assert child is not None
        assert (child["U"],child["M"],child["H"])==(U,M,f["H"])
        assert child["unit_offset"]==beta//3**c and child["unit_slope"]==alpha//3**c
        info.update(child=child,c=c,residue=residue,S_next=f["S"]+L-c)
    else:
        info["record_offset"]=beta//3**E
    return info

def lift_record(f,row,g,residue):
    """Exact g valuation shell in a record; Newton invert its linear 3-unit."""
    if not row["record"] or type(g) is not int or g<0 or residue not in (1,5):
        raise ValueError("record shell with admitted unit residue required")
    p=3**(g+1);x,trace=newton_inverse(2,3,g+1)
    j=(3**g*residue-row["record_offset"])*x%p
    c=row["E"]+g;mark=D.Mark(row["r"],row["a"],c,residue)
    child=D.cylinder(f["L0"],f["initial"],f["marks"]+(mark,))
    if child is None:raise AssertionError("valid record shell")
    assert child["U"]==row["U"]+row["M"]*j and child["M"]==row["M"]*p
    assert child["H"]==f["H"]+g+1
    assert child["unit_offset"]==(row["record_offset"]+2*j)//3**g
    return dict(child=child,j=j,modulus=p,trace=trace,g=g,residue=residue)

def ceil_div(a,b):
    if b<=0:raise ValueError("positive denominator")
    return -((-a)//b)

def survivor_interval(f,bound):
    """Exact q interval satisfying original-source bound and every h_i>=h0.
    Bound is max initial unit, not height cutoff on intermediates."""
    if type(bound) is not int or bound<1:raise ValueError("positive source bound")
    U,M=f["U"],f["M"];L0=f["L0"]
    lo=max(0,ceil_div(ceil_div(4,2**L0)-U,M));hi=(bound-U)//M
    for row in f["rows"]:
        P,Q,C,L=row["P"],row["Q"],row["C"],row["next_L"]
        A=M*(2**L*Q-2**L0*P)
        B=2**L*(Q*U+C)-2**L0*P*U
        if A>0:lo=max(lo,ceil_div(-B,A))
        elif A<0:hi=min(hi,B//(-A))
        elif B<0:return None
        if lo>hi:return None
    return (lo,hi) if lo<=hi else None

def pair_intersects(lo,hi,q0,K):
    return ceil_div(lo-q0,K)<= (hi-q0)//K and hi>=q0

def compile_survivors(odd_bound,N):
    """Complete finite binary-prefix search with theorem-based record/clock pruning.
    All states after source can lie outside the declared odd-value bound."""
    if type(odd_bound) is not int or odd_bound<3 or type(N) is not int or N<0:
        raise ValueError("finite odd-value source bound and depth")
    active=[]
    for L in range(1,(odd_bound+1).bit_length()):
        B=(odd_bound+1)//2**L
        if B<1:continue
        for sigma in (1,5):
            f=D.cylinder(L,sigma,())
            v=survivor_interval(f,B)
            if v is not None:active.append((f,B,v))
    count=lambda nodes:sum(hi-lo+1 for _,_,(lo,hi) in nodes)
    receipt=[dict(depth=0,candidates=count(active),cylinders=len(active))]
    for n in range(1,N+1):
        nxt=[];records=clock=ineq=0;tested=0;record_sources=clock_sources=ineq_sources=0
        for f,B,(lo,hi) in active:
            umax=f["unit_offset"]+f["unit_slope"]*hi
            dmax=3**f["L"]*umax-1
            cap=(2*dmax).bit_length()-1
            for r in range(1,cap):
                for a in range(1,cap-r+1):
                    q0,K=D.pair_cylinder(f,r,a)
                    if not pair_intersects(lo,hi,q0,K):continue
                    tested+=1
                    population=(hi-q0)//K-max(0,ceil_div(lo-q0,K))+1
                    z=refine(f,r,a)
                    if z["record"]:
                        records+=1;record_sources+=population;continue
                    c=z["child"]
                    if c["S"]<=n:
                        clock+=1;clock_sources+=population;continue
                    interval=survivor_interval(c,B)
                    if interval is None:
                        ineq+=1;ineq_sources+=population;continue
                    ineq_sources+=population-(interval[1]-interval[0]+1)
                    nxt.append((c,B,interval))
        assert count(active)==count(nxt)+record_sources+clock_sources+ineq_sources
        active=nxt
        receipt.append(dict(depth=n,candidates=count(active),cylinders=len(active),tested_pairs=tested,
            record_prunes=records,clock_prunes=clock,inequality_prunes=ineq,record_sources=record_sources,
            clock_sources=clock_sources,inequality_sources=ineq_sources))
    return dict(nodes=active,receipt=receipt)

def sources(result):
    out=[]
    for f,_,(lo,hi) in result["nodes"]:
        out.extend((f["U"]+f["M"]*q)*2**f["L0"]-1 for q in range(lo,hi+1))
    assert len(out)==len(set(out))
    return tuple(sorted(out))

def shell_projector(b,j,g):
    """Difference of exact cyclic-character projection indicators."""
    if g<0:raise ValueError("nonnegative shell")
    z=b+2*j
    return int(z%3**g==0)-int(z%3**(g+1)==0)

def record_jump_mass(j):
    if type(j) is not int or j<1:raise ValueError("positive jump")
    return F(2,3**j)

def trigger_bound(L):
    if type(L) is not int or L<1:raise ValueError("positive rail length")
    r=2*3**(L-1)
    return F(1,2**r-1)-F(1,2**(3*r)-1)

def clock_horizon(h):
    """Exact minimum K>=0 with (3/2)^K >= (h+1)/2."""
    v=R.rail(h)
    if v["c"]:raise ValueError("canonical head required")
    k=0
    while 2*3**k<(h+1)*2**k:k+=1
    return k

def global_clock(h,N):
    """Fixed-source H record bound and monotone compensated head coordinate."""
    if type(N) is not int or N<0:raise ValueError("finite horizon")
    K=clock_horizon(h);z=h;S=0;H=1;escrow=F(h+1);rows=[];nonroot=0
    for i in range(1,N+1):
        e=R.transition(z);S+=e["w"];prev=H;H=max(H,1-S)
        value=F(e["h_next"]+1)*F(2,3)**(S-i)
        ratio=F(3,2)*F(e["y"]+1,2**e["r"]*e["y"]+1)
        assert value==escrow*ratio and ratio<=1
        if z!=1:
            nonroot+=1;assert ratio<=F(6,7)
        else:assert ratio==1
        assert value<=F(h+1)*F(6,7)**nonroot
        if h!=1:
            assert S>=i-K+1 and H<=max(1,K-1)
            if H>prev:assert i<=max(0,K-2)
        else:assert S==i and H==1
        rows.append(dict(i=i,h=e["h_next"],S=S,H=H,escrow=value,ratio=ratio,new_record=H>prev))
        z=e["h_next"];escrow=value
    return dict(h=h,K=K,record_horizon=max(0,K-2),H_bound=max(1,K-1),rows=rows)
