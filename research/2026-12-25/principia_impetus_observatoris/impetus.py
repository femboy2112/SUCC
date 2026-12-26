"""IMPETUS OBSERVATORIS: two-rail work geometry, certified gap and empirical momentum."""
from fractions import Fraction as F
from collections import Counter,defaultdict
from math import floor,ceil,isqrt
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("io_re",HERE.parent/"principia_recurrentiae_causalis/recurrence.py")
R=importlib.util.module_from_spec(sp);sp.loader.exec_module(R)
IM,E,Q,N,V,B,SRC=R.IM,R.E,R.Q,R.N,R.V,R.B,R.SRC
I,D=IM.I,IM.D
RADIX_Q=F(1,B)
SCALE=10**30


def down(x):return F(floor(x*SCALE),SCALE)
def up(x):return F(ceil(x*SCALE),SCALE)
def sqrt_up(x):
    z=ceil(x*SCALE*SCALE);k=isqrt(z)
    return F(k+int(k*k<z),SCALE)

def pi_bounds():
    lo,hi=SRC.pi_interval(24)
    return down(lo),up(hi)

def chord(angle_turns,pibox):
    """Certified 2(1-cos(pi*turns)); avoid subtracting nearly equal cosines."""
    p0,p1=pibox;d=abs(angle_turns)
    a=(p0*d)**2;b=(p1*d)**2
    return max(F(),down(a-b*b/12)),up(b)

def null_rows(rows,null):
    out=[]
    for z in null:
        n=z["n"];p=z["original_p"];q=z["original_q"]
        assert p==rows[n]["raw"]
        assert p-q==(B*(out[-1]["delta"] if out else F())+z["null_force"])
        mid=(p+q)/2
        assert mid+(p-q)/2==p and mid-(p-q)/2==q
        out.append(dict(n=n,P=p,Q=q,mid=mid,delta=p-q,
                        P_winding=floor(p),Q_winding=floor(q),mid_winding=floor(mid),
                        H=z["H"],k=z["k"],theta=z["theta"],local_g=z["g"],
                        reduced_g=z["reduced_g"],gamma=z["gamma"],null_force=z["null_force"]))
    return out

def cap_shell(bank,X,h,Rmax=12,cyclic=False):
    """All positive weights included by interval tail. Exact finite ground-mode bracket."""
    if X<2 or not h:raise ValueError("scope")
    rr=bank[X-1:2*X-1];assert len(rr)==X and rr[0]["n"]==X
    delta=[r["delta"] for r in rr];pibox=pi_bounds();q=RADIX_Q
    span=max(delta)-min(delta);thmax=up((pibox[1]*abs(h)*span)**2)
    cos_low=1-thmax/2
    if cos_low<=0:raise ValueError("late phase aperture needed")
    radius=min(Rmax,X-1) if not cyclic else Rmax
    lo=[F()]*X;hi=[F()]*X;edgecount=0;nearest=[]
    for r in range(1,radius+1):
        weight=q**r/r
        for i in range(X if cyclic else X-r):
            j=(i+r)%X
            v=chord(h*(delta[j]-delta[i]),pibox)
            for k in (i,j):
                lo[k]+=weight*v[0]/2
                hi[k]+=weight*v[1]/2
            if r==1:nearest.append(v)
            edgecount+=1
    tail=F() if not cyclic and radius==X-1 else q**(radius+1)/((radius+1)*(1-q))
    # Every vertex has at most two incidences per lag; theta² bounds 2(1-cos).
    tail_potential=tail*thmax
    hi=[x+tail_potential for x in hi]
    avg=(sum(lo,F())/X,sum(hi,F())/X)
    # Nearest-edge kinetic >= cos_low*q/X * sum |w[j]-w[i]|².
    eta=sqrt_up(F(X*X)*avg[1]/(q*cos_low))
    lower=max(min(lo),max(F(),1-eta)**2*avg[0])
    assert lower<=avg[1]
    power=3 if cyclic else 4
    constant=(pibox[0]**2*h*h*q/(1024*(1-q)),
              pibox[1]**2*h*h*q/(1024*(1-q))) if cyclic else (
                  pibox[0]**2*h*h*F(7,24)*q/(256*(1-q)**2),
                  pibox[1]**2*h*h*F(7,24)*q/(256*(1-q)**2))
    return dict(X=X,h=h,cyclic=cyclic,retained_lags=radius,edges=edgecount,
                span=span,cos_low=cos_low,tail_potential=tail_potential,
                nearest_min_chord=min(v[0] for v in nearest),
                potential_by_vertex=list(zip(lo,hi)),midpoint_test=avg,
                ground=(lower,avg[1]),amplitude_uniformity=eta,
                scaled_ground=(X**power*lower,X**power*avg[1]),
                limiting_constant=constant)

def cbox(z):
    x,y=z
    return floor(x*D.S),ceil(x*D.S),floor(y*D.S),ceil(y*D.S)

def norm_box(z):
    def sq(l,u):return (0 if l<=0<=u else min(l*l,u*u),max(l*l,u*u))
    a,b=sq(z[0],z[1]);c,d=sq(z[2],z[3])
    return F(a+c,D.S**2),F(b+d,D.S**2)

def pair_add(x,y):return (x[0]+y[0],x[1]+y[1])

def overlaps(x,y):return max(x[0],y[0])<=min(x[1],y[1])

