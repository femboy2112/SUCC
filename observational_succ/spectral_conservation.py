"""CS: exact fixed-origin Hurwitz moment currents and bipolar recharge.

All real energies are rational and distinct from non-Archimedean rank.
No universal Collatz, physical heat, or selected-source asymptotic claim.
"""
from fractions import Fraction as Q
from math import comb, isqrt
from observational_succ.spectral_identity import potential, moment, pair_moments
from observational_succ.talisman_existential import convolution
from observational_succ.ascensio_observers import gamma
from observational_succ.talisman_entanglement import lag_one, vp
from observational_succ.talisman_riemann_zappa import first_split, shell_weight
from observational_succ.cucc import actual_step, actual_word


def valuation(q, p):
    q=Q(q)
    if not q or p not in (2,3):
        raise ValueError("nonzero rational / native prime")
    return vp(q.numerator,p)-vp(q.denominator,p)


def moment_pulse(x,i,K,d=2,*,journal=True):
    """Paid marked state and clock. Cleared integer pulse then exact
    rational normalized moment difference. Degree one is clock-only.
    """
    if any(type(v) is not int for v in (x,i,K,d)) or i<0 or K<i or d<1 or (i==0 and K!=0):
        raise ValueError("lawful clock and positive degree required")
    a,y=actual_step(x)
    scale=2**K
    u,v=3*scale*x,2**(K+a)*y
    assert v-u==scale
    integer=scale**d*sum(comb(d,j)*(3*x)**j for j in range(d))
    assert integer==v**d-u**d
    rail=((v,1),(u,-1))
    assert moment(rail,d)==integer
    value=Q(integer,3**(d*(i+1)))
    assert (valuation(value,2),valuation(value,3))==(d*K,-d*(i+1))
    square=None
    if journal and d==2:
        additive=((v,1),(u,1))
        folded,raw=convolution(rail,additive)
        assert folded==((2*u,-1),(2*v,1))
        assert sum(w*n*n for n,w in folded)/4==integer
        square=dict(signed=rail,companion=additive,folded=folded,journal=raw)
    U,V=Q(scale*x,3**i),Q(2**(K+a)*y,3**(i+1))
    assert V**d-U**d==value
    return dict(x=x,y=y,degree=d,clock=i,K=K,a=a,scale=scale,common=(u,v),
                rail=rail,integer=integer,value=value,normalized=(U,V),square_journal=square)


def decode_pulse(value,d=2):
    """Blind from an exact positive degree-d pulse (declared domain).
    Recovered local clocks and state are not certification of an origin.
    """
    value=Q(value)
    if type(d) is not int or d<1 or value<=0:
        raise ValueError("positive exact pulse and degree")
    b,t=valuation(value,2),valuation(value,3)
    if b<0 or b%d or t>=0 or t%d:
        raise ValueError("invalid clock valuation")
    K,i=b//d,-t//d-1
    if K<i or (i==0 and K!=0):
        raise ValueError("invalid clock pair")
    p=value*3**(d*(i+1))/2**(d*K)
    if p.denominator!=1:
        raise ValueError("nonintegral local coefficient")
    p=int(p)
    if d==1:
        if p!=1:raise ValueError("wrong first-moment coefficient")
        return dict(clock=i,K=K,x=None,coefficient=p)
    if d==2:
        x,r=divmod(p-1,6)
        if r or x<1 or x%2!=1:
            raise ValueError("not an odd source coefficient")
    else:
        def f(x):return (3*x+1)**d-(3*x)**d
        lo,hi=1,1
        while f(hi)<p:hi*=2
        while lo<hi:
            m=(lo+hi)//2
            if f(m)<p:lo=m+1
            else:hi=m
        x=lo
        if f(x)!=p or x%2!=1:
            raise ValueError("not an odd source coefficient")
    row=moment_pulse(x,i,K,d,journal=False)
    if row["value"]!=value:raise ValueError("invalid pulse")
    return dict(clock=i,K=K,x=x,coefficient=p,a=row["a"],y=row["y"])


def interval_stamp(values,d):
    """Exact consecutive interval only; verify pulse clocks/support.
    Endpoint stamps follow from unique min valuations. Does not certify
    chronology unless each adjacent decoded state/branch matches.
    """
    values=tuple(map(Q,values))
    if not values:raise ValueError("nonempty pulse interval")
    D=tuple(decode_pulse(v,d) for v in values)
    for a,b in zip(D,D[1:]):
        if b["clock"]!=a["clock"]+1 or b["K"]<=a["K"]:
            raise ValueError("nonconsecutive clock interval")
        if d>1 and (a["y"]!=b["x"] or a["K"]+a["a"]!=b["K"]):
            raise ValueError("nonlawful adjacent state")
    s=sum(values,Q(0));i=D[0]["clock"];j=D[-1]["clock"]+1;K=D[0]["K"]
    assert valuation(s,2)==d*K and valuation(s,3)==-d*j
    return dict(start=i,stop=j,start_K=K,aggregate=s,decoded=D,
                valuations=(valuation(s,2),valuation(s,3)))


