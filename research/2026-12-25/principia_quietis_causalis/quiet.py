"""QUIETIS: authentic two-rail local admission + chronological Gamma heat ledger.

All experiments use exact rational arithmetic or the inherited certified circle boxes.
Circular shell is a computational aperture, NOT an actual periodic source.
"""
from fractions import Fraction as F
from math import lcm,gcd,comb
import json
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("quiet_nav",HERE.parent/"principia_navigationis_causalis/navigation.py")
N=importlib.util.module_from_spec(sp);sp.loader.exec_module(N)
V,I,D,B,SRC=N.V,N.I,N.D,N.B,N.SRC
Q=F(1,B);S=D.S

def rail_forces(n):
    h=2*n-1
    p=F(4,8*n-7)-F(1,2*h)-F(1,8*n-3)-F(1,2*(4*n-1))
    q=F(2,4*n-3)+F(2,8*n-5)+F(1,2*h)-F(1,2*(8*n-1))
    ep=lcm(h,4*n-1,8*n-7,8*n-3);eq=lcm(h,4*n-3,8*n-5,8*n-1)
    return p,q,ep,eq

def talisman(H):
    """LC-01/02/04: decode P from the signed local null, no P phase input."""
    pstate=qstate=v=F();rows=[];hc=1
    for n in range(1,H+1):
        p,q,ep,eq=rail_forces(n)
        g=gcd(ep,eq);red=gcd(p.denominator,q.denominator)
        assert p==SRC.forcing(n)
        assert g==lcm(3,2*n-1) and red==g//(3 if n%9==8 else 1)
        L=lcm(ep,eq);a,c=ep//g,eq//g;z=L*(p-q)
        assert z.denominator==1 and gcd(a,c)==1
        gamma=F((int(z)*pow(c,-1,a))%a,ep) if a>1 else F()
        assert gamma==p-(3 if n==1 else 0)
        assert 0<=gamma<F(1,g)
        hc=lcm(hc,g);pstate=B*pstate+p;qstate=B*qstate+q;v=B*v+gamma
        assert pstate-v==3*B**(n-1)
        theta=(hc*v)%1;k=int(hc*(v%1)-theta)
        assert v%1==F(k,hc)+theta/hc and (pstate-qstate)%1==(v-qstate)%1
        rows.append(dict(n=n,p=p,q=q,EP=ep,EQ=eq,g=g,reduced_g=red,H=hc,
                         null_force=p-q,integer_null=z,gamma=gamma,theta=theta,k=k,
                         original_p=pstate,original_q=qstate,null_derived=v))
    return rows

def shadow_admission(s,a,L):
    # Read the exact ancestor receipt, not a fresh mutation with a different prior.
    prior=json.loads((HERE.parent/"principia_navigationis_causalis/receipt.json").read_text())
    bank=[x for x in prior["mutations"] if (x["edit"]["s"],x["edit"]["a"],x["edit"]["L"])==(s,a,L)]
    if len(bank)!=1:raise ValueError("need exact parent mutation")
    mut=bank[0];e=mut["edit"];d=F(*e["delta"])
    p,q,ep,eq=rail_forces(s);g=gcd(ep,eq);red=gcd(p.denominator,q.denominator)
    hist=e["H"]
    assert hist%g==0
    # single-rail change is not null-preserving; common edit fails both-support admission.
    assert d!=0 and (g*d).denominator!=1 and (red*d).denominator!=1
    assert abs(d)<F(1,g)
    assert not ((p+d).denominator and ep%(p+d).denominator==0 and eq%(q+d).denominator==0)
    price=abs(hist*d);assert price.denominator==1
    return dict(s=s,a=a,L=L,delta=d,price=price,g=g,reduced_g=red,H=hist,
        local_min_price=F(hist,g),local_reduced_min_price=F(hist,red),
        common_offset_in_local_lattice=False,single_edit_changes_null=True,
        retained_anchor_lock_cap=F(*e["cap"]),mutant_completed_energy=[F(*v) for v in mut["mutant_completed_energy"]])

def conv(a,b):
    n=len(a);assert n==len(b)
    return [sum((a[j]*b[(k-j)%n] for j in range(n)),F()) for k in range(n)]

def reverse(a):return [a[(-j)%len(a)] for j in range(len(a))]

def circle_gamma(n,s,q=Q):
    """Exact modulo-n periodization of every forward age (including winding mass)."""
    if n<2 or s<1:raise ValueError("positive shape and shell width>=2")
    p=[(1-q)*q**j/(1-q**n) for j in range(n)]
    out=[F(1)]+[F()]*(n-1)
    for _ in range(s):out=conv(out,p)
    assert sum(out)==1 and min(out)>0
    return out

