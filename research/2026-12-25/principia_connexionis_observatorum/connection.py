"""Source-labelled chronological Gamma paths; exact ordinary and radix-affine comparison transports."""
from fractions import Fraction as F
from math import factorial, floor
from itertools import product
from collections import defaultdict
from pathlib import Path
from functools import lru_cache
import importlib.util
HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("conn_support",HERE.parent/"principia_supportus_causalis/support.py")
SUP=importlib.util.module_from_spec(sp);sp.loader.exec_module(SUP)
IO=SUP.IO
B=16
RHO=F(1,B)

def recover(end):
    rows,null,births,rails,d=SUP.source(end)
    vertices=[dict(n=0,P=F(0),Q=F(0),mid=F(0),delta=F(0))]+rails
    return rows,null,births,vertices

def shifted(v,seed):
    out=[]
    for r in v:
        z=dict(r);c=B**r["n"]*seed
        for k in ("P","Q","mid"):z[k]+=c
        # Preserve shifted winding without overwriting the original source marks.
        z["comparison_seed"]=seed
        z["comparison_winding"]={k:floor(z[k]) for k in ("P","Q","mid")}
        out.append(z)
    return out

def step(v,i,j,W,affine=False):
    if W not in ("P","Q") or not 0<=i<j<len(v):raise ValueError("forward labelled edge")
    return v[j][W]-(B**(j-i) if affine else 1)*v[i][W]

def transport(v,start,length,labels,affine=False,initial=F(0)):
    if len(length)!=len(labels) or any(r<=0 for r in length):raise ValueError("positive composition")
    i=start;x=F(initial);edges=[]
    for r,W in zip(length,labels):
        j=i+r;k=step(v,i,j,W,affine)
        y=(B**r if affine else 1)*x+k
        edges.append(dict(i=i,j=j,rail=W,force=k,input=x,output=y,
                          input_winding=floor(x),output_winding=floor(y)))
        i,x=j,y
    return dict(start=start,end=i,affine=affine,initial=F(initial),length=list(length),
                labels=list(labels),edges=edges,output=x,winding=floor(x),phase=x%1)

def compositions(d):
    if d==0:yield ();return
    for r in range(1,d+1):
        for tail in compositions(d-r):yield (r,)+tail

def coeff(s,d):
    if d<0 or s<0:raise ValueError("order and lag")
    c=F(1)
    for j in range(d):c*=F(s+j,j+1)
    return c

def path_weight(s,length):
    s=F(s);w=s**len(length)/factorial(len(length))
    for r in length:w/=r
    return w

def bridge_stats(s,d):
    s=F(s)
    if s<=0 or d<1:raise ValueError("positive shape and lag")
    a=coeff(s,d);mass=first=second=F(0)
    for l in compositions(d):
        w=path_weight(s,l);mass+=w
        first+=w*(l[0]==1);second+=w*sum(r*r for r in l)
    assert mass==a
    assert second/a==F(d)*(d+s)/(s+1)
    assert first/a>=s/(s+d-1)
    # Independent recurrence of generator exponential: d a_d = s sum_{j<d} a_j.
    assert d*a==s*sum(coeff(s,i) for i in range(d))
    return dict(s=s,d=d,coefficient=a,gamma_coefficient=RHO**d*a,
                first_unit=first/a,first_unit_bound=s/(s+d-1),
                sum_squares=second/a)

def path_bank(v,start,d,h,s,affine=False,initial=F(0)):
    a=coeff(F(s),d);records=[];mass=F(0)
    for l in compositions(d):
        w=path_weight(F(s),l)/(a*2**len(l))
        for labels in product(("P","Q"),repeat=len(l)):
            r=transport(v,start,l,labels,affine,initial)
            r.update(weight=w,turns=h*r["output"],harmonic=h)
            records.append(r);mass+=w
    assert mass==1
    return records

def aggregated_paths(records):
    out=defaultdict(F)
    for z in records:out[z["turns"]]+=z["weight"]
    return sorted(out.items())

def dynamic_bridge(v,start,d,h,s,affine=False,initial=F(0)):
    # Independent triangular recursion by jump count and last edge; keeps exact
    # unwrapped turn as key. Original path ledger is retained separately.
    s=F(s);end=start+d
    cur=[defaultdict(F) for _ in range(d+1)]
    cur[0][h*(B**d if affine else 1)*initial]=F(1)
    total=defaultdict(F)
    for k in range(1,d+1):
        nxt=[defaultdict(F) for _ in range(d+1)]
        for u,bucket in enumerate(cur):
            for j in range(u+1,d+1):
                for W in ("P","Q"):
                    t=h*(B**(d-j) if affine else 1)*step(v,start+u,start+j,W,affine)
                    for phase,mass in bucket.items():nxt[j][phase+t]+=mass*F(1,2*(j-u))
        for phase,mass in nxt[d].items():total[phase]+=mass*s**k/factorial(k)/coeff(s,d)
        cur=nxt
    assert sum(total.values())==1
    return sorted(total.items())

