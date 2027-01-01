"""Exact fixed-origin pressure transport. Raw clocks continue at 1.

All limits in the escape interpretation are conditional on nonrepeat.
No selection of valuation words in an actual trajectory is permitted.
"""
from fractions import Fraction as F
from math import comb
from collections import defaultdict
from observational_succ.talisman_causal_intertextion import native_tape
from observational_succ.talisman_causal_machine import (
    gamma_word, decode_gamma, cylinder, check_word, machine, block_zappa,
)
from observational_succ.talisman_primitive_compensation import edge, odd_arrow

FORMS = ("A", "V", "D+", "D-", "S")

def harmonic_cap(m=0):
    """AC-03, independently evaluated rational shell-tail bound."""
    if type(m) is not int or m < 0:
        raise ValueError("nonnegative shell group")
    b,a,t,c,s=F(1024,1125),F(27,32),F(1,32),F(27,256),F(31,16)
    return (5*b**m/(1-b)+F(10,3)*a**m/(1-a)+s*c**m/(3*(1-c))
            +s*t**m/(1-t)+3*s*t**m*(F(m)/(1-t)+t/(1-t)**2))

def low_fraction(m):
    if type(m) is not int or m<0:
        raise ValueError("nonnegative shell group")
    return F(sum(comb(5*m,h) for h in range(3*m,5*m+1)),2**(5*m))

def vp(q,p):
    q=abs(F(q))
    if not q: raise ValueError("zero valuation")
    def v(n):
        k=0
        while n%p==0: n//=p; k+=1
        return k
    return v(q.numerator)-v(q.denominator)

def pressure_tape(seed,n,m=7,p=1):
    T=native_tape(seed,n,m,p)
    # Last target's admittance needs an explicit extra native edge.
    extra=edge(T["target"],n)
    Q=F(1);W=F(seed);states=[];rows=[]
    for i,r in enumerate(T["rows"]):
        x,y,a=r["x"],r["y"],r["a"];P,H,C=r["gamma"]
        Y=F(1,r["raw"]["pair_max"])
        step=Q/3;R=F(P,H);V=R*y
        assert W==Q*x and V==W+step==seed+F(C,H)
        assert r["source"]["raw"]/3**i==F(p,m)*W
        assert r["target"]["raw"]/3**(i+1)==F(p,m)*V
        assert R==Q*F(2**a,3)
        plus=R*(y+1)-Q*(x+1);minus=R*(y-1)-Q*(x-1)
        assert plus==step*(2**a-2) and minus==step*(4-2**a)
        assert F(1,x)<=Y<=F(12,x)
        states.append(dict(i=i,x=x,Q=Q,W=W,Y=Y,p=step,
                           P=Q*3**i,H=3**i))
        rows.append(dict(mark=r["mark"],form=r["chirality"]["form"],
                         a=a,p=step,plus=plus,minus=minus,
                         delta_Q=R-Q,twist=F(p,m)*step))
        Q,W=R,V
    states.append(dict(i=n,x=T["target"],Q=Q,W=W,Y=F(1,extra["pair_max"]),
                       p=Q/3,P=Q*3**n,H=3**n))
    L=W-seed;mass=sum(r["p"] for r in rows)
    assert L==mass
    sector_mass={s:sum((r["p"] for r in rows if r["form"]==s),F(0)) for s in FORMS}
    sector_charge={s:sum((r["p"]*(3-2**r["a"]) for r in rows if r["form"]==s),F(0)) for s in FORMS}
    assert sum(sector_charge.values())==1-Q
    assert sum(r["plus"] for r in rows)==L+Q-1
    assert sum(abs(r["delta_Q"]) for r in rows)==2*sector_mass["A"]+Q-1
    distinct=len({z["x"] for z in states[:-1]})==n
    K=harmonic_cap()
    if distinct:
        h=sum(F(1,z["x"]) for z in states[:-1])
        assert h<=K and W<seed*2**40
        for z in states[:-1]:
            assert F(seed,12)*z["Y"]<=z["Q"]<seed*2**40*z["Y"]
        min_state=min(z["x"] for z in states[:-1])
        M=(min_state.bit_length()-1)//5
        assert h<=harmonic_cap(M)
    return dict(native=T,lookahead=extra,states=tuple(states),rows=tuple(rows),
                length=L,sector_mass=sector_mass,sector_charge=sector_charge,
                distinct_sources=distinct,gain=W/seed,cap=K)

def chord(T,i,j):
    S=T["states"]
    if not 0<=i<j<len(S): raise ValueError("forward distinct clocks")
    a,b=S[i],S[j];D=b["W"]-a["W"]
    G=gamma_word(r["a"] for r in T["rows"][i:j])
    assert D==a["Q"]*F(G["C"],G["H"])
    t,u=vp(D,2),vp(D,3)
    assert t==vp(a["Q"],2) and u==-j
    assert D*F(2)**(-t)*F(3)**(-u)==G["C"]
    assert D>=a["Q"]*(1-F(2,3)**(j-i))
    assert decode_gamma(j-i,G["A"],G["C"])==G["word"]
    return dict(clocks=(i,j),real=D,dyadic=F(2)**(-t),ternary=F(3)**(-u),
                signed_turn=F(T["native"]["p"],T["native"]["m"])*D,gamma=G)