def circle_fleet(n,M,q=Q):
    S0=int(F(M,2)*(1-q)/q)
    if S0<1:raise ValueError("invalid fleet")
    p=circle_gamma(n,1,q);a=[F(1)]+[F()]*(n-1);acc=[F()]*n
    for _ in range(S0):
        a=conv(a,p);acc=[x+y for x,y in zip(acc,a)]
    out=[x/S0 for x in acc]
    assert sum(out)==1
    return out,S0

def plus(x,y):return (x[0]+y[0],x[1]+y[1])
def minus(x,y):return (x[0]-y[0],x[1]-y[1])
def dot(x,y):return x[0]*y[0]+x[1]*y[1]
def times(x,w):return (x[0]*w,x[1]*w)
def csum(xs):
    s=(F(),F())
    for x in xs:s=plus(s,x)
    return s
def mean(z):return times(csum(z),F(1,len(z)))
def norm2(x):return sum((dot(z,z) for z in x),F())/len(x)
def inner(x,y):return sum((dot(a,b) for a,b in zip(x,y)),F())/len(x)
def shift(z,j):return [z[(i+j)%len(z)] for i in range(len(z))]
def apply(kernel,z):
    return [csum(times(z[(i+j)%len(z)],w) for j,w in enumerate(kernel)) for i in range(len(z))]

def ledger(z,kernel):
    """Exact forward age resolution; symmetric two-path relative kernel and hidden residual."""
    n=len(z);assert n==len(kernel) and sum(kernel)==1
    out=apply(kernel,z);rev=reverse(kernel)
    rel=conv(rev,kernel)
    assert sum(rel)==1 and rel==reverse(rel)
    heat=apply(rel,z);energy=norm2(out);initial=norm2(z)
    assert energy==inner(z,heat)
    root=dot(mean(z),mean(z));assert mean(out)==mean(z) and root<=energy<=initial
    # Two independent exact routes to the hidden rail; not independent arithmetic observations.
    hidden=sum((w*norm2([minus(x,y) for x,y in zip(shift(z,j),out)])
                for j,w in enumerate(kernel)),F())
    variations=[norm2([minus(x,y) for x,y in zip(z,shift(z,j))]) for j in range(n)]
    pair=sum((w*v for w,v in zip(rel,variations)),F())/2
    assert hidden==pair==initial-energy
    # Phase-motion diagnostic; a constant lock has zero motion, nonzero absolute root.
    speed=norm2([minus(x,y) for x,y in zip(out,shift(out,1))])
    return dict(initial=initial,root=root,walking=energy,hidden=hidden,
                relative=rel,relative_energy=inner(z,heat),speed=speed,
                signed_lags=[inner(z,shift(z,j)) for j in range(n)],filtered=out)

def phasor_midpoints(rows,start,count,h):
    """Certified midpoint proxy for the actual cofactor, with explicit absolute phase error."""
    z=[];rad=F();absolute=F()
    for n in range(start,start+count):
        r=rows[n];x=F(r["k"],r["H"])
        b=I.unit(h*x)
        z.append((F(b[0]+b[1],2*S),F(b[2]+b[3],2*S)))
        rad=max(rad,F(b[1]-b[0]+b[3]-b[2],2*S))
        absolute=max(absolute,7*abs(h)*(F(1,r["H"])+SRC.tail_budget(n)))
    return z,rad,absolute

def energy_box(value,eps):
    e=eps*(2+eps)
    return max(F(),value-e),min(F(1),value+e)

def actual_report(rows,start,count,h,s,M):
    z,rad,absolute=phasor_midpoints(rows,start,count,h)
    g=circle_gamma(count,s);k,S0=circle_fleet(count,M)
    one=ledger(z,g);fleet=ledger(z,k)
    # All source phase/rounding error is explicit; path winding is charged separately.
    eps=rad+absolute
    gmean=F(s)*Q/(1-Q);fmean=F(S0+1,2)*Q/(1-Q)
    for r,am in ((one,gmean),(fleet,fmean)):
        r["cofactor_energy_box"]=energy_box(r["walking"],rad)
        r["absolute_cyclic_box"]=energy_box(r["walking"],eps)
        # averaged squared norm difference <= 4 times expected wrapped fraction
        r["actual_unwrapped_cap"]=min(F(1),4*am/count)
    return dict(start=start,count=count,h=h,shape=s,width=M,shape_count=S0,
        midpoint_error=rad,absolute_port_error=absolute,one=one,fleet=fleet,
        one_mean_age=gmean,fleet_mean_age=fmean)