def phase_box(records):
    # Existing exact outward interval instrument (fixed point).
    I,D,N=IO.I,IO.D,IO.N
    z=I.sum_boxes([D.scale(I.unit(r["turns"]),(r["weight"],r["weight"])) for r in records])
    return N.box_abs2(z)

def midpoint_phase(v,i,j,h,affine=False,initial=F(0)):
    k=B**(j-i) if affine else 1
    return h*(k*initial+v[j]["mid"]-k*v[i]["mid"])

def edge_contrast(v,i,j,h,affine=False,terminal=None):
    if terminal is None:terminal=j
    if not j<=terminal:raise ValueError("terminal precedes edge")
    dd=step(v,i,j,"P",affine)-step(v,i,j,"Q",affine)
    return h*(B**(terminal-j) if affine else 1)*dd

def corrected_route(v,start,length,labels,affine=True,offset=F(0)):
    if not length or len(length)!=len(labels):raise ValueError("nonempty route")
    # The actual vertical frame change translates from one rail state to the other.
    i=start;prev="P";off=F(offset);x=v[i][prev]+off;switches=[]
    for r,W in zip(length,labels):
        c=v[i][W]-v[i][prev];x+=c
        switches.append(dict(n=i,old=prev,new=W,translation=c))
        assert x==v[i][W]+off
        slope=B**r if affine else 1
        x=slope*x+step(v,i,i+r,W,affine);off*=slope
        i+=r;prev=W;assert x==v[i][W]+off
    # Compare all paths in common P frame at terminal.
    c=v[i]["P"]-v[i][prev]
    switches.append(dict(n=i,old=prev,new="P",translation=c))
    return dict(start=start,end=i,labels=list(labels),initial=v[start]["P"]+F(offset),switches=switches,output=x+c,expected=v[i]["P"]+off,winding=floor(x+c))

def horizon(n,h):
    if n<=0 or not h:raise ValueError("positive clock and nonzero harmonic")
    # largest ell with b^ell * (15/16)|h| / n <= 1/4
    c=F(15,16)*abs(h)/n
    if c>F(1,4):raise ValueError("not late")
    ell=0
    while c*B<=F(1,4):c*=B;ell+=1
    if ell+1>n:raise ValueError("not enough clocks")
    return ell+1

def horizon_bound(v,n,h,s=None):
    d=horizon(n,h);s=F(d if s is None else s);i=n-d
    c=abs(edge_contrast(v,i,i+1,h,True,n))
    if not F(1,8*B)<=c<=F(3,8):raise ValueError("finite shell outside certified contrast")
    # 1-cos(pi*c) >= 2 c² for c in [0,1], sin(pi*c/2)>=c.
    # Exact rational, deliberately conservative; no float certification.
    p=s/(s+d-1);cap=1-p*2*c*c
    return dict(n=n,h=h,d=d,s=s,start=i,contrast=c,first_unit_lower=p,
                modulus_upper=cap,modulus_squared_upper=cap*cap)

def gauge_controls(v,i,length,labels,seed):
    j=i+sum(length);z=shifted(v,seed)
    a=transport(v,i,length,labels);b=transport(z,i,length,labels)
    assert b["output"]-a["output"]==(B**j-B**i)*seed
    c=transport(v,i,length,labels,True,v[i]["P"])
    d=transport(z,i,length,labels,True,z[i]["P"])
    assert d["output"]-c["output"]==B**j*seed
    return dict(seed=seed,ordinary=[a,b],affine=[c,d])

def source_defects(original,other):
    if len(original)!=len(other):raise ValueError("same clocks")
    dif=[other[i]["P"]-original[i]["P"] for i in range(len(original))]
    kicks=[dif[i]-B*dif[i-1] for i in range(1,len(dif))]
    for i in range(len(dif)):
        assert dif[i]/B**i==dif[0]+sum(kicks[j-1]/B**j for j in range(1,i+1))
    return dict(anchor=dif[0],offset=dif,defects=kicks)

def late_edit(v,birth,edited):
    out=[]
    for r in v:
        z=dict(r);n=r["n"];c=F(0) if n<birth else B**(n-birth)*edited
        for W in ("P","Q","mid"):z[W]+=c
        z["comparison_winding"]={k:floor(z[k]) for k in ("P","Q","mid")}
        out.append(z)
    return out
