"""Fixed-origin primitive admittance and injective Gamma compression.

Exact finite certificates; arbitrary word cylinders are counted on the
full odd aperture, not assumed random along a fixed Collatz orbit.
"""
from fractions import Fraction as F
from math import comb
from collections import defaultdict
from observational_succ.talisman_causal_impedance import (
    response_history, response_zappa, cylinder_tower, odd_arrow, nat_address,
)
from observational_succ.talisman_causal_machine import gamma_word, check_word, macro_plan
from observational_succ.talisman_primitive_compensation import edge

BETA=F(1024,1125)
ALPHA=F(27,32)
ROOF=F(27,8)
SHELL=F(31,16)


def low_mass(m):
    """Exact full odd-aperture mass of A_(3m)<=5m."""
    if type(m) is not int or m<0:raise ValueError("nonnegative block")
    if m==0:return F(1)
    p=F(sum(comb(5*m,h) for h in range(3*m,5*m+1)),2**(5*m))
    assert p<=BETA**m
    return p


def coprime6_count(Y):
    """Number of positive odd nonmultiples of 3 <= rational Y."""
    q=int(Y//1)
    if q<1:return 0
    z,r=divmod(q,6)
    return 2*z+(r>=1)+(r>=5)


def shell_bound(j):
    """Count on a distinct trajectory in [2^j,2^(j+1)).
    Low word count on full aperture; high output count by injectivity;
    plus last k source clocks if their future falls outside the window.
    """
    if type(j) is not int or j<0:raise ValueError("nonnegative shell")
    m=j//5;k=3*m;X=2**(j+1)
    mu=low_mass(m);low=F(X,2)*mu
    assert low.denominator==1
    Y=X*ALPHA**m+ROOF**m-1
    high=0 if not k else coprime6_count(Y)
    cap=int(low)+high+k
    major=2**j*BETA**m+F(2*2**j,3)*ALPHA**m+ROOF**m/3+1+k
    assert cap<=major
    return dict(j=j,m=m,clock=k,aperture=X,low_mass=mu,low=int(low),
                high_roof=Y,high=high,boundary=k,cap=cap,major=major)


def harmonic_tail(M=0):
    """Uniform harmonic cap on distinct source windows all >=32^M."""
    if type(M) is not int or M<0:raise ValueError("nonnegative lower shell")
    r=F(1,32);c=F(27,256)
    K=(5*BETA**M/(1-BETA)+F(10,3)*ALPHA**M/(1-ALPHA)
       +SHELL*c**M/(3*(1-c))
       +SHELL*r**M/(1-r)
       +3*SHELL*r**M*(F(M,1)/(1-r)+r/(1-r)**2))
    assert 0<K<=F(171954853,2150997)<80
    return K


def native_window(xs):
    """Check consecutive raw native states and injective shell certificates.
    Need not know any future outside the finite window. Boundary paid.
    """
    xs=tuple(xs)
    if not xs or len(set(xs))!=len(xs):raise ValueError("nonempty distinct source window")
    for i,x in enumerate(xs):
        a,y=odd_arrow(x)
        if i+1<len(xs) and y!=xs[i+1]:raise ValueError("not a consecutive native window")
    N=len(xs);shells=defaultdict(list)
    for i,x in enumerate(xs):shells[x.bit_length()-1].append(i)
    rows=[]
    for j,indices in sorted(shells.items()):
        B=shell_bound(j);k=B["clock"];m=B["m"]
        low=[];high=[];boundary=[];targets=set()
        for i in indices:
            if i+k>=N:
                boundary.append((i,xs[i]));continue
            y=xs[i+k];assert y not in targets;targets.add(y)
            w=tuple(odd_arrow(z)[0] for z in xs[i:i+k]);A=sum(w)
            G=gamma_word(w);assert G["P"]*y==G["H"]*xs[i]+G["C"]
            row=dict(mark=nat_address((46,i)),clock=i,x=xs[i],target=y,gamma=G)
            if A<=5*m:low.append(row)
            else:
                assert y<=B["high_roof"] and y%6 in (1,5)
                high.append(row)
        assert len(low)<=B["low"] and len(high)<=B["high"] and len(boundary)<=k
        assert len(indices)<=B["cap"]
        rows.append(dict(shell=B,low=tuple(low),high=tuple(high),boundary=tuple(boundary),
                         observed=len(indices),indices=tuple(indices)))
    harmonic=sum((F(1,x) for x in xs),F(0))
    M=(min(xs).bit_length()-1)//5
    assert harmonic<=harmonic_tail(M)
    return dict(states=xs,rows=tuple(rows),harmonic=harmonic,tail_M=M,
                harmonic_cap=harmonic_tail(M),global_cap=harmonic_tail())


def primitive_admittance(x,n):
    """Absolute Gamma, two normalized primitive rails, PP and full exposure.
    The derived response is reciprocal pair_max, not individual unit rails.
    Raw vs live-stop kept separate, including merging arrow and steady.
    """
    R=response_history(x,n);B=R["source"]["source"];rows=[];q=F(1)
    for i,(r,e) in enumerate(zip(R["rows"],B["edges"])):
        s=r["source"];t=r["target"];a=r["letter"];p=e["pair_max"]
        assert p>0 and e["source"]["x"]==s and e["target"]["x"]==t
        W=q*s;Q=q*F(2**a,3);V=Q*t
        assert V==W+q/3 and W>=x
        # Normalized centered rails, including zero root marker.
        norms=[];next_norms=[];signed=[]
        for sign,key in ((-1,"minus"),(1,"plus")):
            old=e["source"][key];new=e["target"][key]
            u=F(0) if old is None else q*2**old[0]*3**old[1]*old[2]
            v=F(0) if new is None else Q*2**new[0]*3**new[1]*new[2]
            assert u==q*(s+sign) and v==Q*(t+sign)
            d=q/3+sign*(Q-q)
            assert v-u==d
            norms.append(u);next_norms.append(v);signed.append(d)
        assert sum(norms)==2*W and norms[1]-norms[0]==2*q
        assert sum(next_norms)==2*V and next_norms[1]-next_norms[0]==2*Q
        normalized=q*p
        if s>=3:
            assert W/12<=normalized<=W
            assert q>=F(x,12*p)
        rows.append(dict(mark=nat_address((47,i)),parent=r,parent_edge=e["mark"],clock=i,
                         scale=q,next_scale=Q,normalized_height=W,next_height=V,
                         primitive=p,raw_admittance=F(1,p),active_admittance=F(1,p) if e["live"] else F(0),
                         normalized_primitive=normalized,rails=tuple(norms),next_rails=tuple(next_norms),
                         signed_transport=tuple(signed),source_quotient=r["source_digit"]["previous_quotient"],
                         next_quotient=r["source_digit"]["quotient"]))
        q=Q
    xs=R["raw_sources"];D=None
    # Longest distinct source prefix: works also for absorbed paths.
    first=set();length=0
    for s in xs:
        if s in first:break
        first.add(s);length+=1
    D=native_window(xs[:length]);prefix=rows[:length]
    mass=sum((r["scale"] for r in prefix),F(0))
    adm=sum((r["raw_admittance"] for r in prefix),F(0))
    G=prefix[-1]["next_height"]/x
    assert mass==3*x*(G-1)
    # log G <= harmonic/3 < 80/3 < 40 log 2.
    assert G<2**40 and mass<3*x*(2**40-1)
    # Source >=3: 1/P <= 12/x ; steady included if it occurs once.
    assert adm<=12*D["harmonic"]<960
    assert all(r["normalized_height"]<2**40*x for r in prefix)
    assert all(r["normalized_primitive"]<=r["normalized_height"] for r in prefix if r["parent"]["source"]>=3)
    return dict(source=R,rows=tuple(rows),distinct=D,distinct_length=length,
                distinct_mass=mass,distinct_admittance=adm,distinct_gain=G,
                raw_admittance=sum((r["raw_admittance"] for r in rows),F(0)),
                active_admittance=sum((r["active_admittance"] for r in rows),F(0)),
                raw_mass=sum((r["scale"] for r in rows),F(0)))


def zero_digit_neutral_family(r):
    """Moving-source obstruction: arbitrarily many low-Q post-zero V clocks.
    k=2^r, x=2^(k+1)-1; A run exhausts source, then floor((r+2)/2) V.
    """
    if type(r) is not int or r<1:raise ValueError("positive exponent")
    k=2**r;x=2**(k+1)-1;y=2*3**k-1;l=(r+2)//2
    A=macro_plan(x);V=macro_plan(y)
    assert A["kind"]=="A" and A["turns"]==k and A["target"]==y
    assert V["kind"]=="V" and V["turns"]==l
    w=(1,)*k+(2,)*l;T=cylinder_tower(w,x)
    assert T["rows"][k-1]["quotient"]==0 and T["rows"][k-1]["previous_quotient"]==1
    assert all(z["digit"]==z["quotient"]==0 for z in T["rows"][k:])
    states=check_word(x,w);assert states[k]==y and states[-1]==V["target"]
    q=F(2,3)**k;scales=tuple(q*F(4,3)**j for j in range(l))
    mass=sum(scales,F(0));assert mass==3*q*(F(4,3)**l-1)
    return dict(r=r,origin=x,k=k,l=l,source_exhaustion=k,first_neutral=y,
                peak_scale=scales[-1],mass=mass,scales=scales,tower=T,
                A=A,V=V,states=states)


def admittance_zappa(A,M):
    """Reciprocal primitive pair response on raw J*0 events.
    Last target pair_max requires one explicit paid lookahead edge.
    """
    R=A["source"];Z=response_zappa(R,M);rows=A["rows"];out=[]
    last=edge(rows[-1]["parent"]["target"],len(rows))
    weights=tuple(r["raw_admittance"] for r in rows)+(F(1,last["pair_max"]),)
    index={m:i for i,m in enumerate(Z["native"]["native"]["marks"])}
    lanes={s:{k:[F(0)]*3 for k in ("frozen","transport","motion","before","after",
        "absolute","absolute_motion","excluded","within","cross","coarse","roof_debt")}
        for s in (0,1,2)}
    for z in Z["events"]:
        p=z["parent"];pair=p["pair"];i,j=(index[m] for m in pair["marks"])
        u=weights[i]*weights[j];v=weights[i+1]*weights[j+1]
        frozen=tuple(u*d for d in pair["current"])
        transport=tuple((v-u)*k for k in pair["new"])
        motion=tuple(a+b for a,b in zip(frozen,transport))
        before=tuple(u*k for k in pair["old"]);after=tuple(v*k for k in pair["new"])
        assert motion==tuple(b-a for a,b in zip(before,after))
        out.append(dict(parent=z,before_weight=u,after_weight=v,before=before,after=after,
                        frozen=frozen,transport=transport,motion=motion))
        h=p["raw_lag"];g=p["block_lag"]
        for s,L in lanes.items():
            d=abs(h)**s
            for a,k in enumerate(frozen):
                v0=k/d;L["frozen"][a]+=v0;L["transport"][a]+=transport[a]/d
                L["motion"][a]+=motion[a]/d;L["before"][a]+=before[a]/d;L["after"][a]+=after[a]/d
                L["absolute"][a]+=abs(v0);L["absolute_motion"][a]+=abs(motion[a])/d;L[p["kind"]][a]+=v0
                if pair["excluded"]:L["excluded"][a]+=v0
                if g:
                    c=k/abs(g)**s;L["coarse"][a]+=c;L["roof_debt"][a]+=v0-c
    old_cap=sum(weights[:-1],F(0))**2;new_cap=sum(weights[1:],F(0))**2
    for s,L in lanes.items():
        for a in range(3):
            assert L["motion"][a]==L["frozen"][a]+L["transport"][a]==L["after"][a]-L["before"][a]
            assert L["frozen"][a]==L["within"][a]+L["cross"][a]==L["within"][a]+L["coarse"][a]+L["roof_debt"][a]
            assert L["absolute"][a]<=old_cap and L["absolute_motion"][a]<=old_cap+new_cap
    xs=tuple(r["parent"]["source"] for r in rows);ys=tuple(r["parent"]["target"] for r in rows)
    old_rank=new_rank=None
    if len(set(xs))==len(xs):
        old_rank=A["distinct"];assert sum(weights[:-1])<=12*old_rank["harmonic"]<960
    if len(set(ys))==len(ys):
        new_rank=native_window(ys);assert sum(weights[1:])<=12*new_rank["harmonic"]<960
    return dict(native=Z,lookahead=last,weights=weights,events=tuple(out),spectra=lanes,
                old_cap=old_cap,new_cap=new_cap,old_rank=old_rank,new_rank=new_rank)