def geodesic_quadrature(T):
    S=T["states"];n=len(S)-1;L=T["length"]
    left=F(0);correction=F(0);diagonal=F(0)
    for i in range(n):
        p=S[i]["p"];diagonal+=p**3/3
        for j in range(i+1,n):
            q=S[j]["p"];D=chord(T,i,j)["real"]
            left+=2*p*q*D
            correction+=p*q*(q-p)
    exact=left+correction+diagonal
    assert exact==L**3/3
    return dict(left=left,correction=correction,diagonal=diagonal,
                exact=exact,integral=L**3/3)

def pressure_zappa(seed,n,M,m=7,p=1):
    T=pressure_tape(seed,n,m,p);S=T["states"]
    B=block_zappa(machine(seed,n),M);events=[]
    # signed lags remain in row; aggregate by lag and roof lane.
    spectra={}
    indices={mark:i for i,mark in enumerate(B["native"]["marks"])}
    for E in B["events"]:
        R=E["pair"];h=E["raw_lag"];g=E["block_lag"]
        # index lookup from inherited address, never relabel the pair
        i,j=map(indices.__getitem__,R["marks"])
        assert j-i==h
        a,b=S[i],S[j];c,d=S[i+1],S[j+1]
        D=b["W"]-a["W"];V=d["W"]-c["W"]
        assert V-D==b["p"]-a["p"]
        oldch=chord(T,min(i,j),max(i,j))
        newch=chord(T,min(i,j)+1,max(i,j)+1)
        assert abs(D)==oldch["real"] and abs(V)==newch["real"]
        weights={"pressure":(a["p"]*b["p"],c["p"]*d["p"]),
                 "admittance":(a["Y"]*b["Y"],c["Y"]*d["Y"]),
                 "chord":(a["p"]*b["p"]*abs(D),c["p"]*d["p"]*abs(V))}
        terms={}
        for label,(u,v) in weights.items():
            current=tuple(u*z for z in R["current"])
            transport=tuple((v-u)*z for z in R["new"])
            total=tuple(v*y-u*x for x,y in zip(R["old"],R["new"]))
            assert total==tuple(x+y for x,y in zip(current,transport))
            terms[label]=dict(u=u,v=v,current=current,transport=transport,total=total)
            for k in (0,1,2):
                key=(label,k)
                if key not in spectra:
                    spectra[key]=defaultdict(lambda:[[F(0)]*3 for _ in range(3)])
                lanes=spectra[key]
                buckets=[("all",abs(h)),(E["kind"],abs(h)),("lag:"+str(h),abs(h))]
                if R["excluded"]:buckets += [("excluded",abs(h)),(E["kind"]+"_excluded",abs(h))]
                if g:buckets += [("coarse",abs(g))]
                for name,den in buckets:
                    for l,arr in enumerate((current,transport,total)):
                        for z,val in enumerate(arr):lanes[name][l][z]+=val/den**k
                if g:
                    for l,arr in enumerate((current,transport,total)):
                        for z,val in enumerate(arr):
                            lanes["coarse_debt"][l][z]+=val*(F(1,abs(h)**k)-F(1,abs(g)**k))
        events.append(dict(native=E,clocks=(i,j),orientation=1 if h>0 else -1,
                           signed_chord=(D,V),old_chord=oldch,new_chord=newch,terms=terms))
    for lanes in spectra.values():
        for l in range(3):
            for z in range(3):
                assert lanes["all"][l][z]==lanes["within"][l][z]+lanes["cross"][l][z]
                assert lanes["all"][l][z]==lanes["within"][l][z]+lanes["coarse"][l][z]+lanes["coarse_debt"][l][z]
                assert lanes["excluded"][l][z]==lanes["within_excluded"][l][z]+lanes["cross_excluded"][l][z]
    return dict(pressure=T,native=B,events=tuple(events),
                spectra=tuple((k,dict(v)) for k,v in sorted(spectra.items())),
                quadrature=geodesic_quadrature(T),
                diagonal=tuple(dict(clock=i,mark=B["native"]["marks"][i],
                                    old=(1,1,1),new=(1,1,1),current=(0,0,0),
                                    pressure=(z["p"]**2,S[i+1]["p"]**2),
                                    admittance=(z["Y"]**2,S[i+1]["Y"]**2),
                                    chord=(F(0),F(0)),interval=z["p"]**3/3)
                               for i,z in enumerate(S[:-1])))

def sparse_language(n):
    """Every finite prefix realized; nested origin representatives diverge.
    This is a moving-origin control, not an escaping Collatz orbit.
    """
    if type(n) is not int or n<1: raise ValueError("positive length")
    w=[];r=1;y=1;out=[]
    for k in range(1,n+1):
        marker=k&(k-1)==0
        a=(3 if odd_arrow(y)[0]==2 else 2) if marker else 1
        w.append(a);G=gamma_word(w);c=cylinder(G)
        new=c["residue"];xs=check_word(new,w)
        assert new>=r and (not marker or new>r)
        r,y=new,xs[-1];Q=F(G["P"],G["H"])
        assert Q<=4*k*k*F(2,3)**k
        out.append(dict(k=k,marker=marker,origin=r,target=y,cylinder=c,
                        Q=Q,gamma=G))
    return tuple(out)
