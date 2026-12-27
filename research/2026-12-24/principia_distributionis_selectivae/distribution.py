"""Protected prime arrivals and native selected Gamma lag distribution.
All bounds and tests exact rational; Gaussian split/inert clock is not a randomizer.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from math import ceil, floor, isqrt, prod
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("distribution_embedding",HERE.parent/"principia_embeddingis_selectivae/embedding.py")
E=importlib.util.module_from_spec(sp);sp.loader.exec_module(E)
DG,V,C,B=E.DG,E.V,E.C,E.B

@lru_cache(None)
def order(p):
    # p is a prime in a DG packet. Independently certify exact order by factoring p−1.
    if p<=2 or p not in DG.primes_to(p):raise ValueError("odd prime required")
    d=p-1;n=d;f=[]
    for q in DG.primes_to(isqrt(n)):
        if n%q==0:
            f.append(q)
            while n%q==0:n//=q
    if n>1:f.append(n)
    for q in f:
        while d%q==0 and pow(B,d//q,p)==1:d//=q
    assert pow(B,d,p)==1 and all(d%q or pow(B,d//q,p)!=1 for q in f)
    return d

def birth_residue(z):
    p=z["p"]
    rho=pow(4,-1,p) if p%4==1 else -pow(8,-1,p)%p
    assert rho==z["residue"]
    return rho

def gaussian_disk(R,center=(0,0)):
    """All Gaussian prime integer points in a closed disk (integer radius)."""
    if type(R)!=int or R<0:raise ValueError("nonnegative integer radius")
    x,y=map(Q,center)
    lim=ceil(max(abs(x),abs(y)))+R
    ps=set(DG.primes_to(2*lim*lim))
    out=[]
    for a in range(ceil(x-R),floor(x+R)+1):
        for b in range(ceil(y-R),floor(y+R)+1):
            if (a-x)**2+(b-y)**2>R*R:continue
            if a and b:
                n=a*a+b*b
                if n in ps:out.append((a,b,n,"ramified" if n==2 else "split"))
            else:
                n=abs(a or b)
                if n in ps and n%4==3:out.append((a,b,n,"inert"))
    return out

def gaussian_births(J,r=0):
    """Exact split norm- and inert radius-annulus lift of protected packet."""
    packet=DG.prime_packet(J,r)
    pts=[]
    for z in packet:
        p=z["p"];birth_residue(z)
        if p%4==1:
            pairs=[(a,b) for a in range(-isqrt(p),isqrt(p)+1)
                   for b in range(-isqrt(p),isqrt(p)+1) if a*a+b*b==p]
            assert len(pairs)==8
            assert 2*(J+r+1)<p<=8*J
            assert z["tick"]==(p+(7 if p%8==1 else 3))//8
        else:
            pairs=[(p,0),(-p,0),(0,p),(0,-p)]
            assert 8*(J+r)+6<3*p and p<=4*J
            assert z["tick"]==(p+1)//4
        pts.append(dict(p=p,points=pairs,band=z["band"],birth=z["tick"],rho=z["residue"]))
    all_births=[(p,(p+(7 if p%8==1 else 3))//8 if p%4==1 else (p+1)//4)
                for p in DG.primes_to(8*J) if p>2 and (p%4==1 or p<=4*J)]
    births=sorted({n for _,n in all_births})
    return dict(J=J,r=r,points=pts,protected_product=prod(z["p"] for z in packet),
                all_first_births=all_births,distinct_birth_ticks=births)

def discrepancy(points):
    """Exact circular arc-discrepancy of a nonempty equally weighted atom cloud.
    Includes limits of half-open arcs with endpoints approaching atom locations.
    """
    if not points:raise ValueError("empty cloud")
    count=Counter(Q(x)%1 for x in points);N=len(points);n=0;ext=[Q()]
    for x,c in sorted(count.items()):
        ext.extend([Q(n,N)-x,Q(n+c,N)-x]);n+=c
    return max(ext)-min(ext)

def in_arc(x,start,width):
    return (Q(x)-start)%1<width

def roots_in_interval(a,c,lo,hi):
    """a*x=c mod 1 crossing, incl endpoints, exact.
    """
    a=Q(a);c=Q(c)
    if not a:return []
    l,u=sorted((a*lo-c,a*hi-c))
    return [(Q(n)+c)/a for n in range(ceil(l),floor(u)+1)]

def sweep(coeffs,lo,hi,start,width):
    """Exact min/max arc count across ONE common source interval.
    Endpoints and open cells are evaluated (half-open arc convention).
    """
    lo,hi,start,width=map(Q,(lo,hi,start,width))
    if lo>hi or not 0<=width<=1 or not coeffs:raise ValueError("invalid sweep")
    cuts={lo,hi}
    for a in coeffs:
        cuts.update(roots_in_interval(a,start,lo,hi))
        cuts.update(roots_in_interval(a,start+width,lo,hi))
    cuts=sorted(cuts);checks=sorted(set(cuts+[(a+b)/2 for a,b in zip(cuts,cuts[1:])]))
    rows=[(x,sum(in_arc(a*x,start,width) for a in coeffs)) for x in checks]
    return dict(min_count=min(n for _,n in rows),max_count=max(n for _,n in rows),
                evaluations=rows,breakpoints=cuts)

def discrepancy_sweep(coeffs,lo,hi):
    """Exact maximum circular arc discrepancy over common source interval.
    Pair order and winding events delimit affine discrepancy branches.
    """
    lo,hi=Q(lo),Q(hi)
    if lo>hi or not coeffs:raise ValueError("invalid sweep")
    cuts={lo,hi}
    for a in set(coeffs):cuts.update(roots_in_interval(a,0,lo,hi))
    for a in set(coeffs):
        for b in set(coeffs):
            if a>b:cuts.update(roots_in_interval(a-b,0,lo,hi))
    cuts=sorted(cuts)
    values=[(x,discrepancy([a*x for a in coeffs])) for x in cuts]
    return dict(max_discrepancy=max(d for _,d in values),evaluations=values)

def native_bank(s,k,j,r=0,h=1):
    """All native row columns, or fixed-depth lag columns to the first later cut.
    Both decoder endpoints retained verbatim. No fallback if uncertified.
    """
    V.S.nat(r)
    if not h:raise ValueError("nonzero harmonic")
    x=E.row(s,k,j);J=x["J"];y=None;jp=j
    if r:
        jp+=1
        while V.C.critical((B**k-1)*B**(s+jp))<J+r:jp+=1
        y=E.row(s,k,jp);assert y["J"]==J+r
    endpoints=[x]+([y] if y else [])
    if any(z["decode"]["status"]!="unique" or "raw_selected" not in z["decode"] for z in endpoints):
        return dict(status="uncertified",endpoints=endpoints)
    m=B**k-1;mult=m*(B-1)*B**s
    u=x["decode"]["raw_selected"]/mult
    v=y["decode"]["raw_selected"]/mult if y else None
    packet=[dict(**z,order=order(z["p"]),rho=birth_residue(z)) for z in DG.prime_packet(J,r)]
    # For each prime, the selected coordinate is alpha−beta*b^i mod p.
    # For a row alpha=h*m*b^(s+j)*rho; for a lag the endpoint difference
    # and the moving column multiplier b^r−1 both stay in the record.
    for z in packet:
        p=z["p"];g=h*m*pow(B,s,p)*z["rho"]%p
        z["alpha"]=g*(pow(B,jp,p)-pow(B,j,p) if r else pow(B,j,p))%p
        z["beta"]=g*(B**r-1 if r else 1)%p
    # All marks, even degenerate slopes, retained. Bound may be trivial.
    rows=[]
    for i in range(j):
        q=m*(B**(s+j)-B**(s+i))
        if r:
            q2=m*(B**(s+jp)-B**(s+i+r))
            ref=h*(q2*v-q*u);coef=h*(q2-q)
        else:
            q2=None;ref=h*q*u;coef=h*q
        marks=[]
        for z in packet:
            p=z["p"];a=(z["alpha"]-z["beta"]*pow(B,i,p))%p
            assert DG.project_primary(ref,p)==Q(a,p)
            comp=(ref-Q(a,p))%1
            marks.append(dict(p=p,primary=a,complement=comp,bin=floor(p*comp)))
        rows.append(dict(i=i,j=j,J=J,next_i=i+r if r else None,next_j=jp if r else None,
                         q=q,q_next=q2,ref=ref,coefficient=coef,marks=marks,
                         lost_product=prod(z["p"] for z in marks if not z["primary"])))
    K=max(z["screen"]["K"] for z in endpoints)
    A,d=V.C.aperture(K)
    # all actual phases are coeff*A_true. The signed correction is shared.
    for z in rows:
        z["source_correction"]=sorted([z["coefficient"]*A-z["ref"],
                                       z["coefficient"]*(A+d)-z["ref"]])
    signed_birth=sum((Q(2 if z["p"]%4==1 else -1,z["p"]) for z in packet),Q())
    birth_complement=8*u-signed_birth
    P=prod(z["p"] for z in packet)
    assert all(birth_complement.denominator%z["p"] for z in packet)
    if r:assert all((8*v-signed_birth).denominator%z["p"] for z in packet)
    gamma=[]
    if r:
        gamma=[dict(J=t,force=DG.S.gamma_force(t),lanes=DG.S.gamma_lanes(t)) for t in range(J,J+r)]
        motion=-sum((z["force"]/B**(z["J"]+1) for z in gamma),Q())
        assert v-u==motion
        for z in rows:
            q,q2=z["q"],z["q_next"]
            assert z["ref"]==h*((q2-q)*u+q2*motion)
    return dict(status="unique",s=s,k=k,j=j,J=J,r=r,h=h,next_j=jp,packet=packet,rows=rows,
                endpoints=endpoints,gamma=gamma,source_cut=K,source_interval=[A,A+d],
                signed_birth=signed_birth,birth_complement=birth_complement,protected_product=P)


def order_budget(bank,threshold=Q(1,4)):
    """Log2-floored prime weights; exact finite order budget and Markov tail.
    Degenerate slopes are charged in full rather than excluded.
    """
    if bank["status"]!="unique":raise ValueError("needs decoded bank")
    P=bank["packet"];L=len(bank["rows"])
    weights=[z["p"].bit_length()-1 for z in P]
    W=sum(weights)
    if not W or not 0<threshold<=1:raise ValueError("empty/invalid")
    T=max(1,isqrt(W//4))
    # Prime factor product for each exact order divides 16^d-1.
    groups={}
    for z,w in zip(P,weights):
        groups.setdefault(z["order"],[]).append(z["p"])
    for d,ps in groups.items():
        assert (B**d-1)%prod(ps)==0
    reciprocal=sum((Q(w,z["order"]) for z,w in zip(P,weights)),Q())
    inverse_cap=4*T+Q(W,T)
    assert reciprocal<=inverse_cap
    deg=sum(w for z,w in zip(P,weights) if not z["beta"])
    caps=[w*(L if not z["beta"] else ceil(Q(L,z["order"]))) for z,w in zip(P,weights)]
    lost=[sum(w for m,w in zip(row["marks"],weights) if m["primary"]==0) for row in bank["rows"]]
    mean=Q(sum(lost),L*W);cap=Q(sum(caps),L*W)
    generic=min(Q(1),(inverse_cap+Q(W,L)+deg)/W)
    assert mean<=cap<=generic
    high=[i for i,z in enumerate(lost) if Q(z,W)>=threshold]
    bound=min(Q(1),cap/threshold)
    assert Q(len(high),L)<=bound
    return dict(weight=W,weights=weights,split_order=T,exact_reciprocal_weight=reciprocal,
                reciprocal_cap=inverse_cap,degenerate_weight=deg,loss_by_column=lost,
                mean_loss=mean,mean_loss_cap=cap,generic_mean_cap=generic,
                threshold=threshold,exceptional_columns=high,exceptional_cap=bound)

def local_count_cap(p,d,L,w,constant=False):
    """Any p-primary arc of width w; half-open, arbitrary center."""
    if not 0<=w<=1:raise ValueError("arc width")
    return L if constant else min(L,(ceil(Q(L,d)))*min(d,ceil(w*p)))

def density(bank,start,width,D=1):
    """Actual protected angular contact caps + selected complementary list bound.
    Unweighted finite prime-column contact measure. Proof uses log-weighted
    analogue as well; no independent prime probability model.
    """
    if bank["status"]!="unique":raise ValueError("needs decoded bank")
    start,width=Q(start),Q(width)
    if not 0<=width<=1 or D<0:raise ValueError("width/list")
    packet=bank["packet"];rows=bank["rows"];L=len(rows);n=len(packet)
    if not n:raise ValueError("empty packet")
    A,U=bank["source_interval"]
    # Common signed real correction may be different per column; use maximal radius
    # from decoded RAW reference and explicitly retain it.
    eps=max(abs(t) for z in rows for t in z["source_correction"])
    wide=min(Q(1),width+2*eps); xs=(start-eps)%1
    local=[];total_lost=0
    for j,z in enumerate(packet):
        p=z["p"];d=z["order"];marks=[a["marks"][j] for a in rows]
        zero=sum(a["primary"]==0 for a in marks)
        zcap=L if not z["beta"] else ceil(Q(L,d))
        assert zero<=zcap
        total_lost+=zero
        hits=sum(in_arc(Q(a["primary"],p),start,width) for a in marks)
        cap=local_count_cap(p,d,L,width,not z["beta"]);assert hits<=cap
        # The top D complement bins are a deterministic report, not a change.
        c=Counter(a["bin"] for a in marks);lst=sorted(c,key=lambda b:(-c[b],b))[:D]
        tail=L-sum(c[b] for b in lst)
        # Real arc, padded for unknown source; complement bin adds width 1/p.
        # Closed endpoint enclosure may include both boundaries; +2 safe.
        nres=min(p,ceil(p*wide)+2)
        listcap=min(L,tail+D*(L if not z["beta"] else ceil(Q(L,d))*min(d,nres)))
        selected_hits=sum(in_arc(a["ref"],xs,wide) for a in rows)
        # Exact endpoint inclusions can only improve the source sweep; allow closed padded arc.
        selected_closed=sum(((a["ref"]-xs)%1)<=wide for a in rows)
        assert selected_hits<=selected_closed<=listcap
        local.append(dict(p=p,ord=d,lost=zero,lost_cap=zcap,local_hits=hits,local_cap=cap,
                          top_bins=lst,tail=tail,selected_cap=listcap))
    coeffs=[z["coefficient"] for z in rows]
    actual=sweep(coeffs,A,U,start,width)
    assert actual["max_count"]<=min(z["selected_cap"] for z in local)
    return dict(start=start,width=width,source_radius=eps,local=local,
                local_fraction=Q(sum(z["local_hits"] for z in local),L*n),
                local_bound=Q(sum(z["local_cap"] for z in local),L*n),
                lost_fraction=Q(total_lost,L*n),lost_bound=Q(sum(z["lost_cap"] for z in local),L*n),
                selected_list_bound=Q(min(z["selected_cap"] for z in local),L),
                selected_exact_range=[Q(actual["min_count"],L),Q(actual["max_count"],L)],
                common_source_sweep=actual,
                selected_discrepancy=discrepancy_sweep(coeffs,A,U),
                decoded_reference_discrepancy=discrepancy([z["ref"] for z in rows]))

def fiber_control(s,k,j,margin=4):
    """Hostile candidate in the actual ES fiber, not a modified BBP history.
    Entire authenticated dyadic + protected packet remains fixed.
    """
    x=E.row(s,k,j);r=x["rails"];M=r["M"];base=r["base"]
    t=round(-base*M)%M
    if M<2:raise ValueError("trivial residual fiber")
    z=(base+Q(t,M))%1
    if z==x["audit_selected"]:
        t=(t+1)%M;z=(base+Q(t,M))%1
    signed=z-round(z)
    assert z!=x["audit_selected"] and abs(signed)<=Q(3,2*M)
    assert DG.project_primary(z,2)==r["dyadic"]
    assert all(DG.project_primary(z,p["p"])==p["component"] for p in r["marks"])
    L=0
    while L<j and B**(L+margin)<=M:L+=1
    # H_i z = common − b^i signed/(b−1) mod1
    center=Q(B**j,B-1)*signed%1
    radius=Q(3,2*(B-1)*B**margin)
    phases=[(B**j-B**i)//(B-1)*z%1 for i in range(L)]
    assert all(E.circ(p-center)<=radius for p in phases)
    rejected=[i for i in range(j+1) if E.circ((B**j-B**i)//(B-1)*z-x["screen"]["centers"][i])>x["screen"]["radii"][i]]
    return dict(s=s,k=k,j=j,J=x["J"],M=M,base=base,t=t,candidate=z,center=center,radius=radius,
                clustered=L,discrepancy_lower=max(Q(),Q(L,j)-2*radius),
                source_screen_rejected_at=rejected,actual=x["audit_selected"])
