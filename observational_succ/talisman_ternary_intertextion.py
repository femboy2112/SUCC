"""Standalone source-only ternary Borwein / Gamma carry construction.

The ternary solver uses local digit carries and finite discrete-log lifts.
The coupled solver joins high exponents selected by ternary blocks to a
universal dyadic carrier residue table (never a forward orbit).
No native Collatz imports; no unbounded stopping claim.
"""
from fractions import Fraction as F
from functools import lru_cache
import json
import sys

def address(parts):
    def pair(a,b):
        t=a+b;return t*(t+1)//2+b
    v=0
    for a in reversed(parts):v=pair(a,v)
    return pair(len(parts),v)

def digits(z,b=3,k=None):
    if type(z) is not int or z<0 or b<2:raise ValueError("natural radix domain")
    out=[]
    while z:
        z,d=divmod(z,b);out.append(d)
    if k is not None:
        if k<0:raise ValueError("depth")
        out=(out+[0]*k)[:k]
    return tuple(out)

def radical(ds,b=3):
    return sum((F(d,b**(i+1)) for i,d in enumerate(ds)),F(0))

def ternary_form(z,probe=None,depth=None):
    """Exact half-open cylinder and paid-grid atom for natural rank z."""
    if probe is None:probe=z
    D=digits(z);E=digits(probe)
    k=len(D) if depth is None else depth
    if k<0:raise ValueError("negative depth")
    ds=digits(z,3,k);rho=z%3**k
    ell=radical(ds);eta=radical(E);lam=F(1,3**k);eps=F(1,3**max(k,len(E)))
    widths=tuple(eps*(F(1,3**i)-F(1,3**(i+1))) for i in range(k))+(eps*lam,)
    assert sum(widths)==eps
    assert (ell/eps).denominator==(eta/eps).denominator==1
    def selector(h):
        v=int(ell<=eta<ell+h)
        if v:assert eta+eps<=ell+h
        else:assert eta+eps<=ell or eta>=ell+h
        return dict(value=v,width=h,phase=eta+eps/2-(ell+h/2),support=(eta,eta+eps))
    C=selector(lam);atom=selector(eps)
    assert C["value"]==int(probe%3**k==rho)
    assert atom["value"]==int(probe==rho)
    return dict(rank=z,probe=probe,digits=D,prefix=ds,depth=k,rho=rho,
                lower=ell,coordinate=eta,lambda_=lam,grid=eps,widths=widths,
                cylinder=C,atom=atom)

@lru_cache(None)
def log2_ternary(residue,k):
    """Unique discrete log modulo 2*3^(k-1), one ternary digit at a time."""
    if k<1:raise ValueError("positive precision")
    residue%=3**k
    if residue%3==0:raise ValueError("not a ternary unit")
    a=0 if residue%3==1 else 1;period=2
    lifts=[(1,a,period)]
    for j in range(1,k):
        m=3**(j+1)
        matches=[a+t*period for t in range(3) if pow(2,a+t*period,m)==residue%m]
        assert len(matches)==1
        a=matches[0];period*=3;lifts.append((j+1,a,period))
    return a,period,tuple(lifts)

@lru_cache(None)
def window_table(L):
    """Universal dyadic carrier residue -> sorted exponents below L.

    For S={e_i}, h(S)=sum 3^(-i)*2^e_i modulo 2^L. Distinct first
    differing bit proves this is a permutation of ALL 2^L residues.
    Entire table is independent of origin, horizon and terminal carry.
    """
    if not 1<=L<=12:raise ValueError("dyadic window 1..12")
    M=2**L;inv=pow(3,-1,M);table=[None]*M
    for mask in range(M):
        E=tuple(i for i in range(L) if mask&(1<<i))
        r=sum(pow(inv,j,M)*2**e for j,e in enumerate(E))%M
        assert table[r] is None
        table[r]=E
    assert all(v is not None for v in table)
    return tuple(table)

