"""Exact native exterior calorimetry. A deterministic marked ledger, NOT heat in joules.

Keep raw signed shell, squared shell, survival, reference, and all carry
distinct. No stochastic assumption on selected arithmetic trajectories.
"""
from fractions import Fraction as Q
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
from math import prod
import sys

ROOT=Path(__file__).resolve().parents[3]
def load(name,path):
    s=spec_from_file_location(name,ROOT/path);m=module_from_spec(s)
    sys.modules[s.name]=m;s.loader.exec_module(m);return m
EX=load("rad_native_exterior","research/2026-12-30/principia_exterioris_solenoidis/exterior.py")

def shell(q,v,d):
    """Index q per layer; None is a ZERO operand, never a finite split."""
    if type(q) is not int or q<2 or type(d) is not int or d<0 or (v is not None and (type(v) is not int or v<0)):
        raise ValueError("nonnegative integral filtration")
    I=tuple(int(v is None or j<=v) for j in range(d+1))
    z=tuple(q**j*I[j]-q**(j-1)*I[j-1] for j in range(1,d+1))
    h=tuple(t*t for t in z)
    c=tuple((Q(h[j-1],q**(j-1))-(q-2)*z[j-1])/(q-1) for j in range(1,d+1))
    assert c==tuple(q**j*I[j] for j in range(d))
    return dict(q=q,depth=d,valuation=v,survival=I,shell=z,square=h,
                corrected=c,decoded=tuple(int(c[j]/q**j) for j in range(d)),
                censor=bool(I[-1]),exact_zero=v is None)

def uniform_reference(q,d):
    """All d finite cut cells plus the survivor; explicit N rail & squared Schmidt weights."""
    if type(q) is not int or q<2 or type(d) is not int or d<1:raise ValueError("finite tower")
    rows=tuple(dict(n=n,probability=Q(q-1,q**(n+1)),censored=False) for n in range(d))
    rows+= (dict(n=d,probability=Q(1,q**d),censored=True),)
    assert sum(x["probability"] for x in rows)==1
    law=aggregate(q,d,tuple((x["probability"],x["n"],("reference",x["n"])) for x in rows))
    assert law["charges"]==(Q(1),)*(d+1)
    assert law["signed"]==(Q(0),)*d
    assert law["energy"]==tuple((q-1)*q**j for j in range(d))
    assert all(x==0 for _,_,x in law["mixed"])
    return dict(rail=rows,law=law,thermal_ratio=Q(1,q),
                squared_schmidt_weights=tuple(x["probability"] for x in rows))

def aggregate(q,d,records):
    """Records (nonnegative comparison weight, clipped/unclipped valuation, mark).
    Cross products are raw, NOT covariances; do not assume random selected source.
    """
    records=tuple(records);rows=[]
    f=[Q(0)]*(d+1);a=[Q(0)]*d;h=[Q(0)]*d
    mixed={(i,j):Q(0) for i in range(d) for j in range(i+1,d)}
    endpoint=Q(0);cnt=[Q(0)]*(d+1)
    for w,v,mark in records:
        w=Q(w)
        if w<0:raise ValueError("positive comparison measure")
        r=shell(q,v,d);z=r["shell"]
        for j,I in enumerate(r["survival"]):f[j]+=w*q**j*I
        for j,t in enumerate(z):a[j]+=w*t;h[j]+=w*t*t
        for i,j in mixed:mixed[i,j]+=w*z[i]*z[j]
        endpoint+=w*sum(z)**2
        cnt[d if v is None else min(v,d)]+=w
        rows.append(dict(weight=w,mark=mark,tape=r))
    assert tuple(a)==tuple(y-x for x,y in zip(f,f[1:]))
    assert tuple(h)==tuple(q**j*(f[j]+(q-2)*f[j+1]) for j in range(d))
    for (i,j),v in mixed.items():assert v==(q-1)*q**i*a[j]
    assert endpoint==sum(h)+2*sum(mixed.values())==f[0]+(q**d-2)*f[-1]
    cq=tuple((Q(h[j],q**j)-(q-2)*a[j])/(q-1) for j in range(d))
    assert cq==tuple(f[:-1])
    prob=tuple(x/f[0] for x in cnt) if f[0] else None
    if prob is not None:assert sum(prob)==1
    return dict(q=q,depth=d,rows=tuple(rows),charges=tuple(f),signed=tuple(a),
                energy=tuple(h),corrected=cq,cut_masses=tuple(cnt),N_rail=prob,
                mixed=tuple((i+1,j+1,v) for (i,j),v in mixed.items()),endpoint_energy=endpoint,
                total_energy=sum(h),normalized_activity=sum(cq))

