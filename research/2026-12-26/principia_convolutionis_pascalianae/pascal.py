"""Recursive graded Pascal/Oily convolution, Gamma cut transport, mixed ports.
All arithmetic exact; reference ensembles and comparator signals declared.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("pascal_ptx", HERE.parent/"principia_potestatis_spectralis/potestas.py")
P=importlib.util.module_from_spec(sp);sp.loader.exec_module(P)
RX,R,I,CC,CT,Q=P.RX,P.R,P.I,P.CC,P.CT,P.Q

def grade_conv(left,right,m):
    """Coefficient dictionaries indexed by rank then carry; first left."""
    out={}
    for i,a in left.items():
        for j,b in right.items():
            z=out.setdefault(i+j,Counter())
            for c,x in a.items():
                for d,y in b.items():z[3**j*c+2**m*d]+=x*y
    return out

@lru_cache(None)
def hierarchy(n):
    if type(n) is not int or n<0:raise ValueError("finite duration")
    if n==0:return {0:Counter({0:1})}
    if n==1:return {0:Counter({0:1}),1:Counter({1:1})}
    m=n//2
    return grade_conv(hierarchy(m),hierarchy(n-m),m)

def full_marks(n,h):
    return Counter({(n,k,c):v for k,row in h.items() for c,v in row.items() if v})

def cut_law(m,n,k):
    if not 0<=k<=m+n:raise ValueError("rank")
    out={i:F(comb(m,i)*comb(n,k-i),comb(m+n,k)) for i in range(max(0,k-n),min(k,m)+1)}
    assert sum(out.values())==1
    return out

def seam(left,right):
    m,i,c=left;n,j,d=right
    A,k,C=P.star(left,right)
    p2,p3=2**m,3**j
    h2,r2=divmod(c,p2);h3,r3=divmod(d,p3)
    low=p3*r2+p2*r3;high=h2+h3
    assert C==low+p2*p3*high
    assert r2==(C*pow(p3,-1,p2))%p2 if p2>1 else r2==0
    assert r3==(C*pow(p2,-1,p3))%p3 if p3>1 else r3==0
    carry_over,low_residue=divmod(low,p2*p3)
    return dict(left=left,right=right,total=(A,k,C),binary_modulus=p2,ternary_modulus=p3,
                binary_residue=r2,ternary_residue=r3,prefix_high=h2,suffix_high=h3,
                overlap_carry=carry_over,combined_low=low_residue,
                combined_high=high+carry_over,combined_modulus=p2*p3)

def split_mark(A,k,C,m):
    if not 0<=m<=A:raise ValueError("cut")
    bits=P.recover_word(A,k,C)["bits"]
    return seam(P.mark(bits[:m]),P.mark(bits[m:]))

def replay(bits,source=None):
    A,k,C=P.mark(bits);lat=RX.parity_lattice(bits);M=2**A
    x=lat["x"] or M if source is None else source
    if type(x) is not int or x<=0 or x%M!=lat["x"]:raise ValueError("source cylinder")
    y=x;path=[x]
    for b in bits:
        assert y%2==int(b);y=RX.short_step(y);path.append(y)
    h=(x-lat["x"])//M
    assert M*y==3**k*x+C and y==lat["y"]+3**k*h
    accelerated=None
    if bits and bits[0]=="1" and y%2:
        accelerated=RX.accelerated(bits);assert CC.mark(accelerated)[:3]==(k,A,C)
    return dict(mark=(A,k,C),source=x,terminal=y,quotient=h,lattice=lat,path=path,bits=bits,
                endpoint_parity=y%2,accelerated=accelerated)

def tree(bits,source=None,split=None):
    """A balanced or caller-declared recursive cut, all actual seam states."""
    r=replay(bits,source);n=len(bits)
    if n<=1:return r
    m=n//2 if split is None else split(n)
    if not 0<m<n:raise ValueError("nontrivial cut")
    L=tree(bits[:m],r["source"],split);U=tree(bits[m:],L["terminal"],split)
    s=seam(L["mark"],U["mark"])
    assert s["total"]==r["mark"] and U["terminal"]==r["terminal"]
    return dict(**r,left=L,right=U,cut=m,seam=s)

def gamma_sew(N,s,t,q=Q):
    """Formal length-graded monoid Gamma, not raw denominator Gamma."""
    s,t,q=F(s),F(t),F(q)
    a,b,c=(CC.coefficients(v,N+1) for v in (s,t,s+t))
    # Fixed total degree. Keep signed per-cut coefficients even if sum cancels.
    weights=[a[l]*b[N-l]*q**N for l in range(N+1)]
    assert sum(weights)==c[N]*q**N
    all_marks=full_marks(N,hierarchy(N));out=Counter();cuts=[]
    for l,w in enumerate(weights):
        d=P.monoid_conv(full_marks(l,hierarchy(l)),full_marks(N-l,hierarchy(N-l)))
        assert d==all_marks
        for mark,count in d.items():out[mark]+=w*count
        cuts.append(dict(length=l,weight=w,mark_count=len(d)))
    assert all(out[z]==c[N]*q**N for z in all_marks)
    return dict(weights=weights,coefficient=c[N]*q**N,marks=out,cuts=cuts)

def multi_cut_weights(N,shapes):
    vals=tuple(map(F,shapes))
    if not vals or any(s<=0 for s in vals):raise ValueError("positive reference shapes")
    coeff=[CC.coefficients(s,N+1) for s in vals]
    denom=CC.coefficients(sum(vals),N+1)[N]
    def comp(n,k):
        if k==1:yield (n,);return
        for i in range(n+1):
            for rest in comp(n-i,k-1):yield (i,*rest)
    out={}
    for ns in comp(N,len(vals)):
        w=F(1)
        for co,n in zip(coeff,ns):w*=co[n]
        out[ns]=w/denom
    assert sum(out.values())==1
    return out

def raw_rows(x):
    if len(x)%4:raise ValueError("marked lanes")
    return [list(map(F,x[i:i+4])) for i in range(0,len(x),4)]

def gamma_integer(s,q,rows,state=None):
    """Exact integer-order chronological cut state on raw marked lanes."""
    if type(s) is not int:raise ValueError("integer order")
    q=F(q);r=len(rows[0]) if rows else len(state[0]) if state else 4
    if any(len(x)!=r for x in rows):raise ValueError("rectangular")
    size=abs(s)
    if state is None:state=[[F()]*r for _ in range(size)]
    st=[list(map(F,a)) for a in state]
    if len(st)!=size or any(len(a)!=r for a in st):raise ValueError("state shape")
    initial=[a[:] for a in st];out=[];tape=[]
    coeff=CC.coefficients(s,size+1)
    for x in rows:
        x=list(map(F,x));old=[a[:] for a in st]
        if s>0:
            y=x[:]
            for h in range(size):
                st[h]=[a+q*b for a,b in zip(y,st[h])];y=st[h][:]
        elif s<0:
            y=[sum((coeff[h]*q**h*v for h,v in enumerate(z)),F()) for z in zip(x,*st)]
            st=[x]+st[:-1]
        else:y=x[:]
        out.append(y);tape.append(dict(input=x,before=old,after=[a[:] for a in st],output=y))
    return dict(initial=initial,state=st,output=out,tape=tape)

def gamma_integer_tree(s,q,rows,state=None,split=None):
    if len(rows)<=1:return gamma_integer(s,q,rows,state)
    m=len(rows)//2 if split is None else split(len(rows))
    if not 0<m<len(rows):raise ValueError("cut")
    a=gamma_integer_tree(s,q,rows[:m],state,split)
    b=gamma_integer_tree(s,q,rows[m:],a["state"],split)
    return dict(initial=a["initial"],state=b["state"],output=a["output"]+b["output"],
                tape=a["tape"]+b["tape"],left=a,right=b,cut=m)

def gamma_cut(chart,x,s,q=Q,m=1):
    """Actual raw Gamma split, arbitrary rational order, all cross-cut terms."""
    s,q=F(s),F(q);rows=raw_rows(x);N=len(rows)
    if not 0<m<N:raise ValueError("internal cut")
    co=CC.coefficients(s,N)
    local=[];cross=[];whole=[];cross_terms=[]
    ds=chart["denominators"]
    for j in range(N):
        floor=0 if j<m else m
        a=[sum((co[j-l]*q**(j-l)*rows[l][k] for l in range(floor,j+1)),F()) for k in range(4)]
        terms=[dict(source=l,target=j,weight=co[j-l]*q**(j-l),
                    normalized=[co[j-l]*q**(j-l)*rows[l][k]/ds[4*j+k] for k in range(4)])
               for l in range(floor)]
        b=[sum((t["normalized"][k]*ds[4*j+k] for t in terms),F()) for k in range(4)]
        local.append(a);cross.append(b);whole.append([u+v for u,v in zip(a,b)]);cross_terms+=terms
    native=RX.order_raised(chart,x,s,q)
    assert [v for row in whole for v in row]==native["output"]
    anchor=RX.reciprocal_anchor(native["g"])
    if s.denominator==1:
        stream=gamma_integer_tree(int(s),q,rows)
        assert stream["output"]==whole
    else:stream=None
    return dict(local=local,seam=cross,cross_terms=cross_terms,full=whole,raw=native,anchor=anchor,stream=stream)

def hankel(s,q,n):
    if type(n) is not int or n<1:raise ValueError("positive size")
    co=CC.coefficients(s,2*n)
    return [[co[i+j+1]*F(q)**(i+j+1) for j in range(n)] for i in range(n)]

def minimum_depth(A,k,e):
    if type(e) is not int or not 0<=e<=A:raise ValueError("binary aperture")
    lo,hi=P.carry_range(A,k);d=0
    while 2**e*3**d<=hi-lo:d+=1
    return d

def crt_carry(A,k,e,d,r2,r3):
    if type(e) is not int or type(d) is not int or not 0<=e<=A or d<0:raise ValueError("aperture")
    p,q=2**e,3**d;lo,hi=P.carry_range(A,k)
    if p*q<=hi-lo:raise ValueError("insufficient mixed aperture")
    r=r2%p
    if q>1:r+=p*((r3-r)*pow(p,-1,q)%q)
    C=lo+(r-lo)%(p*q)
    if C>hi:raise ValueError("carry interval")
    return C

def ternary_tree(node,d,src):
    """Same-source masked comparison; ternary aperture descends into prefix.
    Every discarded high quotient is recorded, even at zero aperture."""
    A,k,C=node["mark"];q=3**d
    r=CT.masked_ternary(src["R"],C,q) if d else 0
    h,r0=divmod(C,q);assert r==r0
    if "left" not in node:return dict(mark=node["mark"],depth=d,residue=r,quotient=h)
    left,right=node["left"],node["right"];m,i,c=left["mark"];n,j,z=right["mark"]
    l=ternary_tree(left,max(d-j,0),src);u=ternary_tree(right,d,src)
    predicted=(3**j*l["residue"]+2**m*u["residue"])%q
    assert predicted==r
    if d:
        assert (CT.masked_ternary(src["R"],3**j*c,q)+CT.masked_ternary(src["R"],2**m*z,q))%q==r
    high,low=divmod(3**j*c+2**m*z,q);assert (high,low)==(h,r)
    return dict(mark=node["mark"],depth=d,residue=r,quotient=h,left=l,right=u,
                prefix_scale=3**j,suffix_scale=2**m)

def binary_tree(node,e):
    """Exact algebraic dual recursion on the supplied marks, not new source observations."""
    A,k,C=node["mark"];p=2**e;h,r=divmod(C,p)
    if "left" not in node:return dict(mark=node["mark"],depth=e,residue=r,quotient=h)
    left,right=node["left"],node["right"];m,i,c=left["mark"];n,j,z=right["mark"]
    l=binary_tree(left,e);u=binary_tree(right,max(e-m,0))
    assert (3**j*l["residue"]+2**m*u["residue"])%p==r
    return dict(mark=node["mark"],depth=e,residue=r,quotient=h,left=l,right=u)

def mixed_port(bits,e,source=None):
    node=tree(bits,source);A,k,C=node["mark"];d=minimum_depth(A,k,e)
    p=2**e;seed_residue=node["source"]%p;r2=(-3**k*seed_residue)%p
    binary=binary_tree(node,e);assert binary["residue"]==r2
    src=RX.source_port(d) if d else None
    ternary=ternary_tree(node,d,src);r3=ternary["residue"]
    recovered=crt_carry(A,k,e,d,r2,r3)
    word=P.recover_word(A,k,recovered);assert word["bits"]==bits
    x=F(2**A*node["terminal"]-recovered,3**k);assert x==node["source"]
    return dict(tree=node,binary_depth=e,binary_seed_residue=seed_residue,binary_carry_residue=r2,binary=binary,
                ternary_depth=d,ternary_only_depth=minimum_depth(A,k,0),source_port=src,ternary=ternary,
                recovered_carry=recovered,recovered_word=word["bits"],recovered_source=int(x))

def reference(n):
    """Uniform parity-word reference, not a selected integer orbit."""
    h=hierarchy(n);mass=2**n
    rank=tuple(sum(h[k].values()) for k in range(n+1))
    assert rank==tuple(comb(n,k) for k in range(n+1))
    mean_multiplier=sum(F(rank[k]*3**k,2**(2*n)) for k in range(n+1))
    mean_intercept=F(sum(c*v for row in h.values() for c,v in row.items()),2**(2*n))
    assert mean_multiplier==1 and mean_intercept==F(n,4)
    tilt=tuple(F(rank[k]*3**k,4**n) for k in range(n+1))
    assert sum(tilt)==1
    return dict(n=n,rank=rank,mean_multiplier=mean_multiplier,mean_intercept=mean_intercept,
                tilted_rank=tilt)

def end_to_end(J,blocks,s,e,q=Q):
    """Native declared multi-hot Gamma, recursive Oily, mixed same-source port."""
    v=P.gamma_probe(J,blocks,s,q,rank_tape=4*abs(F(s)*F(q))>1)
    chart=v["chart"];x=v["coefficients"]
    cut=gamma_cut(chart,x,s,q,max(1,len(blocks)//2))
    assert cut["raw"]["output"]==v["transport"]["output"]
    bits="".join(v["decode"]["blocks"])
    p=mixed_port(bits,e,source=v["chronology"]["source"])
    assert p["recovered_carry"]==v["chronology"]["C"] and p["tree"]["terminal"]==v["chronology"]["terminal"]
    return dict(gamma=v,cut=cut,port=p)
