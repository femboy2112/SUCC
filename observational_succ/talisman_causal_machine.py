"""Native Collatz bumper suspension; Gamma word code and signed compensation.

The discharge first return is partial. No assumption of eventual discharge,
global primitive budget, or nontrivial cycle exclusion is made.
"""
from fractions import Fraction as F
from collections import Counter, defaultdict
from math import prod
from observational_succ.talisman_primitive_compensation import (
    edge, rail_state, native_compensation, joint_zappa, alias, v2, odd_arrow,
    nat_address,
)

def sector(x):
    odd_arrow(x)
    if x==1:return "S"
    return "A" if x%4==3 else "V" if x%8==1 else "D"

def chiral_sector(x):
    """Coarsest live refinement resolving prevailing ternary output rail."""
    t=sector(x)
    if t!="D":return t
    a,_=odd_arrow(x)
    return "D+" if a%2 else "D-"

def gamma_word(word):
    w=tuple(word)
    if any(type(a) is not int or a<1 for a in w):raise ValueError("positive valuation word")
    P=H=1;C=0;rows=[]
    for i,a in enumerate(w):
        C=3*C+P;P*=2**a;H*=3
        rows.append((nat_address((41,i)),i+1,P,H,C))
    return dict(n=len(w),A=sum(w),P=P,H=H,C=C,word=w,rows=tuple(rows))

def decode_gamma(n,A,C):
    """Lossless valuation word from length, total valuation, affine carry."""
    if any(type(z) is not int for z in (n,A,C)) or n<0 or A<n:
        raise ValueError("Gamma domain")
    if n==0:
        if (A,C)!=(0,0):raise ValueError("nonidentity empty word")
        return ()
    w=[]
    for m in range(n,1,-1):
        d=C-3**(m-1)
        if d<=0:raise ValueError("invalid suffix carry")
        a=v2(d)
        if a<1 or A-a<m-1:raise ValueError("invalid letter")
        w.append(a);A-=a;C=d//2**a
    if C!=1 or A<1:raise ValueError("invalid final carry")
    w.append(A)
    return tuple(w)

def compose_gamma(G,H):
    """Execute G, then H. Marks and words remain in the result."""
    C=H["H"]*G["C"]+G["P"]*H["C"]
    T=gamma_word(G["word"]+H["word"])
    assert (T["P"],T["H"],T["C"])==(G["P"]*H["P"],G["H"]*H["H"],C)
    return T

def cylinder(G):
    """Complete positive odd input class for exact word, no terminal oracle."""
    P=G["P"];H=G["H"];C=G["C"];m=2*P
    r=(P-C)*pow(H,-1,m)%m
    assert r%2==1
    return dict(residue=r,modulus=m)

def check_word(x,w):
    y=x;out=[x];letters=[]
    for wanted in w:
        a,z=odd_arrow(y)
        if a!=wanted:raise ValueError("word not admissible")
        letters.append(a);y=z;out.append(y)
    G=gamma_word(letters);assert G["P"]*y==G["H"]*x+G["C"]
    return tuple(out)

def macro_plan(x):
    """Exact first complete homogeneous run or one D arrow; S fixed."""
    t=sector(x)
    if t=="S":return dict(source=x,kind=t,turns=1,target=1,exit="SS",word=(2,))
    if t=="A":
        p=v2(x+1);k=p-1;B=(x+1)//2**p
        y=2*3**k*B-1;w=(1,)*k
        h=v2(3**k*B-1);assert sector(y)==("D" if h==1 else "V")
        detail=dict(depth=p,mantissa=B,exit_depth=h+1)
    elif t=="V":
        b=v2(x-1);k=(b-1)//2;U=(x-1)//2**b
        y=1+2**(b-2*k)*3**k*U;w=(2,)*k
        assert sector(y)==("A" if b%2 else "D")
        detail=dict(depth=b,mantissa=U,exit_depth=b-2*k)
    else:
        U=(x-1)//4;k=1;m=v2(3*U+1)
        y=(3*U+1)//2**m;w=(2+m,)
        detail=dict(mantissa=U,discharge=m)
    G=gamma_word(w);assert G["P"]*y==G["H"]*x+G["C"]
    return dict(source=x,kind=t,turns=k,target=y,exit=t+sector(y),word=w,detail=detail,gamma=G)