def source_edge(bank,i,j,h,wi,wj):
    """Independent full raw phase products vs midpoint kinetic/geometry split."""
    a,b=bank[i-1],bank[j-1]
    def rail(k):
        # Full midpoint lift includes the half-integer winding. No phase chosen anew.
        fa=I.mul(cbox(wi),I.unit(-h*a["mid"]))
        fb=I.mul(cbox(wj),I.unit(-h*b["mid"]))
        return D.sub(I.mul(I.unit(h*b[k]),fb),I.mul(I.unit(h*a[k]),fa))
    p,q=rail("P"),rail("Q")
    direct=pair_add(norm_box(p),norm_box(q))
    # theta/2 = pi*h*(delta_j-delta_i)/2. Re/Im e(theta/(4*pi)).
    z=I.unit(F(h,4)*(b["delta"]-a["delta"]))
    kin=I.mul(D.sub(cbox(wj),cbox(wi)),(z[0],z[1],0,0))
    geo=I.mul(I.add(cbox(wj),cbox(wi)),(0,0,z[2],z[3]))
    k=tuple(2*a for a in norm_box(kin));g=tuple(2*a for a in norm_box(geo))
    split=pair_add(k,g)
    assert overlaps(direct,split)
    return dict(i=i,j=j,h=h,wi=wi,wj=wj,source_null=(a["delta"],b["delta"]),
                source_midpoint_winding=(a["mid_winding"],b["mid_winding"]),
                direct=direct,relative_kinetic=k,geometric=g,split=split)

def exact_edge_control():
    # Rational unit half-angle (3+4i)/5; exact signed interference/orthogonal split.
    from fractions import Fraction as F
    def add(a,b):return a[0]+b[0],a[1]+b[1]
    def neg(a):return -a[0],-a[1]
    def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
    def conj(a):return a[0],-a[1]
    def norm(a):return a[0]*a[0]+a[1]*a[1]
    z=(F(3,5),F(4,5));a=(F(1),F(1,2));b=(F(-2,3),F(1,4))
    P=add(mul(z,b),neg(mul(conj(z),a)))
    Q0=add(mul(conj(z),b),neg(mul(z,a)))
    k=2*z[0]**2*norm(add(b,neg(a)));g=2*z[1]**2*norm(add(b,a))
    assert norm(P)+norm(Q0)==k+g
    # Under coordinated common gauge the rail products and work are unchanged.
    phase=(F(5,13),F(12,13))
    assert norm(mul(phase,P))==norm(P) and norm(mul(phase,Q0))==norm(Q0)
    return dict(total=norm(P)+norm(Q0),kinetic=k,geometry=g,unitary_gauge=True)

def observer_work(report,bank,adaptive=True,coarse=False):
    """Independent exact empirical momentum and population-weight work."""
    q=bank["q"];counts=defaultdict(Counter);A=F();out=[]
    for t,r in enumerate(report["records"]):
        mark=R.mark(r,adaptive,coarse,bank["outer"]);c=counts[mark];m=sum(c.values())
        pa=F(c[r["cell"]],m) if m else F(1,q)
        psq=F(sum(v*v for v in c.values()),m*m) if m else F(1,q)
        local=q*psq-1;radial=2*q*(pa-psq)
        momentum=1-2*pa+psq;kin=q*momentum/(m+1)
        old=A;before=R.state_energy(c,m,q)
        c[r["cell"]]+=1;after=R.state_energy(c,m+1,q)
        A+=after-before
        assert A-old==local+radial+kin
        D0=old/t if t else F()
        D1=A/(t+1);population=local-D0
        if t:assert (t+1)*(D1-D0)==population+radial+kin
        out.append(dict(n=r["n"],m=m,mark=mark,cell=r["cell"],norm_momentum=momentum,
                        radial_work=radial,population_work=population,finite_work=kin,
                        old_debt=D0,new_debt=D1,initial=(t==0),collision_mass=A))
    direct=IM.far_ledger(report,bank,1,adaptive,coarse)
    assert A/len(out)==direct["debt"]
    return dict(debt=direct["debt"],records=out)

def fourier_bridge(rows,report,bank,h,adaptive=False):
    """Finite cell-phase readout gives conditional spectral debt by Parseval."""
    q=bank["q"];groups=defaultdict(Counter);bin_carry=[]
    for r in report["records"]:
        n=r["n"];x=h*rows[n]["raw"];a=r["cell"];xi=(q*x)%1
        assert (F(a,q)-x+xi/q).denominator==1
        groups[R.mark(r,adaptive,False,bank["outer"])][a]+=1
        bin_carry.append(dict(n=n,cell=a,xi=xi,integer_carry=floor(x)))
    total=F();direct=(F(),F());N0=len(report["records"])
    for c in groups.values():
        m=sum(c.values());total+=R.state_energy(c,m,q)/N0
        for ell in range(1,q):
            box=I.sum_boxes([D.scale(I.unit(F(ell*a,q)),F(n,m)) for a,n in c.items()])
            sq=N.box_abs2(box)
            direct=pair_add(direct,(F(m,N0)*sq[0],F(m,N0)*sq[1]))
    assert direct[0]<=total<=direct[1]
    return dict(q=q,N=N0,adaptive=adaptive,exact=total,Fourier_interval=direct,bin_carry=bin_carry)

def lock_control(bank,X,h):
    # Common completed-lock seed would be -pi/16; same forces and delta.
    # The raw P tail is bounded from SRC; Q has the exact additional finite null.
    rr=bank[X-1:2*X-1]
    hi=max(SRC.tail_budget(r["n"])+abs(r["delta"]) for r in rr)
    # Comparison coherent return differs from 1 by <=7|h| times maximal tail.
    cap=7*abs(h)*hi
    return dict(X=X,h=h,seed="common completed lock -pi/16, NOT literal zero seed",
                null_unchanged=True,gauge_spectrum_unchanged=True,
                lock_return_modulus_lower=max(F(),1-cap),phase_error=cap)
