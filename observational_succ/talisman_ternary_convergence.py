"""Virtual-pole ledger and finite primitive-aperture merger certificates.

Static source-only block construction from the universal residue permutation.
No forward orbit, native valuation routine, or stopping hint is an input.
Finite observation, finite cap exit/repetition, and root merger are distinct.
"""
from fractions import Fraction as F
from observational_succ.talisman_ternary_intertextion import (
    address, polynomial_carry, ternary_form, window_table,
)


def carrier_prefix(x, L, width=8):
    """Recover the complete microclock bit ledger from -3*x modulo 2**L.

    Each window has exact integer residual D=-3*y, not merely a residue.
    The 3-adic denominator is retained by multiplying by 3**m.
    """
    if type(x) is not int or x<1 or type(L) is not int or L<0 or not 1<=width<=12:
        raise ValueError("positive integer, finite window horizon")
    D=-3*x;P=H=1;C=0;E=[];rows=[];offset=0
    while offset<L:
        l=min(width,L-offset);p=2**l
        r=D%p;es=window_table(l)[r];m=len(es);h=3**m
        c=polynomial_carry(es);w=F(3*c,h)
        d,rem=divmod(h*D-3*c,p)
        assert rem==0 and d<0 and d%3==0
        assert F(D)==w+F(p,h)*d
        y=-d//3
        assert p*y==h*(-D//3)+c
        rows.append(dict(mark=address((58,x,L,offset)),offset=offset,width=l,modulus=p,
                         incoming=D,residue=r,local=es,count=m,normalized_carry=w,
                         gamma=(p,h,c),outgoing=d,endpoint=y))
        E.extend(offset+e for e in es)
        C=h*C+P*c;P*=p;H*=h;D=d;offset+=l
        assert P*(-D//3)==H*x+C
    assert polynomial_carry(E)==C
    return dict(origin=x,horizon=L,width=width,positions=tuple(E),gamma=(P,H,C),
                residual=D,endpoint=-D//3,windows=tuple(rows))


def split(z):
    if not z:return None
    if z<0:raise ValueError("nonnegative rail")
    a=b=0;u=z
    while u%2==0:a+=1;u//=2
    while u%3==0:b+=1;u//=3
    return (a,b,u)


def adelic_rank(t,A,i):
    """Exact real x 2-adic x 3-adic product of normalized rank."""
    Q=F(2**A,3**i);v=Q*t
    if t==0:return dict(real=v,v2=None,v3=None,norm2=F(0),norm3=F(0),primitive=0)
    b,d,u=split(t);v2=A+b;v3=d-i
    n2=F(2)**(-v2);n3=F(3)**(-v3)
    assert v*n2*n3==u
    return dict(real=v,v2=v2,v3=v3,norm2=n2,norm3=n3,primitive=u)


def primitive_pair(x,y):
    A=tuple(split(z) for z in (x-1,x+1,y-1,y+1))
    M=max(z[2] for z in A if z)
    assert F(x-1,8)<=M<=F(3*(x+1),4)
    return M,A


def virtual_ledger(x,n,width=8,forms=True):
    """N accelerated clocks from one prescribed static microclock aperture.

    L=floor(log2(x))+2*n+1 contains the next odd event at A_n.
    The raw root pattern is retained, not silently cut or padded by oracle.
    """
    if type(x) is not int or x<1 or x%2==0 or type(n) is not int or n<0:
        raise ValueError("positive odd source, nonnegative horizon")
    L=x.bit_length()+2*n
    T=carrier_prefix(x,L,width);E=T["positions"]
    assert len(E)>=n+1 and E[0]==0
    A=E[:n+1];word=tuple(b-a for a,b in zip(A,A[1:]))
    P=H=1;C=D=0;z=(x-1)//2;states=[];rows=[]
    for i in range(n+1):
        y,rem=divmod(H*x+C,P)
        assert rem==0 and y>0 and y%2==1 and P==2**A[i]
        t=(y-1)//2
        assert D==(C+H-P)//2 and P*t==H*z+D
        r=(P-C)*pow(H,-1,2*P)%(2*P)
        s,rem=divmod(H*r+C,P);assert rem==0 and 1<=s<2*H
        q=z//P;rho=(r-1)//2;sigma=(s-1)//2
        assert z==rho+P*q and t==sigma+H*q
        Q=F(P,H);W=Q*y;B=2*Q*t
        assert B==x-1+F(2*D,H)==x-r+Q*(s-1)
        state=dict(mark=address((59,x,i)),clock=i,micro=A[i],x=y,rank=t,
                   gamma=(P,H,C),rank_carry=D,normalized_rank_carry=F(D,H),
                   Q=Q,W=W,B=B,source_rep=r,target_rep=s,source_rank_residue=rho,
                   ternary_rank_residue=sigma,rank_quotient=q,
                   source_unspent=x-r,canonical_budget=Q*(s-1),
                   residuals=(adelic_rank(t,A[i],i),adelic_rank(t+1,A[i],i)))
        if forms:
            state["source_form"]=ternary_form(z)
            state["target_form"]=ternary_form(t)
            state["target_aperture"]=ternary_form(t,depth=i)
            assert state["target_aperture"]["atom"]["value"]==int(q==0)
        states.append(state)
        if i==n:break
        a=word[i];d=2-2**(a-1)
        rows.append(dict(mark=state["mark"],clock=i,a=a,rank_drive=d,rank_delta=Q*F(d,3),
                         pressure=Q/3,minus=Q*F(4-2**a,3),plus=Q*F(2**a-2,3),
                         source_purchase=2*P*(q%2**a),source_digit=q%2**a,
                         chirality="S" if y==1 else "A" if a==1 else "V" if a==2 else "D+" if a%2 else "D-"))
        C=3*C+P;D=3*D+P*d;H*=3;P*=2**a
    for i,row in enumerate(rows):
        u,v=states[i:i+2];M,rails=primitive_pair(u["x"],v["x"])
        assert M==max(r["primitive"] for st in (u,v) for r in st["residuals"])
        row.update(source=u["x"],target=v["x"],rails=rails,pair_max=M,Y=F(1,M),energy=u["B"]/M)
        assert v["B"]-u["B"]==row["minus"]==2*row["rank_delta"]
        assert v["W"]-u["W"]==row["pressure"]
        assert v["source_rep"]-u["source_rep"]==row["source_purchase"]
        assert v["canonical_budget"]-u["canonical_budget"]==row["source_purchase"]+row["minus"]
    assert states[-1]["B"]==x-1+sum(row["minus"] for row in rows)
    root=next((i for i,s in enumerate(states) if s["x"]==1),None)
    exhaust=next((i for i,s in enumerate(states) if s["rank_quotient"]==0),None)
    if n>=z.bit_length():assert exhaust is not None
    return dict(origin=x,n=n,window_horizon=L,word=word,carrier=T,
                states=tuple(states),rows=tuple(rows),source_exhaustion=exhaust,
                first_root=root,source_depth=z.bit_length())


def root_template(L):
    return tuple(range(0,L,2))


def root_aperture(x,K,width=8):
    """Root agreement at sufficient bits + *actual* primitive cap."""
    if type(K) is not int or K<1 or x<1 or x%2==0:raise ValueError("positive cap/odd source")
    L=(8*K).bit_length();T=carrier_prefix(x,L,width)
    match=T["positions"]==root_template(L)
    edge=virtual_ledger(x,1,width,False)["rows"][0];M=edge["pair_max"]
    assert match==(x%2**L==1)
    if M<=K:assert match==(x==1)
    return dict(origin=x,cap=K,L=L,match=match,cap_holds=M<=K,pair_max=M,
                root=x==1,carrier=T,edge=edge)


def classify_cap(start,vertices,roof):
    """Terminal / cap exit / non-root repeat, with explicit path."""
    y=start;seen={};path=[]
    while True:
        if y==1:kind="ROOT";cycle=();break
        if y>roof or not vertices[y]["allowed"]:kind="CAP_EXIT";cycle=();break
        if y in seen:kind="CYCLE";cycle=tuple(path[seen[y]:]);break
        seen[y]=len(path);path.append(y);y=vertices[y]["target"]
    return dict(origin=start,kind=kind,accepted=len(path),boundary=y,path=tuple(path),cycle=cycle)


def capped_graph(K,width=8):
    """Complete finite primitive-aperture graph, built with static windows.

    A non-root source with M<=K has x<=8K+1. Exits and cycles
    are separate outcomes, not treated as root mergers.
    """
    if type(K) is not int or K<1:raise ValueError("positive primitive cap")
    B=8*K+1;vertices={};results={}
    for x in range(1,B+1,2):
        t=virtual_ledger(x,1,width,False);row=t["rows"][0]
        vertices[x]=dict(x=x,target=row["target"],a=row["a"],M=row["pair_max"],
                         rails=row["rails"],Y=row["Y"],gamma=t["states"][1]["gamma"],
                         rank_carry=t["states"][1]["rank_carry"],
                         windows=t["carrier"]["windows"],allowed=row["pair_max"]<=K)
    for x in vertices:
        r=classify_cap(x,vertices,B)
        assert r["accepted"]<=4*K
        results[x]=r
    counts={s:sum(r["kind"]==s for r in results.values()) for s in ("ROOT","CAP_EXIT","CYCLE")}
    return dict(cap=K,roof=B,coarse_horizon=4*K,
                exact_horizon=max(r["accepted"] for r in results.values()),
                counts=counts,vertices=tuple(vertices.values()),outcomes=tuple(results.values()))