def av_source(k,l,exit="A",shift=0):
    """Complete A->V->A/D source family (l=0 allows A->D)."""
    if type(k) is not int or k<1 or type(l) is not int or l<0 or exit not in ("A","D") or (exit=="A" and l<1) or type(shift) is not int or shift<0:
        raise ValueError("positive growth length, legal exit")
    t=2*l+(exit=="D");m=2**(t+1)
    B=((1+2**t)*pow(3**k,-1,m))%m+shift*m
    x=2**(k+1)*B-1;A=macro_plan(x)
    assert A["turns"]==k and A["kind"]=="A" and v2(3**k*B-1)==t
    if l:
        V=macro_plan(A["target"]);assert V["kind"]=="V" and V["turns"]==l and sector(V["target"])==exit
        y=V["target"]
    else:
        assert sector(A["target"])=="D";y=A["target"]
    C=(3**k*B-1)//2**t
    assert y==1+2**(1+t-2*l)*3**l*C
    G=gamma_word((1,)*k+(2,)*l)
    assert G["P"]*y==G["H"]*x+G["C"]
    # A then V: if H/P<1, offset is <2 minus the decrease;
    # odd endpoints make any positive increment at least 2.
    assert (y>x)==(G["H"]>G["P"])
    return dict(seed=x,target=y,k=k,l=l,exit=exit,mantissa=B,modulus=m,carry_core=C,gamma=G,
                growth=y>x,displacement=y-x)