def endpoint_square(source,aggregate):
    """From paid exact source and exact complete square aggregate.
    Verify actual finite replay. No certificate for arbitrary rational."""
    actual_step(source)
    aggregate=Q(aggregate)
    if aggregate<=0 or valuation(aggregate,2)!=0 or valuation(aggregate,3)>=0 or valuation(aggregate,3)%2:
        raise ValueError("not a complete positive square aggregate")
    n=-valuation(aggregate,3)//2
    S=source**2+aggregate
    p,q=isqrt(S.numerator),isqrt(S.denominator)
    if p*p!=S.numerator or q*q!=S.denominator:raise ValueError("nonsquare endpoint")
    X=Q(p,q);K=valuation(X,2)
    if K<n:raise ValueError("insufficient binary clock")
    y=X*3**n/2**K
    if y.denominator!=1 or y<1 or int(y)%2!=1:raise ValueError("invalid terminal")
    # Replay is not free. Caller controls the explicitly supplied finite horizon.
    w,z=actual_word(source,n)
    if z!=y or sum(w)!=K:raise ValueError("forged aggregate")
    return dict(source=source,terminal=int(y),clock=n,K=K,word=w,normalized=X,aggregate=aggregate)


def potential_shells(x,y,depth):
    """Odd-source chart identity, including signed and variation lanes.
    Ternary factor retained; diagonal is actual equality only."""
    actual_step(x);actual_step(y)
    if type(depth) is not int or depth<1:raise ValueError("positive aperture")
    d,e=pair_moments(x,y);M=2**depth
    c=first_split(potential(x)%M,potential(y)%M,depth)
    s=first_split(x%(2*M),y%(2*M),depth+1)
    assert s==c+1
    z=tuple(shell_weight(c,j,depth) for j in range(1,depth+1))
    src=tuple(shell_weight(s,j+1,depth+1) for j in range(1,depth+1))
    assert src==tuple(2*v for v in z)
    v2=v3=None
    if d:
        assert valuation(e,2)==valuation(d,2)-1
        assert valuation(e,3)==valuation(d,3)+valuation(x+y+1,3)
        v2=(valuation(d,2),valuation(e,2))
        v3=(valuation(d,3),valuation(e,3),valuation(x+y+1,3))
    return dict(x=x,y=y,difference=d,relative=e,odd_factor=x+y+1,
                cuts=(s,c),source_shells=src,potential_shells=z,variation=tuple(map(abs,z)),
                binary=v2,ternary=v3,actual_merger=(d==0))


def run_forecast(a,u):
    """Nonmerged lag-one horizon with current letter known.
    Exact remaining run length and exact lower next letter or strict bound."""
    if type(a) is not int or type(u) is not int or a<1 or u<1:
        raise ValueError("positive nonmerged valuation and clock")
    q,r=divmod(u,a)
    if r:
        return dict(length=q+1,next_exact=r,next_min=r)
    return dict(length=q,next_exact=None,next_min=a+1)


def run_receipts(tape):
    """All native recharge edges, including censored ends.
    Cap validation to the actual recorded forward tape, not fabricated output.
    """
    rows=[];letters=tape["letters"];xs=tape["states"]
    for i,x in enumerate(xs[:-1]):
        y=xs[i+1]
        if x==y:
            rows.append(dict(clock=i,actual_merger=True))
            continue
        a=letters[i];u=valuation(x-y,2);F=run_forecast(a,u);L=F["length"]
        stop=min(i+L,len(letters))
        assert all(v==a for v in letters[i:stop])
        complete=i+L<len(letters)
        if complete:
            nxt=letters[i+L]
            assert nxt!=a and nxt>=F["next_min"]
            if F["next_exact"] is not None:assert nxt==F["next_exact"]
            assert u==(L-1)*a+min(a,nxt)
        else:nxt=None
        rows.append(dict(clock=i,x=x,y=y,letter=a,horizon=u,forecast=F,
                         complete=complete,observed_next=nxt))
    for edge in tape["edges"]:
        if not edge[9]:continue
        i=edge[0];a,b=edge[5:7];r=edge[14]
        assert (r==0 if a==b else r==rows[i+1]["horizon"])
    return tuple(rows)


