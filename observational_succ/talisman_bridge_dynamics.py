"""Exact finite EHHS spectral motion and marked reversible report transport.

Gamma reference preparation and empirical fixed-source fibres are different
states. A changed cut is not a unitary acting on a fixed physical partition.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod, gcd

from observational_succ.talisman_carry_coherence import (
    scalar_spectrum, temporal_spectrum, split_smith_path, smith_schedule,
    chronological_pad, STATES, scalar_path)
from observational_succ.talisman_ehhs import cut, STAR, distribution, native_recharge
from observational_succ.talisman_entanglement import (
    nat_address, decode_address, odd_arrow, lag_one, silent_parameter)
from observational_succ.talisman_horizon_reconstruction import native_report_step
from observational_succ.talisman_riemann_zappa import native_atlas


def gap(g):
    if type(g) is not int or g < 1:
        raise ValueError("positive paid chronological gap")
    z = F(1, 3**g)
    p = ((1+z)/2, (1-z)/2)
    return dict(gap=g, bias=z, factors=p, purity=((1+z*z)/2)**2,
                modular_ratio=p[1]/p[0])


def gap_motion(g):
    """Two binary innovations; exact discrete heat/area law in rational form."""
    a, b = gap(g), gap(g+1)
    z = a["bias"]
    assert b["bias"] == z/3
    r = a["modular_ratio"]
    assert b["modular_ratio"] == (1+2*r)/(2+r)
    # Verify by independent one-step convolution on a binary carry.
    p = a["factors"]
    assert b["factors"] == ((2*p[0]+p[1])/3, (p[0]+2*p[1])/3)
    return dict(before=a, after=b, entropy2_log_argument=a["purity"]/b["purity"],
                modular_ratio_increment=b["modular_ratio"]-r)


def split_gap(a,b):
    """Insertion of an intermediate observed carry, not a new physical pair."""
    A,B,C = gap(a),gap(b),gap(a+b)
    assert C["bias"] == A["bias"]*B["bias"]
    u,v=A["bias"]**2,B["bias"]**2
    ratio=C["purity"]/(A["purity"]*B["purity"])
    assert ratio == (2*(1+u*v)/((1+u)*(1+v)))**2 and ratio>1
    return dict(first=A,second=B,old=C,entropy2_log_argument=ratio)


def cut_motion(ell,R,next_ell,S):
    """Full gap-factor ledger for changing observation cut / digit section.
    New stages are an explicitly prepared refinement, not raw samples.
    """
    A=temporal_spectrum(ell,R,enumerate_weights=False)
    B=temporal_spectrum(next_ell,S,enumerate_weights=False)
    old=Counter((k,g) for k,c in enumerate(A["coordinates"]) for g in c["gaps"])
    new=Counter((k,g) for k,c in enumerate(B["coordinates"]) for g in c["gaps"])
    removed=old-new; added=new-old
    logarg=prod((gap(g)["purity"]**n for (_,g),n in removed.items()),start=F(1))/prod(
        (gap(g)["purity"]**n for (_,g),n in added.items()),start=F(1))
    assert logarg==A["purity"]/B["purity"]
    return dict(before=A,after=B,removed=tuple(sorted(removed.items())),added=tuple(sorted(added.items())),
                entropy2_log_argument=logarg)


def report_motion(old,new,q,clocks,*,excluded=()):
    """Marked common-domain report TFD, exact lag-stratified collision current.
    Message is a declared finite oracle of the marked difference; never
    a claim that the observer can infer it from its projected report.
    """
    if type(q) is not int or q<1 or not old or old.keys()!=new.keys() or old.keys()!=clocks.keys():
        raise ValueError("same nonempty marked domain")
    marks=tuple(old); n=len(marks)
    if len(set(clocks.values()))!=n or any(type(t) is not int or t<0 for t in clocks.values()):
        raise ValueError("unique natural clocks")
    if any(type(a) is not int or not 0<=a<q for a in (*old.values(),*new.values())):
        raise ValueError("paid aperture")
    X=set(excluded)
    if not X <= {(a,b) for a in marks for b in marks if a!=b}:
        raise ValueError("unpaid excluded pair")
    A,B,J=Counter(old.values()),Counter(new.values()),Counter((old[m],new[m]) for m in marks)
    probs=lambda C:tuple(F(v,n) for _,v in sorted(C.items()))
    pa,pb,pj=map(probs,(A,B,J))
    P=lambda p:sum(w*w for w in p)
    PA,PB,PJ=map(P,(pa,pb,pj))
    pairs=[];lags=defaultdict(lambda:[0,0,0,0])
    # Full signed census, no filtered clocks dropped; last two cols excluded M,S.
    for a in marks:
        for b in marks:
            if a==b:continue
            x,y=int(old[a]==old[b]),int(new[a]==new[b])
            lag=abs(clocks[a]-clocks[b]);skip=(a,b) in X
            i=0 if y>x else 1 if x>y else None
            if i is not None:
                lags[lag][i]+=1
                if skip:lags[lag][i+2]+=1
            pairs.append((a,b,lag,x,y,y-x,skip))
    M=sum(z[0] for z in lags.values()); S=sum(z[1] for z in lags.values())
    ex=sum(z[2]-z[3] for z in lags.values())
    assert PA-PJ==F(S,n*n) and PB-PJ==F(M,n*n)
    assert PB-PA==F(M-S,n*n)
    # Forward reversible permutation as modular translation with message
    # alphabet compressed to distinct actual deltas. Return message to A.
    D=tuple(sorted({(new[m]-old[m])%q for m in marks}))
    index={d:i for i,d in enumerate(D)}
    rail=[]
    for m in marks:
        d=(new[m]-old[m])%q; j=index[d]
        assert (old[m]+D[j])%q==new[m] and (new[m]-D[j])%q==old[m]
        rail.append((m,clocks[m],old[m],new[m],new[m]-old[m],d,j))
    branches=defaultdict(set)
    for m in marks:branches[old[m]].add(new[m])
    # A -> B message, B -> A return. Initial/final report-register cuts
    # have rank |A|,|B|, intermediate joint has at most |A|*|D|.
    assert len(B)<=len(A)*len(D) and len(A)<=len(B)*len(D)
    # Sharp joint-factor bound: (old,delta) and (new,delta) biject
    # with (old,new). The returned message does not create fresh EPR.
    assert len(J)==len({(old[m],(new[m]-old[m])%q) for m in marks})
    return dict(n=n,modulus=q,old_counts=tuple(sorted(A.items())),new_counts=tuple(sorted(B.items())),
                joint=tuple(sorted(J.items())),old_weights=pa,new_weights=pb,joint_weights=pj,
                purities=(PA,PB,PJ),entropy2_log_argument=PA/PB,mergers=M,splits=S,
                signed_current=F(q*(M-S),n*n),excluded_current=F(q*ex,n*n),
                remaining_current=F(q*(M-S-ex),n*n),
                lag_counts=tuple((h,*v) for h,v in sorted(lags.items())),
                ordered_symmetry=all((b,a) in X for a,b in X),pairs=tuple(pairs),rail=tuple(rail),
                message_alphabet=D,quantum_moves=(len(D),len(D)),
                rank_trace=(len(A),len(J),len(J),len(B)),
                deterministic_projection=all(len(v)==1 for v in branches.values()),
                forward_conditional=tuple((F(v,n),F(A[a],v)) for (a,b),v in sorted(J.items())),
                reverse_conditional=tuple((F(v,n),F(B[b],v)) for (a,b),v in sorted(J.items())))


def time_dirichlet(motion,s=0,*,remaining=False):
    """New lag spectrum of a time update, not the parent aperture-shell RZ."""
    if type(s) is not int:raise ValueError("exact integer exponent")
    return F(motion["modulus"],motion["n"]**2)*sum(
        F(m-u-(e-v if remaining else 0),1)*F(h)**(-s)
        for h,m,u,e,v in motion["lag_counts"])


def geometry_motion(left,right,R,S,d0,d1,p0,p1):
    A=cut(left,right,R,d0,p0);B=cut(left,right,S,d1,p1)
    u=d0**A["flat_bonds"];v=d1**B["flat_bonds"]
    P0=sum(p*p for p in distribution(p0)); P1=sum(p*p for p in distribution(p1))
    ratio=F(v,u)*P0**int(A["bridge"])/P1**int(B["bridge"])
    assert ratio==A["purity"]/B["purity"]
    return dict(before=A,after=B,flat_ratio=F(v,u),bridge_ratio=P0**int(A["bridge"])/P1**int(B["bridge"]),
                entropy2_log_argument=ratio)


def rz_refinement(atlas):
    """Actual RZ aperture evolution, complete pair + excluded debt.
    Full bridge is disjoint cell-tagged (not mean entropy across cells).
    """
    C=atlas.B//atlas.L
    cells=[atlas.labels[i:i+atlas.L] for i in range(0,atlas.B,atlas.L)]
    out=[]
    for j in range(atlas.depth+1):
        q=2**j
        A=tuple(Counter(x%q for x in w) for w in cells)
        p=tuple(F(n,atlas.B) for c in A for _,n in sorted(c.items()))
        P=sum(w*w for w in p)
        # q * mean cell purity = q*C*P; excluded includes diagonals.
        debt=F(q,atlas.B*atlas.L)*sum(int(x%q==y%q) for w in cells for a,x in enumerate(w)
            for b,y in enumerate(w) if abs(a-b)<=atlas.H)
        assert q*C*P==atlas.charges[j]+debt
        out.append(dict(depth=j,modulus=q,weights=p,purity=P,cell_count=C,full_charge=q*C*P,
                        long_charge=atlas.charges[j],chronology_debt=debt,counts=tuple(tuple(sorted(c.items())) for c in A)))
    for a,b in zip(out,out[1:]):
        assert a["purity"]>=b["purity"] and b["full_charge"]>=a["full_charge"]
        assert b["full_charge"]-a["full_charge"]==atlas.signed[b["depth"]-1]+b["chronology_debt"]-a["chronology_debt"]
        b["entropy2_log_argument"]=a["purity"]/b["purity"]
        b["full_shell"]=b["full_charge"]-a["full_charge"]
        assert b["entropy2_log_argument"]==2*a["full_charge"]/(a["full_charge"]+b["full_shell"])
    return tuple(out)


def gamma_motion(m):
    """Original-zero Gamma, raw and certified completed charts (separate).
    Each native n->n+1 source row with full force and seam retained.
    """
    n=native_atlas(m);out={}
    for completed in (False,True):
        label="completed" if completed else "raw"
        S=native_report_step(n,completed=completed);cells=[]
        for t in S:
            T=t["transport"];old={m:a for m,a,b,d in T["update"]};new={m:b for m,a,b,d in T["update"]}
            clocks={r["mark"]:r["left"].clock for r in t["carries"]}
            D=report_motion(old,new,T["modulus"],clocks,excluded=T["excluded"])
            assert D["purities"]==T["purities"] and D["signed_current"]==T["complete_current"]
            assert D["remaining_current"]==T["remaining_current"] and D["excluded_current"]==T["excluded_current"]
            for row in t["carries"]:
                mark=row["mark"]
                k=row["completed_carry"] if completed else row["carry"]
                # Predict from the actual force/quotient carry, not a fitted delta.
                assert (16*old[mark]+k)%T["modulus"]==new[mark]
            cells.append(dict(motion=D,source=t))
        out[label]=dict(cells=tuple(cells),refinement=rz_refinement(n.real if completed else n.raw))
    return dict(atlas=n,charts=out)


def pp_motion(x,turns,depth):
    """Authentic lag-one PP report change at ternary carry aperture.
    Carry-only view; original odd states, corrections and stopped boundary intact.
    """
    if type(depth) is not int or depth<1:raise ValueError("positive depth")
    t=native_recharge(x,turns);q=3**depth;old={};new={};clocks={};rows=[]
    for e in t["tape"]["edges"]:
        i,a,b,X,Y=e[:5];m=nat_address((15,x,i,depth))
        u,v=e[5:7]
        assert (3*a+1)//2**u==X and (3*b+1)//2**v==Y
        assert odd_arrow(a)==(u,X) and odd_arrow(b)==(v,Y)
        assert 2**min(u,v)*(X-Y)==3*(a-b)+e[7]
        A=scalar_path(a%q,b%q,depth);B=scalar_path(X%q,Y%q,depth)
        # Include the true-merger edge in the report; never in correction capacity.
        old[m]=STATES.index(A[1][-1]);new[m]=STATES.index(B[1][-1]);clocks[m]=i
        rows.append(dict(mark=m,edge=e,old_path=A,new_path=B,old_winding=(a//q,b//q),new_winding=(X//q,Y//q)))
    D=report_motion(old,new,4,clocks) if rows else None
    return dict(source=t,rows=tuple(rows),motion=D,depth=depth)


def inverse_pp(terminal,letters):
    if type(terminal) is not int or terminal<1 or terminal%2!=1:raise ValueError("positive odd terminal")
    y=terminal;states=[y]
    for a in reversed(tuple(letters)):
        if type(a) is not int or a<1:raise ValueError("positive valuation")
        n=(2**a*y-1)
        if n%3:raise ValueError("unpaid inverse congruence")
        x=n//3
        if x<1 or x%2!=1 or odd_arrow(x)!=(a,y):raise ValueError("invalid inverse branch")
        states.append(x);y=x
    return tuple(reversed(states))


def virtual_shadow(x,n,d,h=1):
    """Finite observation equality at BOTH 2^d and 3^d and same odd letters,
    yet different exact integers. No claim about the infinite future.
    """
    if any(type(v) is not int for v in (n,d,h)) or n<0 or d<1 or h<1:raise ValueError("paid natural window")
    T=lag_one(x,n);a=T["letters"][:n];A=sum(a)
    y=x+2**(A+d+1)*3**d*h
    orig=[x];shadow=[y];trace=[];paid=0
    for i in range(n+1):
        u,v=orig[-1],shadow[-1]
        assert v-u==3**i*2**(A-paid+d+1)*3**d*h
        assert u!=v and u%2**d==v%2**d and u%3**d==v%3**d
        trace.append(dict(mark=nat_address((16,x,n,d,h,i)),clock=i,original=u,shadow=v,
                          reports=(u%2**d,u%3**d),difference=v-u))
        if i<n:
            a0,u1=odd_arrow(u);a1,v1=odd_arrow(v)
            assert a0==a1==a[i];paid+=a0;orig.append(u1);shadow.append(v1)
    assert inverse_pp(orig[-1],a)==tuple(orig) and inverse_pp(shadow[-1],a)==tuple(shadow)
    return dict(source_tape=T,letters=a,original=tuple(orig),shadow=tuple(shadow),trace=tuple(trace),
                terminal_equal=False,moduli=(2**d,3**d))


def projection_counterexample(d):
    """Same one-step bipolar residue + same valuation, different next residue."""
    if type(d) is not int or d<3:raise ValueError("depth >=3")
    x=1;y=1+2**d*3**d
    a,X=odd_arrow(x);b,Y=odd_arrow(y)
    assert a==b==2 and x%2**d==y%2**d and x%3**d==y%3**d
    assert X%2**d!=Y%2**d
    return (x,y,a,X,Y,d)


def gamma_birth_flow(ell,*,include_rows=False):
    """One common finest coherent reference, all earlier birth sections.
    Independent uniform logical secret + authenticated Gamma character pad.
    No stochastic sample of original raw source is substituted.
    """
    from observational_succ.talisman_perfect_bridge import eisenstein_deck
    from observational_succ.talisman_carry_coherence import transition, bits
    if type(ell) is not int or ell<1:raise ValueError("positive birth level")
    P=chronological_pad(ell);D=eisenstein_deck(ell);schedule=smith_schedule(ell)
    earlier=tuple(chronological_pad(i) for i in range(ell+1))
    bychar=tuple({r["character"]:r for r in p["rows"]} for p in earlier)
    # On the finest paid pad, recover every parent character and prefix phase.
    for r in P["rows"]:
        phase=F(0)
        for i,b in enumerate(r["history"]):
            phase=(phase+b["phase"])%1
            prefix=bychar[i+1][b["child"]]
            assert prefix["digits"]==r["digits"][:i+1] and prefix["phase"]==phase
        assert phase==r["phase"]
    counts=[Counter() for _ in schedule];flows=[Counter() for _ in schedule];rows=[]
    for i,s in enumerate(D.elements()):
        for p in P["rows"]:
            t=p["pad"];h=split_smith_path(ell,s,t)
            for j,r in enumerate(h):
                counts[j][r["outgoing"]]+=1
                flows[j][r["incoming"],r["outgoing"]]+=1
            if include_rows:rows.append(dict(mark=nat_address((17,ell,i,p["character"])),secret=s,pad=t,
                     pad_mark=p["mark"],source_phase=p["phase"],inverse_phase=(-p["phase"])%1,history=h))
    n=D.size**2;T=transition();clock=[]
    for j,(k,a) in enumerate(schedule):
        c=counts[j];f=flows[j];prior=Counter()
        for (u,v),z in f.items():prior[u]+=z
        g=gap(a+1);p=g["factors"]
        assert tuple(F(c[x],n) for x in STATES)==tuple(prod(p[b] for b in bits(x)) for x in STATES)
        for u,z in prior.items():
            assert tuple(F(f[u,v],z) for v in STATES)==T[STATES.index(u)]
        clock.append(dict(layer=j,coordinate=k,gap=a+1,source_mark=P["births"][j].source_mark,
                          raw_clock=P["births"][j].end,counts=tuple(sorted(c.items())),
                          transition_counts=tuple(sorted(f.items())),purity=g["purity"]))
    return dict(level=ell,pad=P,steps=tuple(clock),support=n,rows=tuple(rows))



def valuation_aperture(x,n,d,*,enumerate_limit=256):
    """Exact fibre size after a whole valuation word, initial bipolar residues.
    Holds for any finite word actually realized by a positive odd seed.
    Representatives use a nonnegative CRT shift, with no selected future.
    """
    if any(type(v) is not int for v in (n,d,enumerate_limit)) or n<0 or d<1 or enumerate_limit<0:
        raise ValueError("natural word and aperture")
    t=lag_one(x,n);a=t["letters"][:n];A=sum(a);y=t["states"][n]
    step=2**max(A+1,d)*3**d
    endpoint_step=3**n*(step//2**A)
    capacity=2**min(A,d-1)
    assert 2**d//gcd(2**d,endpoint_step)==capacity
    # Check all representatives if small, explicit extremes/middle otherwise.
    indices=range(capacity) if capacity<=enumerate_limit else sorted({0,1,capacity//2,capacity-1})
    rows=[]
    for h in indices:
        z=x+step*h;u=z
        for b in a:
            c,u=odd_arrow(u)
            assert c==b
        assert u==y+endpoint_step*h and (z%2**d,z%3**d)==(x%2**d,x%3**d)
        assert u%3**d==y%3**d and inverse_pp(u,a)[0]==z
        rows.append(dict(mark=nat_address((18,x,n,d,h)),h=h,seed=z,terminal=u,
                         report=(u%2**d,u%3**d)))
    assert len({r["report"] for r in rows})==len(rows)
    return dict(source_tape=t,letters=a,valuation_sum=A,depth=d,seed_step=step,endpoint_step=endpoint_step,
                possible_endpoint_residues=capacity,necessary_side_bits=min(A,d-1),
                representatives=tuple(rows),enumeration_complete=len(rows)==capacity)
