"""SC: exact marked spectral synthesis, paid character closure, and precision.
No float phases, hidden source reads, or infinite-runtime claim.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import gcd, lcm

from observational_succ.bipolar_decoder import (
    ChiralReport, Inconsistent, linear, intersect, pull_chiral,
)
from observational_succ.talisman_aperture_decoder import Report, rail_cell, decode_rail
from observational_succ.talisman_existential import convolution
from observational_succ.talisman_riemann_zappa import first_split, shell_weight
from observational_succ.cucc import actual_step, actual_word
from observational_succ.causal_identification import offset_rail
from observational_succ.ascensio_observers import gamma
from observational_succ.talisman_entanglement import nat_address


@dataclass(frozen=True)
class AffineReport:
    mark: int
    constant: int
    slope: int
    value: int
    modulus: int = 0  # exact signed value only when independently paid

    def __post_init__(self):
        if any(type(v) is not int for v in (self.mark,self.constant,self.slope,self.value,self.modulus)):
            raise ValueError("integer marked report")
        if self.mark<0 or self.modulus<0 or (self.modulus and not 0<=self.value<self.modulus):
            raise ValueError("canonical report")


def bezout(values):
    """Nonnegative gcd and integer coefficients, including zeros and signs."""
    values=tuple(values)
    if any(type(v) is not int for v in values):raise ValueError("integer ideal")
    g=0;cs=[]
    for v in values:
        a,b=g,abs(v);x,y=1,0;u,w=0,1
        while b:
            q=a//b;a,b=b,a-q*b;x,u=u,x-q*u;y,w=w,y-q*w
        cs=[x*c for c in cs]+[y if v>=0 else -y];g=a
    assert g==gcd(*values) and sum(a*b for a,b in zip(cs,values))==g
    return g,tuple(cs)


def lifted_ideal(reports,M):
    """Embed each paid finite character into a common cyclic character group.
    Return gcd generator with full integer Bezout journal (incl. M coefficient).
    """
    reports=tuple(reports)
    if type(M) is not int or M<1 or any(not r.modulus or M%r.modulus for r in reports):
        raise ValueError("common conductor multiple required")
    rows=tuple(dict(report=r,lift=M//r.modulus,slope=(M//r.modulus)*r.slope,
                    observed=((M//r.modulus)*(r.value-r.constant))%M)
               for r in reports)
    g,c=bezout((M,)+tuple(r["slope"] for r in rows))
    val=sum(k*r["observed"] for k,r in zip(c[1:],rows))%M
    if val%g:raise Inconsistent("generator violates divisibility")
    return dict(conductor=M,generator=g,coefficients=c,rows=rows,
                character=val,residue=val//g,period=M//g)


def compile_bank(reports):
    """Complete h>=0 fibre, without a hidden integer or mark read.
    Validate every original constraint; a synthetic generator alone is NOT
    a sufficient consistency test for arbitrary mutually inconsistent reports.
    """
    reports=tuple(reports)
    if any(not isinstance(r,AffineReport) for r in reports) or len({r.mark for r in reports})!=len(reports):
        raise ValueError("distinct typed paid marks")
    cls=(0,1);exact=None;ledger=[]
    for r in reports:
        rhs=r.value-r.constant;before=cls
        if r.modulus:
            z=linear(r.slope,rhs,r.modulus);cls=intersect(cls,z)
        elif r.slope:
            if rhs%r.slope or rhs//r.slope<0:raise Inconsistent("nonnegative exact source")
            z=rhs//r.slope
            if exact is not None and exact!=z:raise Inconsistent("inconsistent exact source")
            exact=z
        else:
            if rhs:raise Inconsistent("false constant report")
            z=None
        ledger.append(dict(report=r,pullback=z,before=before,after=cls))
    if exact is not None and (exact-cls[0])%cls[1]:raise Inconsistent("exact vs modular conflict")
    finite=tuple(r for r in reports if r.modulus)
    M=lcm(*(r.modulus for r in finite))
    ideal=lifted_ideal(finite,M)
    assert (ideal["residue"],ideal["period"])==cls
    # Exact lanes also have a primitive generator, separate from modular lanes.
    full=tuple(r for r in reports if not r.modulus)
    g,c=bezout(tuple(r.slope for r in full))
    v=sum(a*(r.value-r.constant) for a,r in zip(c,full))
    assert (g==0 and v==0 and exact is None) or (g>0 and v==g*exact)
    return dict(reports=reports,modular=finite,ideal=ideal,residue=cls[0],period=cls[1],
                exact=exact,exact_generator=dict(gcd=g,coefficients=c,centered=v,rows=full),
                ledger=tuple(ledger))


def pair_bank(pair,reports=(),left_reports=(),right_reports=()):
    """Compile BD's signed and DO's actual side reports on their common
    source translation. Cross-check the independent native BD/DO pullbacks.
    """
    reports,left_reports,right_reports=map(tuple,(reports,left_reports,right_reports))
    rows=[]
    for r in reports:
        if not isinstance(r,ChiralReport) or r.clock>=len(pair[r.kind][0]):
            raise ValueError("illegal signed clock")
        a,b=(lane[r.clock] for lane in pair[r.kind])
        rows.append(AffineReport(r.mark,a,b,r.value,r.modulus))
    for side,rr in (("left",left_reports),("right",right_reports)):
        for r in rr:
            if not isinstance(r,Report):raise ValueError("native DO report")
            d=pair[side+"_base"];b=pair[side+"_stride"];i=r.clock
            if i>=len(d) or (r.kind=="delta" and i+1>=len(d)):raise ValueError("unpaid side clock")
            a,s=(d[i],b[i]) if r.kind=="state" else (d[i]-d[i+1],b[i]-b[i+1])
            rows.append(AffineReport(r.mark,a,s,r.residue,r.prime**r.depth))
    B=compile_bank(rows);D=pull_chiral(pair,reports,left_reports,right_reports)
    assert (B["residue"],B["period"],B["exact"])==(D["residue"],D["step"],D["exact"])
    return dict(bank=B,native=D)


def synthesize(B,constant,slope,modulus=0):
    """Necessary AND sufficient affine target factorization. For finite
    target characters, construct a legal product of already paid phases.
    """
    if any(type(v) is not int for v in (constant,slope,modulus)) or modulus<0:
        raise ValueError("integral target")
    r,L=B["residue"],B["period"]
    def f(h):
        z=constant+slope*h
        return z%modulus if modulus else z
    if B["exact"] is not None:
        return dict(status="exact-source",value=f(B["exact"]),rank=1,certificate=B["exact_generator"])
    if not modulus:
        if not slope:return dict(status="constant",value=constant,rank=1,certificate=())
        return dict(status="unresolved",value=None,rank=None,witnesses=((r,f(r)),(r+L,f(r+L))))
    rank=modulus//gcd(modulus,slope*L)
    if rank!=1:
        assert f(r)!=f(r+L)
        return dict(status="unresolved",value=None,rank=rank,witnesses=((r,f(r)),(r+L,f(r+L))))
    M=lcm(B["ideal"]["conductor"],modulus)
    I=lifted_ideal(B["modular"],M);s=slope*(M//modulus);g=I["generator"]
    assert s%g==0
    coeff=tuple(c*(s//g) for c in I["coefficients"])
    assert coeff[0]*M+sum(c*row["slope"] for c,row in zip(coeff[1:],I["rows"]))==s
    val=(constant*(M//modulus)+sum(c*row["observed"] for c,row in zip(coeff[1:],I["rows"])))%M
    assert val%(M//modulus)==0 and val//(M//modulus)==f(r)
    return dict(status="synthesized",value=val//(M//modulus),rank=1,
                certificate=dict(ideal=I,target_frequency=s,coefficients=coeff,phase_numerator=val))


def rail_product(left,right,M):
    """Exact cyclic group-ring realization of native J*0 convolution.
    Full unfolded exponent and integer winding retained for every product."""
    left,right=map(tuple,(left,right))
    if type(M) is not int or M<1 or any(type(n) is not int or n<0 or type(w) not in (int,Q) for n,w in left+right):
        raise ValueError("nonnegative exponent exact rail")
    folded,journal=convolution(left,right);out={};wrap=[]
    for a,b,c,d in journal:
        n=int(a+b);q,r=divmod(n,M);out[r]=out.get(r,Q(0))+c*d
        wrap.append(dict(left=a,right=b,left_weight=c,right_weight=d,exponent=n,winding=q,residue=r,weight=c*d))
    return dict(left=left,right=right,modulus=M,raw_fold=folded,journal=journal,wrap=tuple(wrap),
                cyclic=tuple(sorted((k,v) for k,v in out.items() if v)))


def slope_rail(pair,i):
    """3^i[z^(1+U)-z^(1+V)] evaluated at 2 is actual native signed slope.
    Factor as a shifted neutral current times an interval sum, preserving
    both direct and factored multiplication journals.
    """
    L,R=pair["left"],pair["right"]
    if type(i) is not int or not 0<=i<len(L["K"]):raise ValueError("common clock")
    U=L["K"][-1]-L["K"][i];V=R["K"][-1]-R["K"][i]
    direct=((1+U,3**i),(1+V,-3**i))
    sign=(U>V)-(U<V);gap=abs(U-V)
    factor,j1=convolution(((1+min(U,V),sign*3**i),),((1,1),(0,-1)))
    result,j2=convolution(factor,tuple((k,1) for k in range(gap)))
    ref,j0=convolution(direct,((0,1),))
    assert result==ref
    val=sum(w*2**int(n) for n,w in result)
    assert val==pair["state"][1][i]
    return dict(clock=i,suffix=(U,V),direct=direct,factor=factor,factored=result,
                journals=(j0,j1,j2),evaluation=int(val))


def valuation(n):
    if type(n) is not int or n<=0:raise ValueError("positive valuation input")
    return (n&-n).bit_length()-1


def next_fibre(base,stride):
    """All states base+stride*j, j>=0 (stride zero iff exact singleton).
    A finite residue class can know a whole branch, or none; paid valuations
    are handled separately by condition_step.
    """
    if type(base) is not int or type(stride) is not int or base<1 or base%2!=1 or stride<0 or stride%2:
        raise ValueError("positive odd affine source fibre")
    a,y=actual_step(base)
    if stride==0:return dict(status="exact",base=base,stride=0,letter=a,next=(y,0))
    k=valuation(stride)
    if a<k:
        return dict(status="determined",base=base,stride=stride,letter=a,next=(y,3*stride//2**a),
                    paid_dyadic=k,remaining_dyadic=k-a)
    a1,y1=actual_step(base+stride)
    assert min(a,a1)==k and a!=a1
    return dict(status="unresolved",base=base,stride=stride,minimum_letter=k,all_letters_at_least=k,
                paid_dyadic=k,witnesses=((0,base,a,y),(1,base+stride,a1,y1)))


def condition_step(base,stride,a):
    """Restrict to a separately paid next letter; preserve index pullback and
    exact next source fibre. At an ambiguous cut the dyadic depth resets to 1.
    """
    if type(a) is not int or a<1:raise ValueError("paid positive valuation")
    info=next_fibre(base,stride)
    if info["status"]!="unresolved":
        if a!=info["letter"]:raise Inconsistent("wrong paid letter")
        return dict(before=info,letter=a,index=(0,1),next=info["next"])
    j,L=linear(3*stride,2**a-(3*base+1),2**(a+1))
    x=base+stride*j;b,y=actual_step(x);assert b==a
    newS=3*stride*L//2**a
    assert valuation(newS)==1 and L==2**(a-info["paid_dyadic"]+1)
    return dict(before=info,letter=a,index=(j,L),next=(y,newS))


def forecast(base,stride,limit):
    """No new independent observations. Stop before first ambiguous letter.
    For finite nonzero stride, total uniquely resolved clocks <= v2(stride)-1.
    """
    if type(limit) is not int or limit<0:raise ValueError("finite horizon")
    start=(base,stride);rows=[];consumed=0;info=next_fibre(base,stride)
    for _ in range(limit):
        if info["status"]=="unresolved":break
        rows.append(info);consumed+=info["letter"]
        base,stride=info["next"];info=next_fibre(base,stride)
    if start[1]:assert consumed<=valuation(start[1])-1
    return dict(start=start,rows=tuple(rows),consumed=consumed,end=(base,stride),frontier=info)


def phase_descent(residue,a,M):
    """Conditional phase transport with NO exact source read. The input is
    the paid canonical residue at 2^a*M and a separately certified letter.
    If M is even, the residue independently checks exact branch oddness.
    At odd M the supplied branch is a condition, not inferred here.
    """
    if any(type(v) is not int for v in (residue,a,M)) or a<1 or M<1 or not 0<=residue<2**a*M:
        raise ValueError("paid lifted phase residue")
    N=2**a*M;q,s=divmod(3*residue+1,N)
    if s%2**a or (M%2==0 and s//2**a%2==0):
        raise Inconsistent("lifted phase incompatible with paid letter")
    return dict(input_conductor=N,input_residue=residue,target_conductor=M,
                affine_winding=q,affine_residue=s,output_residue=s//2**a,
                branch_checked_from_residue=M%2==0)


def character_step(x,a,M):
    """A known exact source point and lawful branch: character transport
    on a lifted cyclic conductor, including all quotient carry."""
    if type(x) is not int or x<1 or x%2!=1 or type(a) is not int or a<1 or type(M) is not int or M<1:
        raise ValueError("lawful known odd state/clock")
    b,y=actual_step(x)
    if b!=a:raise Inconsistent("wrong branch")
    N=2**a*M;w,r=divmod(x,N);P=phase_descent(r,a,M);q,s=P["affine_winding"],P["affine_residue"]
    assert P["output_residue"]==y%M
    return dict(input=x,letter=a,output=y,target_conductor=M,input_conductor=N,
                input_residue=r,input_winding=w,affine_winding=q,affine_residue=s,
                output_residue=s//2**a,output_winding=3*w+q)


def exact_replay(B,pair,turns,M):
    """Paid exact translation only. Compute deterministic finite future; no
    hidden source access. Self-delimiting payload, not just opaque N mark.
    """
    if B["exact"] is None:raise ValueError("exact source not paid")
    if type(turns) is not int or turns<0:raise ValueError("finite horizon")
    h=B["exact"];y=pair["terminal_base"]+pair["terminal_stride"]*h
    start=y;rows=[];word=[]
    for i in range(turns):
        a,z=actual_step(y);t=character_step(y,a,M)
        rows.append(dict(mark=nat_address((91,i)),transport=t));word.append(a);y=z
    assert actual_word(start,turns)==(tuple(word),y)
    payload=(start,*word,y);code=rail_cell(payload);assert decode_rail(code["center"])==payload
    return dict(source=h,initial=start,terminal=y,word=tuple(word),rows=tuple(rows),
                rail=offset_rail(word) if word else None,payload=payload,code=code)


def horizon_profile(B,constant,slope,depth):
    """Exact set of native RZ first-split/shell values over one common fibre.
    Equality may factor even when the full residue does not (constant false).
    """
    if any(type(v) is not int for v in (constant,slope,depth)) or depth<1:
        raise ValueError("finite RZ aperture")
    r,L=B["residue"],B["period"];cases=[]
    if B["exact"] is not None:r,L=B["exact"],0
    a=constant+slope*r;b=slope*L
    for c in range(1,depth+2):
        mod=2**min(c,depth);want=2**(c-1) if c<=depth else 0
        try:j,P=linear(b,want-a,mod)
        except Inconsistent:continue
        h=r+L*j;raw=constant+slope*h
        assert first_split(raw%2**depth,0,depth)==c
        cases.append(dict(cut=c,index=(j,P),witness=h,raw=raw,
                          signed=tuple(shell_weight(c,i,depth) for i in range(1,depth+1))))
    assert cases
    shells=tuple(tuple(sorted({z["signed"][i] for z in cases})) for i in range(depth))
    return dict(depth=depth,cases=tuple(cases),shells=shells,constant_cut=len(cases)==1,
                fibre=(r,L),affine=(constant,slope))


def joint_horizon(B,lanes,depth,*,limit=4096):
    """Joint common-index finite quotient, not Cartesian product of
    per-lane possibilities. Retain all cuts and signed/TV sums."""
    lanes=tuple(lanes)
    if not lanes or type(depth) is not int or depth<1 or type(limit) is not int or limit<1:
        raise ValueError("finite common horizon")
    profiles=tuple(horizon_profile(B,a,b,depth) for a,b in lanes)
    r,L=profiles[0]["fibre"];M=2**depth
    period=lcm(*(M//gcd(M,b*L) for a,b in lanes))
    if period>limit:return dict(status="unmaterialized",period=period,profiles=profiles)
    rows=[]
    for j in range(period):
        h=r+L*j;raw=tuple(a+b*h for a,b in lanes)
        cuts=tuple(first_split(v%M,0,depth) for v in raw)
        shells=tuple(tuple(shell_weight(c,i,depth) for c in cuts) for i in range(1,depth+1))
        rows.append(dict(index=j,source=h,raw=raw,cuts=cuts,shells=shells,net=tuple(map(sum,shells)),
                         variation=tuple(sum(map(abs,row)) for row in shells)))
    return dict(status="enumerated",period=period,profiles=profiles,rows=tuple(rows))


def recycle_rz(atlas):
    """On an already authenticated paid native horizon atlas, recompute
    every signed/variation lag coefficient by marked integer rail synthesis.
    No source bypass, no new BBP digit or interval receipt requested.
    """
    from observational_succ.talisman_riemann_zappa import HorizonAtlas
    if not isinstance(atlas,HorizonAtlas):raise ValueError("paid native horizon atlas")
    marks=[];depth=atlas.depth;E=compile_bank(())
    for a,b,c in atlas.pairs:
        x=atlas.labels[a-atlas.start];y=atlas.labels[b-atlas.start]
        d=x-y;P=horizon_profile(E,d,0,depth)
        assert P["constant_cut"] and P["cases"][0]["cut"]==c
        marks.append(dict(mark=(a,b),difference=d,cut=c,lag=b-a,profile=P))
    norm=Q(2,atlas.B*atlas.L);signed=[];tv=[];journals=[]
    for i in range(depth):
        atoms=tuple((r["lag"],norm*r["profile"]["cases"][0]["signed"][i]) for r in marks)
        vari=tuple((n,abs(v)) for n,v in atoms)
        fs,js=convolution(atoms,((0,1),));fv,jv=convolution(vari,((0,1),))
        ds,dv=dict(fs),dict(fv)
        signed.append(tuple(ds.get(h,Q(0)) for h in range(atlas.L)))
        tv.append(tuple(dv.get(h,Q(0)) for h in range(atlas.L)))
        journals.append(dict(shell=i+1,signed_atoms=atoms,variation_atoms=vari,journals=(js,jv)))
    assert tuple(signed)==atlas.lag_shells() and tuple(tv)==atlas.lag_variation()
    transform=[]
    for s in (-1,0,1,2):
        a=sum((v*Q(h)**(-s) for row in signed for h,v in enumerate(row) if h),Q(0))
        b=sum((v*Q(h)**(-s) for row in tv for h,v in enumerate(row) if h),Q(0))
        assert (a,b)==(atlas.lag_dirichlet(s),atlas.lag_dirichlet(s,variation=True))
        transform.append((s,a,b))
    return dict(atlas=atlas,marks=tuple(marks),signed=tuple(signed),variation=tuple(tv),
                journals=tuple(journals),integer_dirichlet=tuple(transform))


def precision_budget(base,stride,letters):
    """An explicitly supplied finite sequence of actual/paid letters. No
    debit for an already determined letter; charge only the new true index
    refinement at an ambiguous branch. Exact dyadic telescoping identity.
    """
    letters=tuple(letters)
    info=next_fibre(base,stride)
    if not stride:raise ValueError("budget is for unresolved infinite affine fibre")
    initial=(base,stride);k0=valuation(stride);a_total=q_total=0;rows=[]
    for a in letters:
        R=condition_step(base,stride,a)
        j,L=R["index"];nb,ns=R["next"];q=valuation(L);k=valuation(stride);nk=valuation(ns)
        assert nk==k+q-a
        assert ns*2**a==3*stride*L
        a_total+=a;q_total+=q
        assert nk+a_total==k0+q_total
        rows.append(dict(before=(base,stride),after=(nb,ns),letter=a,purchase_bits=q,
                         dyadic_before=k,dyadic_after=nk,condition=R,
                         cumulative_valuation=a_total,cumulative_purchase=q_total))
        base,stride=nb,ns
    return dict(initial=initial,rows=tuple(rows),terminal=(base,stride),initial_dyadic=k0,
                final_dyadic=valuation(stride),total_valuation=a_total,total_purchase=q_total)


def rebase_bank(B,j,k):
    """Compose paid affine instruments with h=j+k*h' (j nonnegative,
    k positive). Every original observation mark/value/modulus is retained."""
    if type(j) is not int or type(k) is not int or j<0 or k<1:
        raise ValueError("nonnegative affine index chart")
    rows=tuple(AffineReport(r.mark,r.constant+r.slope*j,r.slope*k,r.value,r.modulus)
               for r in B["reports"])
    D=compile_bank(rows)
    assert (D["residue"],D["period"])==linear(k,B["residue"]-j,B["period"])
    if B["exact"] is not None:
        assert D["exact"] is not None and j+k*D["exact"]==B["exact"]
    return dict(old=B,affine=(j,k),new=D)


def quotient_audit(reports,M,*,limit=4096):
    """Finite cyclic calibration of the universal character-closure theorem.
    Use only the declared observation operators, not one particular report
    value; enumerate their exact partitions and modular frequency span.
    """
    reports=tuple(reports)
    if type(M) is not int or not 1<=M<=limit or any(not isinstance(r,AffineReport) or not r.modulus or M%r.modulus for r in reports):
        raise ValueError("bounded common cyclic domain of finite report operators")
    slopes=tuple(M//r.modulus*r.slope for r in reports);g=gcd(M,*slopes);L=M//g
    rows=[];partition={};span={0}
    for h in range(M):
        signature=tuple((r.constant+r.slope*h)%r.modulus for r in reports)
        partition.setdefault(signature,[]).append(h)
        rows.append(dict(mark=nat_address((93,h)),index=h,signature=signature,quotient=h%L))
    for a in slopes:
        subgroup=tuple((k*a)%M for k in range(M//gcd(M,a)))
        span={(x+y)%M for x in span for y in subgroup}
    assert len(partition)==L and all(len(v)==g and len({h%L for h in v})==1 for v in partition.values())
    assert span==set(range(0,M,g))
    return dict(conductor=M,generator=g,rank=L,rows=tuple(rows),
                partition=tuple((s,tuple(v)) for s,v in sorted(partition.items())),frequency_span=tuple(sorted(span)))


def gamma_synthesize(pair,reports):
    """Paid COMPLETE q lane at one common conductor (0 exact).
    Gamma produces derived state rows, not independent reports; retain
    explicit dependency marks and compare primitive source classes.
    """
    reports=tuple(reports);m=len(pair["delta"][0])
    if (len(reports)!=m or any(not isinstance(r,ChiralReport) or r.kind!="delta" for r in reports)
        or tuple(r.clock for r in reports)!=tuple(range(m))
        or len({r.mark for r in reports})!=m or len({r.modulus for r in reports})!=1):
        raise ValueError("complete ordered common-conductor Gamma edge lane")
    M=reports[0].modulus
    vals=tuple(int(v) for v in gamma(tuple(r.value for r in reports),1,1,future=True))+(0,)
    if M:vals=tuple(v%M for v in vals)
    used={r.mark for r in reports};derived=[]
    for i,v in enumerate(vals):
        mark=nat_address((94,i));salt=0
        while mark in used:
            mark=nat_address((94,i,salt));salt+=1
        used.add(mark);derived.append(ChiralReport(mark,i,"state",v,M))
    derived=tuple(derived)
    A=pair_bank(pair,reports)["bank"];B=pair_bank(pair,derived)["bank"]
    assert (A["residue"],A["period"],A["exact"])==(B["residue"],B["period"],B["exact"])
    inverse=tuple(int(v) for v in gamma(vals[:-1],-1,1,future=True))
    if M:inverse=tuple(v%M for v in inverse)
    assert inverse==tuple(r.value for r in reports)
    return dict(original=reports,derived=derived,dependencies=tuple(tuple(r.mark for r in reports[i:]) for i in range(m+1)),
                inverse=inverse,edge_bank=A,state_bank=B)
