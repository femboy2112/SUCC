"""BD: exact common-carrier decoder; no free aperture or hidden source read."""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import gcd, lcm
from itertools import combinations

from observational_succ.causal_identification import offset_rail, decode_offset
from observational_succ.talisman_aperture_decoder import (
    Report, affine_word, compile_history, gamma_word, target, target_residue,
)
from observational_succ.cucc import Context, CouplingSheet, actual_word, actual_step
from observational_succ.ascensio_observers import gamma
from observational_succ.talisman_existential import convolution
from observational_succ.talisman_entanglement import nat_address, lag_one
from observational_succ.talisman_bridge_dynamics import inverse_pp


class Inconsistent(ValueError):
    """An empty fibre, distinct from an illegal observation."""


def compositions(m, K):
    if type(m) is not int or type(K) is not int or not 1 <= m <= K:
        raise ValueError("positive exact clock class")
    for cuts in combinations(range(1, K), m-1):
        yield tuple(b-a for a,b in zip((0,)+cuts, cuts+(K,)))


def cucc_decode(m, K, C, depth, reports=()):
    """Intersection decoder, retaining EVERY compatible word and source fibre.
    The only inputs are offset residue, paid clocks, and opaque native reports.
    """
    if any(type(v) is not int for v in (m,K,C,depth)) or not 1 <= m <= K or depth < 0:
        raise ValueError("valid paid finite clock class")
    reports=tuple(reports)
    if any(not isinstance(r,Report) or r.clock>m or
           (r.kind=="delta" and r.clock==m) for r in reports):
        raise ValueError("report outside declared clock")
    if len({r.mark for r in reports})!=len(reports):raise ValueError("duplicate report")
    if depth>=K-1 or m in (1,K):
        try: words=(decode_offset(m,K,C,depth),)
        except ValueError: words=()
    else: words=compositions(m,K)
    rows=[]
    for w in words:
        rail=offset_rail(w)
        if rail["C"]%2**depth!=C%2**depth:continue
        try: D=compile_history(w,reports)
        except ValueError as err:
            rows.append(dict(word=w,rail=rail,decoder=None,rejection=str(err)))
        else:
            rows.append(dict(word=w,rail=rail,decoder=D,rejection=None))
    return dict(clock=(m,K),offset=(C%2**depth,depth),reports=reports,rows=tuple(rows),
                fibres=tuple(r["decoder"] for r in rows if r["decoder"] is not None))


def joint_clock(m,K,C,depth,ci,bi):
    """Identify the DO lag-one word using ID's already paid LEFT offset.
    ci,bi describe the independently rebased length-m left/right prefixes.
    For a silent lane, K/m is the anchor iff integral and coherent.
    """
    ci,bi=tuple(ci),tuple(bi)
    if len(ci)!=m+1 or len(bi)!=m+1:raise ValueError("clock alignment")
    provisional=gamma_word(ci,bi)
    rows=cucc_decode(m,K,C,depth)["fibres"]
    accepted=[];rejected=[]
    for row in rows:
        w=row["letters"]
        try: g=gamma_word(ci,bi,w[0])
        except ValueError as err: rejected.append((w,str(err)));continue
        if g["letters"][:-1]!=w:rejected.append((w,"left word mismatch"));continue
        accepted.append(g)
    return dict(provisional=provisional,accepted=tuple(accepted),rejected=tuple(rejected),
                clock=(m,K),offset=(C%2**depth,depth),impulses=(ci,bi))