def conservation_tape(source,turns,degrees=(1,2)):
    """Native exact finite tape with full signed Gamma/PP carry."""
    if type(turns) is not int or turns<1:raise ValueError("positive horizon")
    T=lag_one(source,turns-1);xs=T["states"];rows=[]
    K=0;excess=[];spectra={d:[] for d in degrees}
    if 2 not in spectra:raise ValueError("square degree required")
    for i,(x,y,a) in enumerate(zip(xs,xs[1:],T["letters"])):
        P=tuple(moment_pulse(x,i,K,d) for d in degrees)
        for r in P:
            assert r["y"]==y and r["a"]==a
            D=decode_pulse(r["value"],r["degree"])
            assert D["clock"]==i and D["K"]==K and (r["degree"]==1 or D["x"]==x)
            spectra[r["degree"]].append(r)
        rho=Q(2**K,3**i)
        sq=next(r for r in P if r["degree"]==2)
        # Restore the exact quadratic observable from Hurwitz minus its linear moment.
        assert sq["normalized"][0]**2==rho*rho*(2*potential(x)-x)
        heat=sq["value"]-Q(7,9)*rho*rho
        assert heat==Q(2,3)*rho*rho*(x-1)>=0
        excess.append(heat)
        assert (heat==0)==(x==1)
        rows.append(dict(clock=i,K=K,pulses=P,vacuum_subtraction=Q(7,9)*rho*rho,
                         excess=heat,hurwitz=potential(x),shells=potential_shells(x,y,8)))
        K+=a
    lanes=[]
    for d,rs in spectra.items():
        impulses=tuple(r["integer"] for r in rs)
        numerators=gamma(impulses,1,3**d)
        assert gamma(numerators,-1,3**d)==impulses
        sums=tuple(Q(v,3**(d*(i+1))) for i,v in enumerate(numerators))
        acc=Q(0)
        for r,s in zip(rs,sums):
            acc+=r["value"];assert acc==s
        assert sums[-1]==Q(2**K*xs[-1],3**turns)**d-source**d
        I=interval_stamp(tuple(r["value"] for r in rs),d)
        lanes.append(dict(degree=d,rate=3**d,impulses=impulses,numerators=numerators,
                          prefix_sums=sums,stamp=I))
    sq=next(v for v in lanes if v["degree"]==2)
    inv=endpoint_square(source,sq["prefix_sums"][-1]);assert inv["terminal"]==xs[-1]
    # Fixed-origin valuation identity for every paid prefix, with actual
    # residual source energy (not a positive real recharge bound).
    anchor=[]
    for i,value in enumerate(sq["prefix_sums"],1):
        residual=source**2+value
        rank=valuation(residual,2)
        assert rank==2*sum(T["letters"][:i])
        anchor.append(dict(clock=i,aggregate=value,residual=residual,dyadic_rank=rank))
    N=T["nonmerge"];budget=None
    if xs[0]!=xs[1]:
        u0=valuation(xs[0]-xs[1],2);uN=valuation(xs[N]-xs[N+1],2)
        agg=sq["prefix_sums"][N-1] if N else Q(0)
        k=valuation(source**2+agg,2)//2
        assert T["recharge"]+T["downward"]+u0-uN==k
        budget=dict(nonmerge=N,recharge=T["recharge"],downward=T["downward"],
                    u0=u0,uN=uN,aggregate=agg,clock_rank=k)
    return dict(native=T,rows=rows,lanes=lanes,endpoint=inv,vacuum_excess=tuple(excess),
                excess_total=sum(excess,Q(0)),run_forecasts=run_receipts(T),
                origin_anchor=tuple(anchor),recharge_budget=budget)


def pulse_horizon(left,right,depth):
    """J*0 normalized pulse pair at dyadic aperture; denominators are odd.
    Preserve original rationals, lifted residues and signed shells."""
    l,r=Q(left),Q(right)
    if type(depth) is not int or depth<1:raise ValueError("positive depth")
    M=2**depth
    if l.denominator%2==0 or r.denominator%2==0:raise ValueError("odd-denominator phases")
    x=l.numerator*pow(l.denominator,-1,M)%M
    y=r.numerator*pow(r.denominator,-1,M)%M
    c=first_split(x,y,depth)
    if l!=r:assert c==min(valuation(l-r,2)+1,depth+1)
    z=tuple(shell_weight(c,j,depth) for j in range(1,depth+1))
    return dict(values=(l,r),residues=(x,y),cut=c,signed=z,variation=tuple(map(abs,z)))


def occupation_cap(receipt):
    """Exact rational ninth-power cap on a distinct nonroot prefix.
    Reject repeats or inclusion of root in the pre-turn list, not target.
    """
    T=receipt["native"];xs=T["states"][:-1];N=len(xs);source=xs[0]
    if len(set(xs))!=N or min(xs)<=1:
        return dict(status="outside distinct nonroot domain")
    sorted_tail=tuple(sorted(xs[1:]))
    assert all(x%6 in (1,5) and x>=3*k for k,x in enumerate(sorted_tail,1))
    # (1+1/(9k))^9 <= k/(k-1), k>=2, by Bernoulli on 1-1/(9k).
    C=(Q(source)+Q(1,3))*Q(10,9)
    bound9=C**9*max(1,N-1)
    X=receipt["endpoint"]["normalized"]
    assert X**9<=bound9
    assert receipt["excess_total"]**9<=bound9**2
    return dict(status="certified",turns=N,source=source,sorted_tail=sorted_tail,
                constant=C,bound9=bound9,normalized9=X**9,
                excess9=receipt["excess_total"]**9)