def fleet_monotone(M,ages,q=Q):
    # Same prior as VI-06, but telescope the age-order slope via negative binomial duality.
    S0=int(F(M,2)*(1-q)/q);v=V.crew_prior(M,q)
    z=[]
    for j in range(ages):
        # recurrence across j for each negative-binomial coefficient
        k=(1-q)/q/S0*sum((F(comb(j+r,j))*q**(j+1)*(1-q)**r
                            for r in range(S0)),F())
        z.append(k)
    assert z[:min(ages,M)]==v["weights"][:min(ages,M)]
    assert all(a>=b for a,b in zip(z,z[1:]))
    return dict(M=M,shapes=S0,weights=z,first=z[0],
                exact_shift_l1=2*z[0],cap=2*(1-q)/(q*S0),
                remaining=1-sum(z))

def charge_word(harmonics,lags):
    if len(harmonics)!=len(lags) or any(d<0 for d in lags):raise ValueError("invalid word")
    return sum(h*B**d for h,d in zip(harmonics,lags))

def charge_check(rows,n,hs,ds):
    q=charge_word(hs,ds)
    # Actual raw completed common phase has certified enclosure at base n.
    lo,hi=SRC.tail_interval(n,max(ds)+10);a=(lo+hi)/2+rows[n]["raw"]
    # Two routes: common transported charge and individual factor evaluation.
    from functools import reduce
    left=reduce(I.mul,[I.unit(h*B**d*a) for h,d in zip(hs,ds)],D.ONE)
    right=I.unit(q*a)
    overlap=D.intersect(left,right)
    err=7*sum(abs(h)*B**d for h,d in zip(hs,ds))*(hi-lo)/2
    return dict(n=n,harmonics=hs,lags=ds,charge=q,common_product=overlap,
                target_enclosure=D.pad(overlap,err),actual_shared_tail_bound=err)

def coupled_head_report(start,count,first_age,width,h,heat_shape):
    """Exact proxy walk/relative heat on the actual signed VIATORIS response."""
    if h%B==0:raise ValueError("primitive h required")
    z=V.heterodyne(start,count,first_age,width,h)
    c0,c1=V.pi_coeff(h);C=F(B*B+1,6*B*B)/c0
    pts=[];err=F()
    for r in z["rows"]:
        b=D.scale(r["signed_completed"],(1/c1,1/c0))
        pts.append((F(b[0]+b[1],2*S),F(b[2]+b[3],2*S)))
        err=max(err,F(b[1]-b[0]+b[3]-b[2],2*S))
    k=circle_gamma(count,heat_shape)
    l=ledger(pts,k)
    e=err*(2*C+err)
    return dict(start=start,count=count,h=h,heat_shape=heat_shape,source_tail=z["tail"],
                coefficient=(c0,c1),proxy_error=err,ledger=l,
                signed_readout_energy=(max(F(),l["walking"]-e),min(C*C,l["walking"]+e)),
                head_bank=z)

def controls(n=8):
    lock=[(F(1),F())]*n
    rotor=[[(F(1),F()),(F(),F(1)),(-F(1),F()),(F(),-F(1))][j%4] for j in range(n)]
    bank=[]
    for s in (1,8,64):
        k=circle_gamma(n,s)
        a=ledger(lock,k);b=ledger(rotor,k)
        assert (a["root"],a["walking"],a["hidden"],a["speed"])==(1,1,0,0)
        assert b["root"]==0
        bank.append(dict(shape=s,lock=a,rotor=b))
    assert all(a["rotor"]["walking"]>b["rotor"]["walking"] for a,b in zip(bank,bank[1:]))
    return bank

def order_ledger(z,M):
    """Order label is a second hidden rail: variance of shape responses."""
    n=len(z);K,smax=circle_fleet(n,M);p=circle_gamma(n,1)
    a=z;v=[]
    for _ in range(smax):
        a=apply(p,a);v.append(a)
    center=[times(csum(row),F(1,smax)) for row in zip(*v)]
    assert center==apply(K,z)
    avg=sum((norm2(x) for x in v),F())/smax
    hidden=sum((norm2([minus(a,b) for a,b in zip(x,center)]) for x in v),F())/smax
    assert avg==norm2(center)+hidden
    assert norm2(z)==(norm2(z)-avg)+hidden+norm2(center)
    return dict(shapes=smax,initial=norm2(z),within_shape_hidden=norm2(z)-avg,
                between_shape_hidden=hidden,walking=norm2(center))