def av_return(x):
    if sector(x)!="A":raise ValueError("A section")
    A=macro_plan(x);z=A["target"];k=A["turns"];B=A["detail"]["mantissa"]
    t=v2(3**k*B-1);l=t//2;exit="D" if t%2 else "A"
    m=2**(t+1);res=av_source(k,l,exit)
    shift=(B-res["mantissa"])//m
    R=av_source(k,l,exit,shift)
    assert R["seed"]==x and sector(R["target"])==exit
    if exit=="A":
        y=R["target"];p=v2(y+1);C=R["carry_core"]
        assert 2**(p-1)*((y+1)//2**p)==1+3**l*C
        assert vp3_checked(C)==0
        R.update(return_depth=p,return_mantissa=(y+1)//2**p)
    return R

def vp3_checked(x):
    n=0
    while x%3==0:x//=3;n+=1
    return n

def motif_repeats(x,word):
    G=gamma_word(word)
    if G["n"]==0:raise ValueError("nonempty motif")
    odd_arrow(x)
    D=(G["P"]-G["H"])*x-G["C"]
    if D==0:
        assert G["P"]>G["H"] and x==G["C"]//(G["P"]-G["H"])
        assert check_word(x,G["word"])[-1]==x
        count=None
    else:
        count=(v2(D)-1)//G["A"]
        assert count>=0
    return dict(seed=x,gamma=G,defect=D,repeat_count=count)

def adjacent_swap(w,i):
    w=tuple(w)
    if not 0<=i<len(w)-1:raise ValueError("swap index")
    v=w[:i]+(w[i+1],w[i])+w[i+2:]
    A=gamma_word(w);B=gamma_word(v)
    delta=3**(len(w)-i-2)*2**sum(w[:i])*(2**w[i]-2**w[i+1])
    assert A["C"]-B["C"]==delta and (A["P"],A["H"])==(B["P"],B["H"])
    return dict(before=A,after=B,index=i,signed_carry=delta)

def block_data(T,i,j,plan):
    E=T["edges"][i:j];m=j-i
    x=T["states"][i]["x"];y=T["states"][j]["x"]
    w=tuple(z["letter"] for z in E);G=gamma_word(w)
    assert decode_gamma(G["n"],G["A"],G["C"])==w and G["P"]*y==G["H"]*x+G["C"]
    assert w==plan["word"][:m]
    complete=m==plan["turns"]
    if complete:assert y==plan["target"]
    kind=plan["kind"];h=sum(z["source"]["x"]-1 for z in E)
    formula=2*(y-x)-2*m if kind=="A" else 4*(x-y) if kind=="V" else x-1 if kind=="D" else 0
    assert h==formula
    raw=sum(z["pair_max"] for z in E);stopped=sum(T["primitive"][i:j])
    assert 8*raw>=h
    live=tuple(z for z in E if z["live"]);n=len(live);pair=None
    if n:
        R=tuple(sum(T[t][i:j]) for t in ("rminus","rplus"))
        S=tuple(sum(z[t]["ternary_loss"] for z in live) for t in ("minus","plus"))
        A=live[0]["source"];B=live[-1]["target"];U=A["minus"][2]*A["plus"][2];V=B["minus"][2]*B["plus"][2]
        corr=prod((z["joint"]["correction"] for z in live),start=F(1))
        assert corr==F(2)**sum(R)*F(3)**(-sum(S))*F(V,U)
        assert R==(sum(z["letter"] for z in live)+B["minus"][0]-A["minus"][0],
                   sum(z["letter"] for z in live)+B["plus"][0]-A["plus"][0])
        pair=dict(turns=n,recharge=R,loss=S,cofactor=(U,V),ratio=F(V,U),correction=corr)
    return dict(mark=nat_address((42,i)),start=i,end=j,turns=m,kind=kind,form=chiral_sector(x),complete=complete,
                source=x,target=y,exit=kind+sector(y),plan=plan,gamma=G,
                raw_marks=tuple(z["mark"] for z in E),raw_area=h,formula=formula,
                displacement=y-x,raw_exposure=raw,stopped_exposure=stopped,compensation=pair)

def machine(x,n):
    """Exact clock suspension over blocks, including partial end + steady."""
    if type(n) is not int or n<1:raise ValueError("positive raw turns")
    T=native_compensation(x,n);blocks=[];i=0;G=gamma_word(())
    while i<n:
        plan=macro_plan(T["states"][i]["x"])
        # combine the steady suffix only as a marked terminal block
        if plan["kind"]=="S":
            plan=dict(plan,turns=n-i,word=(2,)*(n-i))
        j=min(n,i+plan["turns"]);B=block_data(T,i,j,plan)
        G=compose_gamma(G,B["gamma"]);blocks.append(B);i=j
        raw=T["gamma"][j-1]["raw"]
        assert (G["P"],G["H"],G["C"])==raw[2:5]
    area=sum(B["raw_area"] for B in blocks)
    exposure=sum(B["raw_exposure"] for B in blocks)
    assert area==sum(z["x"]-1 for z in T["states"][:-1])
    assert exposure==sum(z["pair_max"] for z in T["edges"])
    C=tuple(B["compensation"] for B in blocks if B["compensation"])
    if C:
        assert all(a["cofactor"][1]==b["cofactor"][0] for a,b in zip(C,C[1:]))
        ratio=prod((a["ratio"] for a in C),start=F(1))
        assert ratio==F(C[-1]["cofactor"][1],C[0]["cofactor"][0])
        R=tuple(sum(a["recharge"][l] for a in C) for l in (0,1));S=tuple(sum(a["loss"][l] for a in C) for l in (0,1))
        assert R==(sum(T["rminus"]),sum(T["rplus"]))
        assert prod((a["correction"] for a in C),start=F(1))==F(2)**sum(R)*F(3)**(-sum(S))*ratio
    else:R=S=(0,0);ratio=F(1)
    forms=("A","V","D+","D-")
    counts={a:{b:0 for b in forms} for a in forms};boundary=[]
    for B in blocks:
        if not B["complete"]:continue
        a=B["form"];b=chiral_sector(B["target"])
        if a in forms and b in forms:counts[a][b]+=1
        else:boundary.append((B["mark"],a,b))
    return dict(source=T,blocks=tuple(blocks),gamma=G,area=area,exposure=exposure,
                chiral_matrix=counts,chiral_boundary=tuple(boundary),
                stopped_exposure=sum(T["primitive"]),recharge=R,loss=S,primitive_ratio=ratio,
                transitions=dict(Counter(B["exit"] for B in blocks if B["complete"])),
                merger=T["first_merger"])

def bumper_return(x,max_blocks):
    """Partial first return from D, absorbing merger, or explicit pending cap."""
    if sector(x)!="D" or type(max_blocks) is not int or max_blocks<1:
        raise ValueError("D section and positive block cap")
    y=x;n=0;plans=[]
    for _ in range(max_blocks):
        p=macro_plan(y);plans.append(p);y=p["target"];n+=p["turns"]
        if sector(y) in ("D","S"):break
    result=machine(x,n)
    assert result["source"]["states"][-1]["x"]==y
    return dict(status="return" if sector(y)=="D" else "merger" if y==1 else "pending",
                source=x,target=y,turns=n,plans=tuple(plans),machine=result)

def block_zappa(T,M):
    """Same raw chronological cohort, exact within/cross and block lag debt."""
    Z=joint_zappa(T["source"],M);n=len(Z["marks"])
    blocks=T["blocks"];owner={i:b for b,B in enumerate(blocks) for i in range(B["start"],B["end"])}
    assert set(owner)==set(range(n))
    mark={m:i for i,m in enumerate(Z["marks"])};events=[];by_form={s:defaultdict(lambda:[F(0)]*3) for s in (0,1,2)}
    lanes={s:{a:[F(0)]*3 for a in ("within","cross","excluded","within_excluded","cross_excluded","coarse","coarse_debt")} for s in (0,1,2)}
    for p in Z["pairs"]:
        i,j=map(mark.__getitem__,p["marks"]);g=owner[j]-owner[i];h=p["lag"]
        assert h==j-i
        kind="within" if g==0 else "cross";forms=(blocks[owner[i]]["form"],blocks[owner[j]]["form"])
        events.append(dict(pair=p,blocks=(owner[i],owner[j]),forms=forms,raw_lag=h,block_lag=g,kind=kind))
        for s,L in lanes.items():
            for l,z in enumerate(p["current"]):
                v=F(z,abs(h)**s);L[kind][l]+=v;by_form[s][forms][l]+=v
                if p["excluded"]:L["excluded"][l]+=v;L[kind+"_excluded"][l]+=v
                if g:
                    c=F(z,abs(g)**s);L["coarse"][l]+=c;L["coarse_debt"][l]+=v-c
    for s,L in lanes.items():
        for l in range(3):
            assert L["within"][l]+L["cross"][l]==Z["spectrum"][s][l]
            assert L["excluded"][l]==Z["excluded"][s][l]==L["within_excluded"][l]+L["cross_excluded"][l]
            assert L["within"][l]+L["coarse"][l]+L["coarse_debt"][l]==Z["spectrum"][s][l]
            assert sum(v[l] for v in by_form[s].values())==Z["spectrum"][s][l]
    return dict(native=Z,owner=tuple(owner.items()),events=tuple(events),spectra=lanes,
                form_spectra={s:tuple(sorted((k,tuple(v)) for k,v in B.items())) for s,B in by_form.items()})


def delayed_discharge(k,l,m):
    """Actual D origin followed by >=m complete A/V pairs, no D inside.
    Moving-source family; not an infinite fixed-source escape.
    """
    if any(type(z) is not int or z<1 for z in (k,l,m)):raise ValueError("positive clock data")
    motif=(1,)*k+(2,)*l
    w=motif*m+(1,) # final letter certifies last V exit really A
    G=gamma_word(w);C=cylinder(G);y=C["residue"]
    if y%3==0:y+=C["modulus"]
    a=4 if y%3==1 else 3
    x=(2**a*y-1)//3
    assert odd_arrow(x)==(a,y) and sector(x)=="D"
    R=bumper_return(x,1+2*m)
    assert R["status"]=="pending" and R["turns"]==1+m*(k+l)
    assert R["target"]==check_word(y,w)[-2] and sector(R["target"])=="A"
    cert=motif_repeats(y,motif)
    assert cert["repeat_count"] is None or cert["repeat_count"]>=m
    return dict(seed=x,first=y,motif=motif,repetitions=m,certificate=cert,return_prefix=R)