def rz_atlas(atlas,exterior_rows=None):
    """Use the original pair domain including terminal survivors. Optional raw exterior witnesses."""
    B,L,M,d,H=atlas.B,atlas.L,atlas.M,atlas.depth,atlas.H
    w=Q(2,B*L);pairs=atlas.pairs
    if exterior_rows is not None and len(exterior_rows)!=len(pairs):raise ValueError("incomplete exterior")
    rec=[]
    for k,(i,j,c) in enumerate(pairs):
        mark=(i,j,c);v=c-1
        if exterior_rows is not None:
            m=exterior_rows[k]
            assert (m["left"].clock,m["right"].clock,m["cut"])==(i,j,c)
            v=EX.vp(m["determinant"],2);mark=m
            assert min(d,v if v is not None else d)==c-1
        rec.append((w,v,mark))
    r=aggregate(2,d,rec)
    assert r["charges"]==atlas.charges and r["signed"]==atlas.signed
    assert r["corrected"]==atlas.variation
    F,mu=r["charges"][-1],r["charges"][0]
    Q_B=r["total_energy"]/M;debt=Q(M*(2*H+1),L)
    floor=Q(M-1,M)-Q((M*M-1)*(2*H+1),3*M*L)
    assert F/4<=Q_B<=(1-Q(1,M))*(F+debt)
    assert Q_B>=max(Q(0),floor)
    return dict(native=atlas,calorimeter=r,terminal=F,mu=mu,Q_B=Q_B,
                floor=max(Q(0),floor),debt=debt,
                upper=(1-Q(1,M))*(F+debt),lower=F/4)

def local_crossing(e,depths=None):
    """Actual PP correction compared to the transported, equal-rank no-switch baseline.
    Full inert and ramified channels, and scalar RZ. No finite zero is promoted to merger.
    """
    ex=EX.pp_crossing(e);base=3*e.delta//2**e.common_rank
    assert 2**e.common_rank*base==3*e.delta
    z0=EX.chiral(base,-base);z1=EX.chiral(e.next_delta,-e.next_delta)
    # u-v is primitive at 2 and has beta-depth 1. Norm = 3.
    def v(z):
        return (EX.vp(z.a,2),EX.beta_depth(z)) if z!=EX.ZERO else (None,None)
    vb,va=v(z0),v(z1)
    assert vb==(e.binary-e.common_rank,2*(e.ternary+1)+1)
    if e.merged: assert va==(None,None)
    else:assert va==(e.next_binary,2*e.next_ternary+1)
    if depths is None:
        depths=tuple(max(t for t in (a,b) if t is not None)+2 for a,b in zip(vb,va))
    rows=[]
    for q,b,a,d in ((4,vb[0],va[0],depths[0]),(3,vb[1],va[1],depths[1]),(2,vb[0],va[0],depths[0])):
        old,new=shell(q,b,d),shell(q,a,d)
        gain=tuple(y-x for x,y in zip(old["decoded"],new["decoded"]))
        # d shells resolve j<=d-1, and spill/censor is retained in the terminal mark.
        net=sum(gain);complete=b<d and a is not None and a<d
        if complete:assert net==a-b
        rows.append(dict(q=q,before=old,after=new,net=net,gain=gain,complete=complete))
    if not e.merged and all(r["complete"] for r in rows):
        assert rows[0]["net"]==rows[2]["net"]==e.binary_recharge
        assert rows[1]["net"]==-2*e.ternary_loss
    return dict(exterior=ex,base=base,base_chiral=z0,after_chiral=z1,depths=depths,
                channels=tuple(rows),merged=e.merged)

