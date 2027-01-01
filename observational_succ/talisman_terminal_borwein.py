"""Origin-only carrier coefficient search.

Standalone stdlib module: no native orbit, forward step, parent import,
network, or oracle. The optional low-end decoder algebraically recovers
forward valuation letters; use reverse for a genuinely different search.
A finite cap or exhausted node budget is not a proof of nontermination.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb
import json
import sys

def _origin(x):
    if type(x) is not int or x<1 or x%2!=1:
        raise ValueError("positive odd origin")

def address(parts):
    def pair(a,b):
        t=a+b;return t*(t+1)//2+b
    v=0
    for a in reversed(parts):v=pair(a,v)
    return pair(len(parts),v)

def carry(exps):
    n=len(exps)
    return sum(3**(n-1-i)*2**e for i,e in enumerate(exps))

def carry_bounds(n,b):
    """Internal exponents 0=e_0<...<e_(n-1)<b."""
    if n<1 or b<n:raise ValueError("empty support")
    return 3**n-2**n,3**(n-1)+2**(b-n+1)*(3**(n-1)-2**(n-1))

def carrier_spectrum(n,b,max_terms=100000):
    """Origin-independent exact sparse polynomial of all admissible schedules."""
    if n<1 or b<n:return {}
    if comb(b-1,n-1)>max_terms:raise ValueError("carrier enumeration cap")
    out={}
    for es in combinations(range(1,b),n-1):
        E=(0,)+es;c=carry(E)
        assert c not in out
        out[c]=E
    return out

def terminal_catalog(n,A,max_terms=100000):
    """Origin-independent terminal source dictionary for one bidegree."""
    if n==0:return {1:()} if A==0 else {}
    if n<1 or A<n+3:return {}
    H=3**n;P=2**A;out={}
    for C,E in carrier_spectrum(n,A-3,max_terms).items():
        x,rem=divmod(P-C,H)
        if not rem and x>0 and x%2==1:
            assert x not in out
            out[x]=E
    return out

def candidate_exponents(x,n,U=None):
    """Source-only first-hit band, exact rational height product."""
    _origin(x)
    if n<1:raise ValueError("positive horizon")
    if U is None:
        U=F(x)+F(1,3);h=5
        for _ in range(n-1):
            while h==x or h%3==0:h+=2
            U*=1+F(1,3*h);h+=2
    H=3**n
    lower=H*x+H-2**n
    upper=int(H*U)
    low=max(n+3,(lower-1).bit_length())
    return dict(n=n,upper_W=U,lower_P=lower,upper_P=upper,
                exponents=tuple(range(low,upper.bit_length())))

class NodeLimit(Exception):
    pass

def reverse_coefficient(n,b,C,max_nodes=250000,descending=True):
    """Right-to-left ternary peeling of a STATIC target coefficient.

    Each branch removes 2^e, divides by 3, and restricts e.
    Only carrier exponents/carries enter the recursion, never an orbit state.
    """
    if type(max_nodes) is not int or max_nodes<1:raise ValueError("positive node cap")
    if n<1 or b<n or C<1:
        return dict(status="ABSENT",exps=None,nodes=0,cache_hits=0)
    p3=[3**i for i in range(n+1)];p2=[2**i for i in range(b+1)]
    nodes=0
    @lru_cache(None)
    def visit(k,ceiling,c):
        nonlocal nodes
        if nodes>=max_nodes:raise NodeLimit
        nodes+=1
        if k==1:return (0,) if c==1 and ceiling>=1 else None
        if ceiling<k or c<1 or c%2==0 or c%3==0:return None
        lo=p3[k]-p2[k]
        hi=p3[k-1]+p2[ceiling-k+1]*(p3[k-1]-p2[k-1])
        if not lo<=c<=hi:return None
        start=k-1;end=min(ceiling-1,(c-1).bit_length()-1)
        p=int(c%3==2)
        if start%2!=p:start+=1
        if end%2!=p:end-=1
        es=range(start,end+1,2)
        if descending:es=reversed(es)
        for e in es:
            res=visit(k-1,e,(c-p2[e])//3)
            if res is not None:return res+(e,)
        return None
    try:
        E=visit(n,b,C)
        status="FOUND" if E is not None else "ABSENT"
    except NodeLimit:
        E=None;status="UNRESOLVED"
    hits=visit.cache_info().hits
    visit.cache_clear()
    if E is not None:
        assert len(E)==n and E[-1]<b and carry(E)==C
    return dict(status=status,exps=E,nodes=nodes,cache_hits=hits)

def low_coefficient(n,b,C):
    """Optional exact low-end carry-code decoder (not independent dynamics).

    v2(C-3^(n-1)) exposes the next exponent. For a valid terminal
    target this is algebraically the native forward valuation; no
    trajectory query is made, but do NOT treat it as an independent proof.
    """
    if n<1 or b<n or C<1:return dict(status="ABSENT",exps=None,nodes=0)
    c=C;offset=0;E=[0];nodes=0
    for k in range(n,1,-1):
        nodes+=1
        d=c-3**(k-1)
        if d<=0:return dict(status="ABSENT",exps=None,nodes=nodes)
        a=(d&-d).bit_length()-1
        if a<1:return dict(status="ABSENT",exps=None,nodes=nodes)
        offset+=a
        if offset+(k-2)>=b:return dict(status="ABSENT",exps=None,nodes=nodes)
        E.append(offset);c=d//2**a
    if c!=1 or E[-1]>=b:return dict(status="ABSENT",exps=None,nodes=nodes)
    E=tuple(E);assert carry(E)==C
    return dict(status="FOUND",exps=E,nodes=nodes)

def radical(z,k):
    return sum((F((z>>j)&1,2**(j+1)) for j in range(k)),F(0))

def sinc_form(seed,Pseq,Cseq,Hseq,i):
    """Phaseful GO box form at a prefix, inferred only from the certificate."""
    P,H,C=Pseq[i],Hseq[i],Cseq[i];A=P.bit_length()-1
    r=(P-C)*pow(H,-1,2*P)%(2*P);rho=(r-1)//2;z=(seed-1)//2
    ell=radical(rho,A);eta=radical(z,z.bit_length());eps=F(1,2**max(A,z.bit_length()))
    lam=1/F(P)
    widths=tuple(eps*(1/F(Pseq[j])-1/F(Pseq[j+1])) for j in range(i))+(eps*lam,)
    assert sum(widths)==eps and ell<=eta<ell+lam
    atom=int(seed==r)
    return dict(mark=address((54,seed,i)),r=r,radical=eta,lower=ell,lambda_=lam,
                grid=eps,widths=widths,phase=eta+eps/2-(ell+lam/2),
                atom_phase=eta-ell,cylinder=1,atom=atom)

def _split(z):
    if z==0:return None
    u=z;b=d=0
    while u%2==0:u//=2;b+=1
    while u%3==0:u//=3;d+=1
    return b,d,u

def certificate(x,n,A,E):
    """Reconstruct only AFTER the static coefficient has been certified.

    Every endpoint comes from a terminal suffix quotient, not from
    stepping forward on x. Check the prefix affine identities independently.
    """
    _origin(x)
    if n==0:
        if x!=1 or A or E:raise ValueError("empty terminal word only at root")
        W=()
    else:
        E=tuple(E)
        if (len(E)!=n or E[0]!=0 or any(a>=b for a,b in zip(E,E[1:]))
            or E[-1]>=A-3 or carry(E)!=2**A-3**n*x):
            raise ValueError("invalid static first-hit coefficient")
        W=tuple(b-a for a,b in zip(E,E[1:]+(A,)))
        assert W[-1]>=4 and W[-1]%2==0
    P=[1];H=[1];C=[0]
    for a in W:
        C.append(3*C[-1]+P[-1]);P.append(P[-1]*2**a);H.append(H[-1]*3)
    S=[None]*(n+1);S[n]=(1,1,0)
    for i in range(n-1,-1,-1):
        p,h,c=S[i+1];S[i]=(p*2**W[i],3*h,h+2**W[i]*c)
    states=[];rows=[];forms=[];rails=[]
    for i,(p,h,c) in enumerate(S):
        y,rem=divmod(p-c,h)
        assert rem==0 and y>0 and y%2==1
        assert P[i]*y==H[i]*x+C[i]
        assert p==P[-1]//P[i] and h==H[-1]//H[i]
        assert C[-1]==h*C[i]+P[i]*c
        assert y==(p-c)*pow(h,-1,2*p)%(2*p)
        if i<n:assert y>1
        r=(P[i]-C[i])*pow(H[i],-1,2*P[i])%(2*P[i])
        s=(H[i]*r+C[i])//P[i];q=(x-r)//(2*P[i]);Q=F(P[i],H[i])
        assert x==r+2*P[i]*q and y==s+2*H[i]*q and 1<=s<2*H[i]
        Wlift=Q*y;B=Q*(y-1);u=x-r;b=Q*(s-1)
        assert B==u+b and Wlift==x+F(C[i],H[i])
        # Suffix is itself a canonical first-hit word: no global/local rank carry.
        states.append(dict(mark=address((53,x,i)),i=i,x=y,P=P[i],H=H[i],C=C[i],
                           Q=Q,W=Wlift,B=B,r=r,s=s,q=q,unspent=u,canonical=b,
                           suffix=dict(P=p,H=h,C=c,r=y,s=1,q=0,split_carry=0)))
        rails.append((_split(y-1),_split(y+1)))
        forms.append(sinc_form(x,P,C,H,i))
    for i,a in enumerate(W):
        u,v=states[i:i+2];digit=u["q"]%2**a
        buy=2*P[i]*digit;step=u["Q"]/3
        delta=step*(4-2**a)
        assert v["B"]-u["B"]==delta
        assert v["canonical"]-u["canonical"]==buy+delta
        assert v["r"]-u["r"]==buy
        chiral="A" if a==1 else "V" if a==2 else "D+" if a%2 else "D-"
        ell=max(s[2] for pair in rails[i:i+2] for s in pair if s)
        rows.append(dict(mark=u["mark"],a=a,digit=digit,buy=buy,p=step,
                         minus=delta,plus=step*(2**a-2),form=chiral,
                         source_rails=rails[i],target_rails=rails[i+1],
                         pair_max=ell,Y=F(1,ell),E=u["B"]/ell))
    assert states[0]["x"]==x and states[-1]["x"]==1
    assert sum(r["buy"] for r in rows)==x-1
    assert sum(r["minus"] for r in rows)==1-x
    assert forms[-1]["cylinder"]==forms[-1]["atom"]==1
    assert states[-1]["B"]==0
    return dict(origin=x,n=n,A=A,exps=tuple(E),word=W,gamma=(P[-1],H[-1],C[-1]),
                states=tuple(states),rows=tuple(rows),forms=tuple(forms),
                final_rails=rails[-1],first_exhaustion=next(i for i,s in enumerate(states) if s["q"]==0),
                borwein_coefficient=dict(n=n,ceiling=A-3 if n else 0,target=C[-1],
                    widths=tuple(F(1,2**(j+1)) for j in range(n))+(F(1,2**n),),
                    selected_exps=tuple(E),value=1))

def construct(x,max_clock=45,max_nodes=250000,method="reverse"):
    """Only x and predeclared finite search/resource limits are inputs."""
    _origin(x)
    if type(max_clock) is not int or max_clock<0:raise ValueError("nonnegative cap")
    if method not in ("reverse","low"):raise ValueError("unknown method")
    if x==1:return dict(origin=x,method=method,status="FOUND",attempts=(),bands=(),
                        certificate=certificate(1,0,0,()))
    U=F(x)+F(1,3);h=5;attempts=[];bands=[]
    for n in range(1,max_clock+1):
        if n>1:
            while h==x or h%3==0:h+=2
            U*=1+F(1,3*h);h+=2
        band=candidate_exponents(x,n,U);bands.append(band)
        for A in band["exponents"]:
            C=2**A-3**n*x
            probe=(reverse_coefficient(n,A-3,C,max_nodes=max_nodes) if method=="reverse"
                   else low_coefficient(n,A-3,C))
            attempts.append(dict(n=n,A=A,C=C,**probe))
            if probe["status"]=="FOUND":
                return dict(origin=x,method=method,status="FOUND",attempts=tuple(attempts),
                    bands=tuple(bands),certificate=certificate(x,n,A,probe["exps"]))
    status="UNRESOLVED" if any(t["status"]=="UNRESOLVED" for t in attempts) else "NO_HIT_BY_CAP"
    return dict(origin=x,method=method,status=status,attempts=tuple(attempts),
                bands=tuple(bands),certificate=None)

if __name__=="__main__":
    # Run from a standalone copied file under python -I -S. No SUCC imports.
    print(json.dumps(construct(**json.loads(sys.stdin.read())),default=str,sort_keys=True,separators=(",",":")))