def window_decode(k,b,C,L=8):
    """Exact carrier membership via bulk modular residues, not step decoding.

    Exponents may begin above zero; callers enforce full Gamma e_0=0.
    Record every modular lookup including empty windows.
    """
    if k<0 or b<0 or C<0: return dict(exps=None,windows=())
    E=[];rows=[];offset=0
    while k and b:
        l=min(L,b);M=2**l
        r=C*pow(3,-(k-1),M)%M
        es=window_table(l)[r];nr=len(es)
        if nr>k:return dict(exps=None,windows=tuple(rows))
        v=sum(3**(k-1-i)*2**e for i,e in enumerate(es))
        d=C-v
        assert d%M==0
        rows.append(dict(k=k,b=b,C=C,offset=offset,L=l,residue=r,local=es,removed=v,next=d//M))
        if d<0:return dict(exps=None,windows=tuple(rows))
        E.extend(offset+e for e in es);C=d//M;k-=nr;b-=l;offset+=l
        if k>b:return dict(exps=None,windows=tuple(rows))
    return dict(exps=tuple(E) if k==C==0 else None,windows=tuple(rows))

def polynomial_carry(E):
    n=len(E);return sum(3**(n-1-i)*2**e for i,e in enumerate(E))

def carry_chain(x,n,A,E):
    """Construct local Borwein constraints for a selected static word."""
    E=tuple(E)
    if n==0:
        if x!=1 or A or E:raise ValueError("empty root only")
        return dict(n=0,A=0,Q=1,R=0,target=0,rows=(),exps=(),word=())
    if (len(E)!=n or E[0]!=0 or E[-1]>=A-3
        or any(a>=b for a,b in zip(E,E[1:]))):
        raise ValueError("bad first-hit exponent order")
    P,H=2**A,3**n;Q,R=divmod(P,H);target=Q-x
    if target<0:raise ValueError("negative terminal carry")
    D=digits(R,3,n);k=0;rows=[]
    for j,u in enumerate(reversed(E)):
        next_,r=divmod(k+2**u-D[j],3)
        if r or next_<0:raise ValueError("inadmissible digit")
        rows.append(dict(mark=address((56,x,n,A,j)),j=j,digit=D[j],exponent=u,power=2**u,incoming=k,outgoing=next_,
                         phase=k+2**u-D[j]-3*next_,borwein_delta=1,
                         residual=3**(n-j)*target+R//3**j-k,
                         next_residual=3**(n-j-1)*target+R//3**(j+1)-next_))
        k=next_
    if k!=target:raise ValueError("wrong final carry")
    assert polynomial_carry(E)==P-H*x
    W=tuple(b-a for a,b in zip(E,E[1:]+(A,)))
    assert W[-1]>=4 and W[-1]%2==0
    blocks=[]
    for j in range(0,n-1,2):
        one,two=rows[j:j+2];residue=(D[j]+3*D[j+1]-one["incoming"]-3*two["power"])%9
        a,period,lifts=log2_ternary(residue,2)
        assert one["exponent"]%period==a
        blocks.append(dict(j=j,residue=residue,lifts=lifts,exponent_class=a,period=period,
                           u=one["exponent"],v=two["exponent"]))
    return dict(n=n,A=A,Q=Q,R=R,target=target,ternary_digits=D,rows=tuple(rows),blocks=tuple(blocks),
                exps=E,word=W,gamma=(P,H,P-H*x))

class Limit(Exception):pass

def chain_solve(x,n,A,max_nodes=200000,ternary_rows=4,L=8):
    """Enumerate high exponent blocks by ternary digit-lift; optional join.

    ternary_rows=None means pure two-digit ternary recursion throughout.
    Otherwise join after ≥that many rows to a precomputed dyadic table.
    No current orbit state, valuation of 3x+1, or parent constructor calls.
    """
    if x<1 or x%2!=1 or n<1 or A<n+3 or max_nodes<1:
        raise ValueError("positive odd nonempty candidate")
    if ternary_rows is not None and ternary_rows<1:raise ValueError("must construct ternary prefix")
    Q,R=divmod(2**A,3**n);target=Q-x
    if target<0:return dict(status="ABSENT",nodes=0,branches=0,exps=None,join=None)
    D=digits(R,3,n);p3=[3**i for i in range(n+1)];nodes=branches=0;join=None
    @lru_cache(None)
    def visit(j,k,b):
        nonlocal nodes,branches,join
        if nodes>=max_nodes:raise Limit
        nodes+=1
        m=n-j
        if m==0:return () if k==target else None
        C=p3[m]*target+R//p3[j]-k
        if b<m or C<1 or C%2==0:return None
        lo=p3[m]-2**m;hi=p3[m-1]+2**(b-m+1)*(p3[m-1]-2**(m-1))
        if not lo<=C<=hi:return None
        if ternary_rows is not None and j>=ternary_rows:
            W=window_decode(m,b,C,L)
            if W["exps"] is not None and W["exps"][0]==0:
                join=dict(j=j,carry=k,ceiling=b,residual=C,windows=W["windows"],remaining=W["exps"])
                return tuple(reversed(W["exps"]))
            return None
        if m==1:
            if C!=1:return None
            k1,r=divmod(k+1-D[j],3)
            if r or k1!=target:return None
            return (0,)
        # Simultaneously solve two ternary rows. Given second exponent v,
        # the first exponent u is uniquely specified modulo 6.
        block=D[j]+3*D[j+1]
        vs=(0,) if m==2 else range(b-2,m-3,-1)
        for v in vs:
            residue=(block-k-3*2**v)%9
            if residue%3==0:continue
            u0,period,_=log2_ternary(residue,2)
            upper=min(b-1,(C-1).bit_length()-1)
            u=upper-(upper-u0)%period
            while u>v and u>=m-1:
                branches+=1
                k1,r=divmod(k+2**u-D[j],3)
                assert r==0
                k2,r=divmod(k1+2**v-D[j+1],3)
                assert r==0
                if k1>=0 and k2>=0:
                    ans=visit(j+2,k2,v)
                    if ans is not None:return (u,v)+ans
                u-=period
        return None
    try:
        desc=visit(0,0,A-3);status="FOUND" if desc is not None else "ABSENT"
    except Limit:desc=None;status="UNRESOLVED"
    hits=visit.cache_info().hits;visit.cache_clear()
    E=tuple(reversed(desc)) if desc is not None else None
    if E is not None:carry_chain(x,n,A,E)
    return dict(status=status,nodes=nodes,branches=branches,cache_hits=hits,exps=E,join=join)

def static_unfold(x,chain):
    """Reconstruct local suffix sources from the selected terminal form."""
    n,A=chain["n"],chain["A"];W=chain["word"]
    P=[1];H=[1];C=[0]
    for a in W:P.append(P[-1]*2**a);H.append(H[-1]*3);C.append(3*C[-1]+P[-2])
    suffix=[None]*(n+1);suffix[n]=(1,1,0)
    for i in range(n-1,-1,-1):
        p,h,c=suffix[i+1];suffix[i]=(2**W[i]*p,3*h,h+2**W[i]*c)
    states=[];rows=[]
    for i,(p,h,c) in enumerate(suffix):
        y,rem=divmod(p-c,h);assert not rem and y>0 and y%2==1
        assert P[i]*y==H[i]*x+C[i]
        assert P[-1]==P[i]*p and H[-1]==H[i]*h and C[-1]==h*C[i]+P[i]*c
        if i<n:assert y>1
        assert y==(p-c)*pow(h,-1,2*p)%(2*p)
        r=(P[i]-C[i])*pow(H[i],-1,2*P[i])%(2*P[i])
        s=(H[i]*r+C[i])//P[i];q=(x-r)//(2*P[i]);Q=F(P[i],H[i])
        assert x==r+2*P[i]*q and y==s+2*H[i]*q and 1<=s<2*H[i] and q>=0
        z=(x-1)//2;t=(y-1)//2;rho=(r-1)//2;sigma=(s-1)//2
        assert z==rho+P[i]*q and t==sigma+H[i]*q
        B=Q*(y-1);U=x-r;assert B==U+Q*(s-1)
        end=ternary_form(t,depth=i)
        assert end["rho"]==sigma and end["atom"]["value"]==int(q==0)
        states.append(dict(mark=address((57,x,i)),i=i,x=y,prefix=(P[i],H[i],C[i]),Q=Q,W=Q*y,B=B,
                           r=r,s=s,q=q,unspent=U,canonical=Q*(s-1),suffix=(p,h,c),suffix_r=y,suffix_s=1,suffix_q=0,
                           split_carry=0,source_rank=z,dyadic_rank=rho,
                           target_rank=t,ternary_rank=sigma,ternary_aperture=end,
                           ternary_integer=ternary_form(t)))
    for i,a in enumerate(W):
        b,e=states[i:i+2];Q=b["Q"];sigma=2*P[i]*(b["q"]%2**a)
        assert e["B"]-b["B"]==Q*F(4-2**a,3)
        assert e["r"]-b["r"]==sigma
        assert e["canonical"]-b["canonical"]==sigma+Q*F(4-2**a,3)
        def rail(z):
            if not z:return None
            s=t=0
            while z%2==0:z//=2;s+=1
            while z%3==0:z//=3;t+=1
            return s,t,z
        R=tuple(rail(z) for z in (b["x"]-1,b["x"]+1,e["x"]-1,e["x"]+1))
        M=max(r[2] for r in R if r is not None)
        rows.append(dict(mark=b["mark"],i=i,a=a,source=b["x"],target=e["x"],purchase=sigma,digit=b["q"]%2**a,
                         p=Q/3,minus=Q*F(4-2**a,3),plus=Q*F(2**a-2,3),
                         rails=R,pair_max=M,Y=F(1,M),E=b["B"]/M,
                         form="A" if a==1 else "V" if a==2 else "D+" if a%2 else "D-"))
    assert states[-1]["x"]==1 and states[-1]["B"]==0
    assert sum(r["purchase"] for r in rows)==x-1 and sum(r["minus"] for r in rows)==1-x
    return dict(states=tuple(states),rows=tuple(rows),source=ternary_form((x-1)//2),
                first_exhaustion=next(i for i,s in enumerate(states) if s["q"]==0))

def construct(x,max_clock=45,max_nodes=200000,ternary_rows=4,L=8):
    """Origin and finite resource/horizon bounds only. No native imports."""
    if type(x) is not int or x<1 or x%2!=1 or max_clock<0:
        raise ValueError("positive odd origin")
    source=ternary_form((x-1)//2);attempts=[]
    if x==1:
        C=carry_chain(1,0,0,())
        return dict(origin=x,status="FOUND",source=source,attempts=(),chain=C,unfold=static_unfold(x,C))
    U=F(x)+F(1,3);h=5;bands=[]
    for n in range(1,max_clock+1):
        if n>1:
            while h==x or h%3==0:h+=2
            U*=1+F(1,3*h);h+=2
        H=3**n;lo=H*x+H-2**n;hi=int(H*U)
        As=tuple(range(max(n+3,(lo-1).bit_length()),hi.bit_length()))
        bands.append(dict(n=n,lower=lo,upper=hi,exponents=As))
        for A in As:
            r=chain_solve(x,n,A,max_nodes,ternary_rows,L)
            attempts.append(dict(n=n,A=A,**r))
            if r["status"]=="FOUND":
                C=carry_chain(x,n,A,r["exps"])
                return dict(origin=x,status="FOUND",source=source,bands=tuple(bands),attempts=tuple(attempts),
                            chain=C,unfold=static_unfold(x,C),mode="pure" if ternary_rows is None else "coupled",
                            ternary_rows=ternary_rows,window=L)
    status="UNRESOLVED" if any(r["status"]=="UNRESOLVED" for r in attempts) else "NO_HIT_BY_CAP"
    return dict(origin=x,status=status,source=source,bands=tuple(bands),attempts=tuple(attempts),
                chain=None,unfold=None,mode="pure" if ternary_rows is None else "coupled",
                ternary_rows=ternary_rows,window=L)

if __name__=="__main__":
    print(json.dumps(construct(**json.loads(sys.stdin.read())),sort_keys=True,default=str,separators=(",",":")))