def occupation_cap(x,N):
    """Source-only exact ninth-power cap for N nonroot, distinct emitted odd states.
    Exclude 1; every state after x is ±1 mod 6. Uses no orbit maximum.
    """
    if type(x) is not int or x<=1 or x%2==0 or type(N) is not int or N<0:raise ValueError("nonroot odd source and finite cut")
    A=Q(352,315) # (1+1/15)*(1+1/21), first eligible block (5,7)
    m=max(1,N//2)
    return Q(1) if N==0 else ((1+Q(1,3*x))*A)**9*m

def chronological(states,labels):
    """Raw native central Gamma and sublinear absolute/quadratic area bounds.
    Distinctness is tested on the N states used by the product, excluding root.
    """
    states=tuple(states);labels=tuple(labels);N=len(labels)
    if len(states)!=N+1:raise ValueError("complete history required")
    tape=EX.word_area_tape(labels,states[0])
    assert tuple(tape["states"])==states
    s=tape["trace"][-1];x=states[0];rho=tape["rho"]
    L=prod((1+Q(1,3*y) for y in states[:-1]),start=Q(1))
    assert s==x*(L-1)
    impulses=tuple(b-a for a,b in zip(tape["area"],tape["area"][1:]))
    tv=sum(map(abs,impulses),Q(0));heat=sum((t*t for t in impulses),Q(0))
    tvbound=4*s*s+(x+Q(1,2))*s
    assert tv<=tvbound and heat<=tv*tv
    for i,a in enumerate(impulses):
        ds=tape["trace"][i+1]-tape["trace"][i]
        assert a==(tape["trace"][i]*(rho[i]-rho[i+1])+(rho[i]-1)*ds)/2
    # Actual no-orbit-maximum source cap on each fixed, distinct, nonroot prefix.
    good=x>1 and all(y>1 for y in states[:-1]) and len(set(states[:-1]))==N
    cap=occupation_cap(x,N) if good else None
    if good:
        assert all(y%6 in (1,5) for y in states[1:])
        assert L**9<=cap
        # s<=x L and x+1/2 <= (3/2)x for x>=1, L>=1.
        assert tv<=Q(11,2)*x*x*L*L
        assert tv**9<=(Q(11,2)*x*x)**9*cap**2
        assert heat**9<=(Q(11,2)*x*x)**18*cap**4
    return dict(tape=tape,L=L,s=s,impulses=impulses,variation=tv,heat=heat,
                variation_bound=tvbound,distinct_nonroot=good,cap9=cap)

def lag_budget(t):
    """Exact fixed source, general lag: cancellation and both rank-deficit budgets.
    Applicability of polynomial cap is checked independently on each rail.
    """
    live=tuple(e for e in t.steps if not e.merged);N=len(live)
    if t.source==t.rival:raise ValueError("initial merger needs stopping receipt")
    u0=EX.vp(t.source-t.rival,2)
    delta=t.left_frames[N].x-t.right_frames[N].x;u=EX.vp(delta,2)
    r=tuple(local_crossing(e) for e in t.steps)
    assert all(all(c["complete"] for c in z["channels"]) for z in r if not z["merged"])
    heat2=sum(z["channels"][0]["net"] for z in r if not z["merged"])
    heat3=sum(z["channels"][1]["net"] for z in r if not z["merged"])
    assert heat2==t.recharge2 and heat3==-2*t.signed_loss3
    C=t.rank_sum
    assert C+u==heat2+u0
    rails=[]
    for fs in (t.left_frames,t.right_frames):
        s=tuple(f.x for f in fs[:N+1]);labels=fs[N].word.labels
        ch=chronological(s,labels)
        V=fs[N].word.P.bit_length()-1;J=V-C
        assert J>=0 and 2**V*s[-1]==3**N*s[0]*ch["L"]
        rails.append(dict(source=s[0],endpoint=s[-1],rank=V,deficit=J,chronology=ch,
                          scaled=Q(s[0])*ch["L"]/2**J))
    a,b=rails
    exact=3**N*(a["scaled"]-b["scaled"])
    assert exact==2**C*delta
    assert abs(exact)==2**(heat2+u0)*(abs(delta)//2**u)
    f=max(rails,key=lambda x:x["endpoint"])
    assert 2**(heat2+u0+f["deficit"])<3**N*f["source"]*f["chronology"]["L"]
    cap=f["chronology"]["cap9"]
    if cap is not None:
        assert 2**(9*(heat2+u0+f["deficit"])) < 3**(9*N)*f["source"]**9*cap
    # All raw provenance retained via native tape (both Gamma lanes, lag anchor).
    return dict(native=t,edges=r,rails=tuple(rails),N=N,gain2=heat2,signed_beta=heat3,
                positive_loss=t.positive_loss3,negative_loss=t.negative_loss3,
                signed_scale=exact,odd_part=abs(delta)//2**u,terminal_binary=u,
                source_bound_rail=f["source"],cap9=cap)


def silent_area(native):
    """Whole inherited 1^L 22 1^R hostile prefix, not just the pulse.
    Its real chronological area variation vanishes as L grows, while the
    uncensored inert recharge can be arbitrary. Moving source, not fixed orbit.
    """
    L=native["exhaustion"];R=native["parameters"]["R"];N=native["cut"]
    f=native["frames"][:N+1];labels=f[-1].word.labels
    assert labels==(1,)*L+(2,2)+(1,)*R
    a=chronological(tuple(v.x for v in f),labels);r=Q(2,3)**L
    end=Q(16,9)*r*Q(2,3)**R
    assert a["tape"]["rho"][L]==r and a["tape"]["rho"][-1]==end
    assert all(z==0 for z in a["impulses"][:L])
    assert all(z<0 for z in a["impulses"][L:L+2])
    assert all(z>0 for z in a["impulses"][L+2:])
    negative=Q(7,9)*r*(1-r);positive=Q(7,9)*r*(Q(16,9)*r-end)
    total=negative+positive
    assert a["variation"]==total==Q(7,9)*r*(1+Q(7,9)*r-end)
    assert total<Q(112,81)*r
    assert a["heat"]<=total**2
    return dict(L=L,R=R,rho_L=r,rho_end=end,negative_area=negative,positive_area=positive,
                variation=total,heat=a["heat"],chronology=a)
