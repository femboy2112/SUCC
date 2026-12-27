"""Bidirectional binary/ternary rail normalization with exact signed chronology."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import importlib.util
import sys

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("rail_coercivity",
    HERE.parent/"principia_coercivitatis_retrospectivae/coercivity.py")
C=importlib.util.module_from_spec(spec);sys.modules[spec.name]=C;spec.loader.exec_module(C)
R,PP,GC,DB=C.R,C.PP,C.GC,C.DB

def valuation(n,p):
    if type(n) is not int or n<=0 or p not in (2,3):raise ValueError("positive argument, native prime")
    a=0
    while n%p==0:n//=p;a+=1
    return a

def rail(x):
    if type(x) is not int or x<1 or x%2!=1:raise ValueError("positive odd value")
    a=valuation(x+1,2);c=valuation(x+1,3);L=a+c
    u=(x+1)//(2**a*3**c)
    return dict(x=x,u=u,a=a,c=c,L=L,head=u*2**L-1,tail=2*u*3**(L-1)-1)

def nu(r):
    if type(r) is not int or r<1:raise ValueError("positive discharge rank")
    return 0 if r%2 else 1+valuation(r,3)

def phase_regime(L,r):
    """Nonresonant phase is fixed by L,r; resonance retains the unit u."""
    v=nu(r)
    return dict(resonant=v==L,minimum=min(L,v),v=v)

def transition(h):
    v=rail(h)
    if v["c"]:raise ValueError("canonical rail head required")
    u,L=v["u"],v["L"]
    d=u*3**L-1;r=valuation(d,2);y=d//2**r
    nxt=rail(y);c=nxt["c"];w=L-c
    lam=F(3,2)**w*F(1,2**r);eta=(1-F(1,2**r))*F(2,3)**c
    assert 0<eta<1
    assert nxt["head"]+1==lam*(h+1)+eta
    assert 2*((lam*F(h+1,2)).numerator//(lam*F(h+1,2)).denominator+1)==nxt["head"]+1
    # ceil is valid because the exact fractional part is strictly nonzero.
    assert (lam*(h+1)).denominator!=1
    a_next=nxt["a"]
    assert w==a_next+L-nxt["L"]
    reg=phase_regime(L,r)
    if reg["resonant"]:assert c>=L
    else:assert c==reg["minimum"]
    assert (nxt["head"]>h)==(lam>1)
    if w<=0:assert nxt["head"]<h and y<h
    return dict(h=h,u=u,L=L,tail=v["tail"],r=r,y=y,c_next=c,
                L_next=nxt["L"],u_next=nxt["u"],a_next=a_next,
                h_next=nxt["head"],w=w,lambda_=lam,eta=eta,
                resonance=reg["resonant"],nu=reg["v"],
                left_labels=(1,)*(L-1)+(r+1,),right_labels=(1,)*c,
                tail_labels=(r+1,)+(1,)*(a_next-1),next_tail=nxt["tail"])

@lru_cache(maxsize=1)
def source_row():
    return list(DB.CC.talisman_rows(DB.TC.SK.CT.birth_bound(4)))[-1]

def exact_port(z):
    B=abs(z);return DB.masked_seam(z,B,source_row(),81,(2*B).bit_length()+1)

def verify_paths(h,wl,z,wr):
    """Unoriented marked co-terminal seam; no assumed source inequality."""
    l=PP.word(tuple(wl));r=PP.word(tuple(wr));m=(h-1)//2;n=(z-1)//2
    if m%l.P!=l.U or n%r.P!=r.U:raise ValueError("wrong valuation word")
    y=l.replay((m-l.U)//l.P);yy=r.replay((n-r.U)//r.P)
    x1=r.P*(l.H*h+l.C);x2=l.P*(r.H*z+r.C)
    delta=x1-x2;B=x1+x2
    p=DB.masked_seam(delta,B,source_row(),81,(2*B).bit_length()+1)
    if delta or p["decoded"] or y!=yy:raise ValueError("nonzero exact endpoint seam")
    return dict(end=2*y+1,delta=delta,receipt=p,left=l,right=r)

def marked_transition(h):
    e=transition(h)
    a=verify_paths(h,e["left_labels"],e["h_next"],e["right_labels"])
    assert a["end"]==e["y"]
    l=R.gamma_completion((h-1)//2,e["left_labels"])
    r=R.gamma_completion((e["h_next"]-1)//2,e["right_labels"])
    assert l["states"][-1]==r["states"][-1]==e["y"]
    tail=PP.word(e["tail_labels"]);m=(e["tail"]-1)//2
    assert m%tail.P==tail.U and 2*tail.replay((m-tail.U)//tail.P)+1==e["next_tail"]
    lanes={key:exact_port(e[key]) for key in ("h","u","L","r","y","c_next","L_next","w","a_next","h_next")}
    assert all(p["decoded"]==e[key] for key,p in lanes.items())
    return dict(edge=e,seam=a,left_gamma=l,right_gamma=r,tail_word=tail,ports=lanes)

def history(x,N,marked=False):
    """Replay the actual trajectory starting at original phase; keep both clocks."""
    if type(N) is not int or N<0:raise ValueError("finite horizon")
    v=rail(x);h=v["head"];phase=v["c"];start=h
    edges=[];actual=();S=RR=0;product=F(1);alpha=F(1);correction=F(0)
    for _ in range(N):
        e=marked_transition(h)["edge"] if marked else transition(h)
        actual+=e["left_labels"][phase:]
        S+=e["w"];RR+=e["r"];alpha*=e["lambda_"]
        correction=e["lambda_"]*correction+e["eta"]
        product*=1+F(2**e["r"]-1,e["u"]*3**e["L"])
        edges.append(e);h=e["h_next"];phase=e["c_next"]
    A=len(actual)
    assert S==A+v["c"]-phase
    V=sum(actual)
    assert V==A+RR
    reserve=A-RR;head_reserve=S-RR
    assert head_reserve-reserve==v["c"]-phase
    assert 21*S-34*RR-(55*A-34*V)==21*(v["c"]-phase)
    assert F(h+1,start+1)==F(3,2)**S*F(1,2**RR)*product
    assert h+1==alpha*(start+1)+correction
    target=rail(h)["u"]*2**(rail(h)["L"]-phase)*3**phase-1
    # Full legal path seam from original x to phase on final canonical rail.
    seam=verify_paths(x,actual,h,(1,)*phase)
    assert seam["end"]==target
    if marked:
        lanes={k:[e[k] for e in edges] for k in ("w","r","L","c_next","a_next")}
        lanes["delta_L"]=[e["L_next"]-e["L"] for e in edges]
        filtered={}
        for key,tape in lanes.items():
            if tape:
                v0=GC.apply(F(1,2),F(3,4),tape)
                assert GC.apply(F(-1,2),F(3,4),v0)==list(map(F,tape))
                filtered[key]=v0
        if edges:
            assert filtered["a_next"]==[u+v for u,v in zip(filtered["w"],filtered["delta_L"])]
            cumulative=GC.apply(1,F(1),lanes["delta_L"])
            assert cumulative==[e["L_next"]-edges[0]["L"] for e in edges]
    return dict(x=x,head=start,initial_phase=v["c"],edges=edges,final_head=h,
                final_phase=phase,S=S,R=RR,A=A,V=V,reserve=reserve,head_reserve=head_reserve,actual=actual,common=target,
                multiplier=alpha,carry=correction,carry_product=product,seam=seam)

def expansion_threshold(r):
    """Least L with strict normalized growth at a given admissible rank r."""
    w=1
    while 3**w<=2**(w+r):w+=1
    return w+nu(r)

def expanding_density(Rmax):
    if type(Rmax) is not int or Rmax<1:raise ValueError("finite rank cutoff")
    val=sum((F(1,2**(r+expansion_threshold(r)-1)) for r in range(1,Rmax+1)),F(0))
    return val,val+F(1,3*4**Rmax)

def head_descent_window(odd_max,cap):
    """Head-only strict descent via exact macro cospans; never reset initial source.
    Return certified exact hitting times; missing sources are censored."""
    if type(odd_max) is not int or type(cap) is not int or odd_max<1 or cap<1:raise ValueError("positive bound")
    powers={1:0};hits={};unresolved=[]
    for h in range(3,odd_max+1,2):
        if rail(h)["c"]:continue
        z=h
        for k in range(1,cap+1):
            e=transition(z);z=e["h_next"]
            if z<h and z in powers:
                r=history(h,k)
                A,b=r["A"],r["final_phase"]
                powers[h]=A+max(0,powers[z]-b)
                hits[h]=dict(k=k,z=z,A=A,b=b,w=r["S"])
                break
        if h not in powers:unresolved.append(h)
    return dict(powers=powers,hits=hits,unresolved=unresolved)

def fixed_candidates(Lmax):
    """Exact finite screen of all possible one-rail cycles through Lmax.
    Nonroot fixed heads require r<L, c'=nu(r), w=L-c'; solve linear
    integer equation, then independently validate the exact discharge.
    """
    if type(Lmax) is not int or Lmax<1:raise ValueError("finite bound")
    out=[1];searched=0
    for L in range(2,Lmax+1):
        for r in range(1,L):
            searched+=1;c=nu(r);w=L-c
            delta=2**(w+r)-3**w
            if delta<=0:continue
            u,rem=divmod(2**r-1,3**c*delta)
            if rem or u<1 or u%2==0 or u%3==0:continue
            h=u*2**L-1;e=transition(h)
            if e["r"]==r and e["h_next"]==h:out.append(h)
    return dict(Lmax=Lmax,pairs=searched,heads=out)

def carry_bound(t,m):
    """Exact distinct-discharge carry envelope, no probabilistic assumption."""
    if type(m) is not int or m<3 or m%2!=1:raise ValueError("odd floor >1")
    ys=[e["y"] for e in t["edges"]]
    if len(set(ys))!=len(ys) or any(y<m for y in ys):
        raise ValueError("distinct discharge values above original floor required")
    P=t["carry_product"];B=F(m+2*len(ys)-1,m-1)
    assert P**2<=B
    if t["head"]==m and t["final_head"]>=m:
        assert t["multiplier"]**2>=1/B
    return dict(product=P,square_bound=B,non_descent_gain_floor=1/B)