def linear(a,b,M):
    """All integer h satisfying a*h=b mod M, as (r,L)."""
    if any(type(x) is not int for x in (a,b,M)) or M<1:raise ValueError("integral congruence")
    g=gcd(a,M)
    if b%g:raise Inconsistent("nondivisible report")
    L=M//g
    return ((b//g)*pow(a//g,-1,L)%L if L>1 else 0,L)


def intersect(left,right):
    u,L=left;v,M=right
    r,N=linear(L,v-u,M)
    return ((u+L*r)%(L*N),L*N)


def merge_pair(left,right):
    """All ordered equal-length co-terminal word pairs, even for unequal K.
    Pair origin bases are derived only from words. h>=0 is never read.
    """
    left,right=tuple(left),tuple(right)
    if not left or len(left)!=len(right):raise ValueError("nonempty aligned local clocks")
    L,R=offset_rail(left),offset_rail(right);m=len(left)
    a,b=compile_history(left,()),compile_history(right,())
    y,z=a["terminal_base"],b["terminal_base"];step=2*3**m
    if (y-z)%step:raise Inconsistent("disjoint terminal classes")
    base=max(y,z)
    x=a["origin_residue"]+a["origin_step"]*((base-y)//step)
    xp=b["origin_residue"]+b["origin_step"]*((base-z)//step)
    ls,rs=a["origin_step"],b["origin_step"]
    lp,rp=inverse_pp(base,left),inverse_pp(base,right)
    assert (lp[0],rp[0])==(x,xp)
    sl=tuple(3**i*ls//2**k for i,k in enumerate(L["K"]))
    sr=tuple(3**i*rs//2**k for i,k in enumerate(R["K"]))
    d=tuple(u-v for u,v in zip(lp,rp));B=tuple(u-v for u,v in zip(sl,sr))
    q=tuple(u-v for u,v in zip(d,d[1:]));T=tuple(u-v for u,v in zip(B,B[1:]))
    assert d[-1]==B[-1]==0 and sl[-1]==sr[-1]==step
    assert gamma(q,1,1,future=True)==d[:-1] and gamma(T,1,1,future=True)==B[:-1]
    M=max(sum(left),sum(right));offsets=(2**(M-sum(left))*L["C"],2**(M-sum(right))*R["C"])
    scales=(2**(M-sum(left))*3**m,2**(M-sum(right))*3**m)
    return dict(left=L,right=R,left_base=lp,right_base=rp,left_stride=sl,right_stride=sr,
                terminal_base=base,terminal_stride=step,state=(d,B),delta=(q,T),
                common_scale=2**M,scaled_offsets=offsets,scaled_slopes=scales)


@dataclass(frozen=True)
class ChiralReport:
    mark:int
    clock:int
    kind:str
    value:int
    modulus:int=0 # zero denotes separately paid exact integer
    def __post_init__(self):
        if (any(type(x) is not int for x in (self.mark,self.clock,self.value,self.modulus))
            or min(self.mark,self.clock,self.modulus)<0 or self.kind not in ("state","delta")
            or (self.modulus and not 0<=self.value<self.modulus)):
            raise ValueError("invalid signed observation")


def pull_chiral(pair,reports=(),left_reports=(),right_reports=()):
    """Native DO constraints + signed paid constraints on shared translation h.
    Residual h=r+L*j, j>=0 or an explicitly certified singleton.
    """
    reports,left_reports,right_reports=map(tuple,(reports,left_reports,right_reports))
    marks=[r.mark for r in reports+left_reports+right_reports]
    if len(marks)!=len(set(marks)):raise ValueError("duplicate observation mark")
    cls=(0,1);exact=None;ledger=[]
    for side,rr in (("left",left_reports),("right",right_reports)):
        w=pair[side]["word"]
        for r in rr:
            if not isinstance(r,Report) or r.clock>len(w) or (r.kind=="delta" and r.clock==len(w)):
                raise ValueError("illegal side report")
        try:D=compile_history(w,rr)
        except ValueError as err:raise Inconsistent(str(err)) from err
        t=linear(pair[side+"_stride"][0],D["origin_residue"]-pair[side+"_base"][0],D["origin_step"])
        prior=cls;cls=intersect(cls,t)
        ledger.append(dict(side=side,decoder=D,pullback=t,before=prior,after=cls))
    for r in reports:
        if not isinstance(r,ChiralReport) or r.clock>=len(pair[r.kind][0]):
            raise ValueError("report outside declared clock")
        a,b=(lane[r.clock] for lane in pair[r.kind]);rhs=r.value-a
        before=cls
        if r.modulus:
            t=linear(b,rhs,r.modulus);cls=intersect(cls,t)
        elif b:
            if rhs%b or rhs//b<0:raise Inconsistent("nonnegative integral exact aperture")
            t=rhs//b
            if exact is not None and t!=exact:raise Inconsistent("conflicting exact reports")
            exact=t
        else:
            if rhs:raise Inconsistent("constant signed lane mismatch")
            t=None
        ledger.append(dict(report=r,intercept=a,slope=b,pullback=t,before=before,after=cls))
    if exact is not None and (exact-cls[0])%cls[1]:raise Inconsistent("exact/modular mismatch")
    return dict(pair=pair,reports=reports,left_reports=left_reports,right_reports=right_reports,
                residue=cls[0],step=cls[1],exact=exact,ledger=tuple(ledger))


def terminal_rank(D,modulus):
    if type(modulus) is not int or modulus<1:raise ValueError("positive target")
    p=D["pair"];s=p["terminal_stride"]*D["step"];r=D["residue"]
    if D["exact"] is not None:r=D["exact"];s=0
    return dict(base=(p["terminal_base"]+p["terminal_stride"]*r)%modulus,
                step=s%modulus,rank=modulus//gcd(s,modulus))


def realize(pair,h):
    """Validation/realization only, not a decoder input. Full chronological
    native PP tapes, plus/minus lanes and marked neutral J*0 journal."""
    if type(h) is not int or h<0:raise ValueError("nonnegative translation")
    left,right=(tuple(x+h*s for x,s in zip(pair[k+"_base"],pair[k+"_stride"])) for k in ("left","right"))
    m=len(left)-1
    native=tuple(lag_one(t[0],m-1) for t in (left,right))
    for key,t,N in zip(("left","right"),(left,right),native):
        assert N["states"]==t and N["letters"]==pair[key]["word"]
        assert actual_word(t[0],m)==(N["letters"],t[-1])
    minus=tuple((a-b)//2 for a,b in zip(left,right));plus=tuple((a+b)//2 for a,b in zip(left,right))
    assert all((p+q)%2 and (p-q)%2 for p,q in zip(plus,minus))
    d=tuple(2*x for x in minus);edge=tuple(a-b for a,b in zip(d,d[1:]))
    assert d==tuple(a+h*b for a,b in zip(*pair["state"]))
    assert edge==tuple(a+h*b for a,b in zip(*pair["delta"]))
    assert gamma(edge,1,1,future=True)==d[:-1] and gamma(d[:-1],-1,1,future=True)==edge
    atoms=tuple((i,Q(v)) for i,v in enumerate(d))
    folded,journal=convolution(atoms,((1,1),(0,-1)))
    f=dict(folded)
    assert f.get(0,0)==-d[0] and all(f.get(i+1,0)==v for i,v in enumerate(edge))
    assert sum(f.values())==0
    # preserve signed and zero entries, regardless of folding
    marks=tuple((nat_address((81,i)),a,b,p,q) for i,(a,b,p,q) in enumerate(zip(left,right,plus,minus)))
    return dict(h=h,left=left,right=right,plus=plus,minus=minus,state=d,delta=edge,
                native=native,marks=marks,journal=journal,folded=folded)


def rebase(D,a):
    """Append ONE independently paid common valuation. Return all old
    candidates satisfying it, expressed in the new chart; no new read."""
    if type(a) is not int or a<1:raise ValueError("positive paid letter")
    p=D["pair"];n=merge_pair(p["left"]["word"]+(a,),p["right"]["word"]+(a,))
    # New source origins are a subprogression of the old pair.
    j=(n["left_base"][0]-p["left_base"][0])//p["left_stride"][0]
    k=2**a
    assert n["right_base"][0]==p["right_base"][0]+j*p["right_stride"][0]
    assert n["left_base"][0]==p["left_base"][0]+j*p["left_stride"][0] and 0<=j<k
    assert n["left_stride"][0]==k*p["left_stride"][0] and n["right_stride"][0]==k*p["right_stride"][0]
    direct=pull_chiral(n,D["reports"],D["left_reports"],D["right_reports"])
    r,L=linear(k,D["residue"]-j,D["step"])
    assert (r,L)==(direct["residue"],direct["step"])
    if D["exact"] is not None:
        if (D["exact"]-j)%k or D["exact"]<j:raise Inconsistent("inconsistent paid future letter")
        assert direct["exact"]==(D["exact"]-j)//k
    return dict(direct=direct,old=D,affine=(j,k),paid_letter=a)


def sheet(pair,indices,modulus):
    """Finite explicitly selected marked carrier, not a source frequency law."""
    indices=tuple(indices)
    if not indices or len(set(indices))!=len(indices):raise ValueError("unique paid cohort")
    if type(modulus) is not int or modulus<1:raise ValueError("positive target")
    rows=[]
    for h in indices:
        if type(h) is not int or h<0:raise ValueError("nonnegative cohort")
        mark=nat_address((82,h))
        # SUCC: full left/right word+offset chart. FUCC: signed transcript and terminal report.
        forms=(pair["left"]["word"],pair["right"]["word"])
        report=tuple((a+h*b)%modulus for a,b in zip(*pair["delta"]))
        target=(pair["terminal_base"]+h*pair["terminal_stride"])%modulus
        rows.append((mark,forms,(report,target)))
    c=Context("BD ordered merger cohort","BD-01","common prefix clock")
    s=CouplingSheet(c,tuple(rows));weights={r[0]:Q(1,len(rows)) for r in rows}
    return dict(sheet=s,weights=weights,joint=s.joint(c,weights),indices=indices)


def merger_decode(left_aperture,right_aperture,reports=(),left_reports=(),right_reports=()):
    """Full marked pullback of two potentially unresolved ID/DO fibres.
    Apertures are (m,K,C,depth), not seed IDs. No pair is selected by fiat.
    """
    reports,left_reports,right_reports=map(tuple,(reports,left_reports,right_reports))
    if left_aperture[0]!=right_aperture[0]:raise ValueError("common length required")
    L=cucc_decode(*left_aperture,reports=left_reports)
    R=cucc_decode(*right_aperture,reports=right_reports)
    rows=[]
    for a in L["fibres"]:
        for b in R["fibres"]:
            w,z=a["letters"],b["letters"]
            try:
                pair=merge_pair(w,z)
                D=pull_chiral(pair,reports,left_reports,right_reports)
            except Inconsistent as e:rows.append(dict(words=(w,z),decoder=None,rejection=str(e)))
            else:rows.append(dict(words=(w,z),decoder=D,rejection=None))
    return dict(left=L,right=R,rows=tuple(rows),
                fibres=tuple(r["decoder"] for r in rows if r["decoder"] is not None))


def clock_contrast(pair):
    """Native paired rate-three Gamma offset lane, separate from state lane."""
    L,R=pair["left"],pair["right"]
    u=tuple(a-b for a,b in zip(L["impulses"],R["impulses"]))
    c=tuple(a-b for a,b in zip(L["offsets"],R["offsets"]))
    assert gamma(u,1,3)==c and gamma(c,-1,3)==u
    # Difference of the half-odd affine offset uses the genuine DO recurrence.
    def half(w):
        return tuple(2**k*(2-2**(a-1)) for a,k in zip(w["word"],w["K"]))
    b=tuple(a-z for a,z in zip(half(L),half(R)))
    C=gamma(b,1,3)
    D=tuple(2**a-2**z for a,z in zip(L["K"],R["K"]))
    assert tuple(4*a-2*z for a,z in zip(D,b))==D[1:]
    return dict(offset_impulses=u,offset=c,half_impulses=b,half_offset=C,clock_delta=D)


def paired_pp(pair,h):
    tape=realize(pair,h);D=tape["state"]
    edges=[]
    for i,(a,b) in enumerate(zip(pair["left"]["word"],pair["right"]["word"])):
        c=min(a,b);X=tape["left"][i+1];Y=tape["right"][i+1]
        correction=(2**b-2**c)*Y-(2**a-2**c)*X
        assert 2**c*D[i+1]==3*D[i]+correction
        edges.append(dict(clock=i,left_letter=a,right_letter=b,rank=c,input=D[i],
                          output=D[i+1],correction=correction,left=X,right=Y))
    return dict(tape=tape,edges=tuple(edges),clock=clock_contrast(pair))


def offset_bipolar(m,K,plus,minus,depth):
    """Paid half-sum and half-difference of exact odd offsets, on a common
    modulus 2**depth. Inversion uses addition/subtraction, NEVER divides
    modular reports by 2 (a nonunit)."""
    if any(type(v) is not int for v in (m,K,plus,minus,depth)) or not 1<=m<=K or depth<0:
        raise ValueError("common positive clock and integral paid signed coordinates")
    if depth and (plus+minus)%2!=1:raise Inconsistent("wrong offset parity")
    return dict(plus=plus,minus=minus,depth=depth,
                left=cucc_decode(m,K,plus+minus,depth),
                right=cucc_decode(m,K,plus-minus,depth))


def decoder_sheet(seeds,m,depth):
    """Joint ID/DO observation law on an explicit cohort of actual sources.
    No matching of marginal histograms; raw source marks are retained but
    never arguments to the decoder. Uniform weights are a declared design."""
    seeds=tuple(seeds)
    if not seeds or len(set(seeds))!=len(seeds) or type(m) is not int or m<1 or type(depth) is not int or depth<0:
        raise ValueError("finite unique source cohort and positive clock")
    rows=[];raw=[]
    for j,x in enumerate(seeds):
        t=lag_one(x,m);w=t["letters"][:m];K=sum(w);C=offset_rail(w)["C"]
        mark=nat_address((83,j))
        sc=(m,K,C%2**depth)
        fc=(t["C_impulse_delta"],t["B_impulse_delta"],t["states"][0]%2**depth,t["states"][0]%3**depth)
        rows.append((mark,sc,fc))
        raw.append(dict(mark=mark,tape=t,rail=offset_rail(w),SUCC=sc,FUCC=fc))
    ctx=Context("BD actual finite sources","BD-02","left local clock + signed lag-one")
    c=CouplingSheet(ctx,tuple(rows));weights={r[0]:Q(1,len(rows)) for r in rows}
    return dict(context=ctx,sheet=c,weights=weights,joint=tuple((a,b,v) for (a,b),v in sorted(c.joint(ctx,weights).items(),key=repr)),raw=tuple(raw))


def structural_aperture(pair,modulus):
    """Rank of the complete signed history modulo a declared modulus.
    The difference and state lanes are integrally unimodular (terminal=0)."""
    if type(modulus) is not int or modulus<1:raise ValueError("positive report modulus")
    d,B=pair["state"];q,T=pair["delta"]
    g=gcd(*B);e=gcd(*T)
    assert g==e
    w,z=pair["left"]["word"],pair["right"]["word"]
    m=len(w);merger=next(i for i in range(m+1) if w[i:]==z[i:])
    for i,(v,b) in enumerate(zip(d,B)):
        # Distinct remaining words cannot have a common state: determinism.
        if i>=merger:assert v==b==0
        else:
            assert v!=0
            # A positive integral zero would violate deterministic suffix.
            # In fact the two affine inverse maps are ordered on their
            # common admissible terminal lattice; no claim for real h.
            assert not (b and (-v)%b==0 and (-v)//b>=0)
    return dict(gcd=g,rank=modulus//gcd(modulus,g),step=modulus//gcd(modulus,g),
                state_slopes=B,delta_slopes=T,merger_clock=merger,modulus=modulus)
