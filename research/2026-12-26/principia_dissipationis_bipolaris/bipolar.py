"""Exact three-observer cocycles, descent envelopes, merger seams and runtime shells."""
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("bipolar_connectivity",
    HERE.parent/"principia_connectivitatis_ternariae/connectivity.py")
TC=importlib.util.module_from_spec(sp);sp.loader.exec_module(TC)
CC=TC.CC;GC=TC.GC;ROOT=TC.ROOT

def unit(y):
    if type(y) is not int or y<=0 or y%2!=1 or y%3==0:
        raise ValueError("positive odd ternary unit required")

def edge(x):
    """Q arrow with complete R and fold marks plus slope cocycle and actual ratios."""
    r=TC.core_step(x)
    y,z=r["y"],r["common_target"];v=r["forward_y_depth"]
    a=r["a"];a1=r["core_image_valuation"];h=r["h"];k=r["fold"]["winding"]
    b=a-2*h+6*k
    assert b==v+a-a1
    A,B,D=r["core_matrix"];lam=F(A,D)
    assert lam==3*F(2)**(-b)
    w=3*x+1;w1=3*r["core_image"]+1
    rho=F(3*y+1,3*y)
    assert F(w1,w)==lam*rho and F(z,y)==3*F(2)**(-v)*rho
    assert F(w1,w)*F(2)**(a-a1)==F(z,y)
    # Formal additive ledger: unsmoothed integer powers evaluate exactly.
    # Tag factors separate from slope channels; avoid factoring huge integers.
    tokens={("slope",3):F(1),("slope",2):F(-b),
            ("carry",3*y+1):F(1),("carry",3*y):F(-1)}
    return dict(r,b=b,v=v,a1=a1,lambda_=lam,rho=rho,actual_ratio=F(w1,w),
                unit_ratio=F(z,y),observers=(lam,F(2)**b,F(1,3)),
                binary_actual=F(2)**(a-a1),ternary_actual=F(1),tokens=tokens)

def word(x,length,stop_root=True):
    """Witnessed prefix only; no assumed termination."""
    if type(length) is not int or length<0:raise ValueError("finite nonnegative budget")
    if TC.fold(x)["core"]!=x:raise ValueError("canonical source")
    u=x;rows=[]
    for _ in range(length):
        if stop_root and u==ROOT:break
        r=edge(u);rows.append(r);u=r["core_image"]
    return rows

def token_product(tokens):
    out=F(1)
    for (_,base),power in tokens.items():
        power=F(power)
        if power.denominator!=1:raise ValueError("fractional log weights are formal, not rational values")
        out*=F(base)**power.numerator
    return out

def aggregate(x,rows,depth=8):
    """All marks and both slopes; exact descent margins in canonical and unit coordinates."""
    if TC.fold(x)["core"]!=x:raise ValueError("canonical source")
    a0=TC.fold(x)["valuation"];y=TC.fold(x)["successor"]
    u=x;B=V=0;rho=F(1);p=F(1);Z=F(y-1);Y=F(y+1)
    tokens=Counter();chron=[]
    for r in rows:
        if r!=edge(u):raise ValueError("mutated or noncontiguous marked arrow")
        v=r["v"];B+=r["b"];V+=v;rho*=r["rho"]
        # Sister two-rate meter in the unit chart. Keep precision and signed forcing.
        zkick=p*F(4-2**v,4);ykick=p*F(2**v-2,4)
        Znew=F(3,4)*Z+zkick;Ynew=F(3,4)*Y+ykick;pnew=p*F(2**v,4)
        assert Znew==pnew*(r["common_target"]-1) and Ynew==pnew*(r["common_target"]+1)
        if Z:
            assert Znew<=Z*(F(5,6) if v==1 else F(3,4))
        chron.append(dict(x=u,y=r["y"],v=v,precision=p,root=Z,growth=Y,
                          root_kick=zkick,growth_kick=ykick))
        Z,Y,p=Znew,Ynew,pnew
        tokens.update(r["tokens"]);u=r["core_image"]
    n=len(rows);f=TC.fold(u);a1=f["valuation"];z=f["successor"]
    assert B==V+a0-a1
    l,A,C,P,_=CC.mark(tuple(r["v"] for r in rows))
    assert n==l and A==V
    H=3**n;D=2**V
    assert D*z==H*y+C
    margin=(D-H)*y-C
    assert margin==D*(y-z)
    lam=H*F(2)**(-B)
    assert lam*rho==F(3*u+1,3*x+1)==token_product(tokens)
    assert F(3*u+1,3*x+1)*F(2)**(a0-a1)==F(z,y)
    full=TC.marked_core_word(x,[(r["a"],r["fold"]["winding"]) for r in rows],depth)
    L,J,K=full["matrix"]
    assert K*(x-u)==(K-L)*(x-ROOT)-J
    low=sum(r["v"]==1 for r in rows)
    rate=F(5,6)**low*F(3,4)**(n-low)
    assert Z<=rate*(y-1)
    return dict(start=x,end=u,y0=y,y1=z,n=n,V=V,B=B,a0=a0,a1=a1,H=H,P=D,C=C,
                margin=margin,anchor_margin=K*(x-u),lambda_=lam,rho=rho,
                actual_ratio=F(3*u+1,3*x+1),unit_ratio=F(z,y),
                observers=(lam,F(2)**B,F(1,3**n)),actual_binary=F(2)**(a0-a1),
                actual_ternary=F(1),odd_prime_defect=F(y,z),precision=p,Z=Z,Y=Y,
                rate=rate,low=low,chron=chron,tokens=dict(tokens),full=full)

def occupation_bound(y0,n):
    """Sharp rearrangement bound given only n distinct units >= y0."""
    unit(y0)
    if type(n) is not int or n<0:raise ValueError("nonnegative count")
    G=F(1);y=y0;mins=[]
    for _ in range(n):
        mins.append(y);G*=F(3*y+1,3*y)
        y+=2
        if y%3==0:y+=2
    return G,tuple(mins)

def occupation_certificate(x,rows):
    """Selected no-repeat prefix test; returns exact threshold, no theorem of eventual crossing."""
    mark=aggregate(x,rows);y0=mark["y0"]
    points=[r["y"] for r in rows]+[mark["y1"]]
    G,mins=occupation_bound(y0,len(rows))
    threshold=mark["P"]*G.denominator-mark["H"]*G.numerator
    no_repeat=len(set(points))==len(points)
    lower=[j for j,y in enumerate(points) if y<y0]
    if no_repeat and not lower:
        assert mark["rho"]<=G and threshold<=0
    if no_repeat and threshold>0:assert lower
    return dict(n=len(rows),y0=y0,points=tuple(points),bound=G,mins=mins,
                threshold=threshold,distinct=no_repeat,first_descent=lower[0] if lower else None,
                certified_by_envelope=bool(no_repeat and threshold>0),
                exact_margin=mark["margin"])

def merge(left,right):
    """Common-terminal cross residual, exact ratio, weighted shared future."""
    delta=right["P"]*(left["H"]*left["y0"]+left["C"])-left["P"]*(right["H"]*right["y0"]+right["C"])
    bound=right["P"]*(left["H"]*left["y0"]+left["C"])+left["P"]*(right["H"]*right["y0"]+right["C"])
    if delta==0:
        assert left["end"]==right["end"] and left["y1"]==right["y1"]
        assert left["actual_ratio"]/right["actual_ratio"]==F(3*right["start"]+1,3*left["start"]+1)
        assert left["unit_ratio"]/right["unit_ratio"]==F(right["y0"],left["y0"])
        assert left["Z"]*right["precision"]==right["Z"]*left["precision"]
        assert left["Y"]*right["precision"]==right["Y"]*left["precision"]
    return dict(delta=delta,bound=bound,merged=delta==0,
                unit_min=min(left["y0"],right["y0"]),
                runtime_difference=(left["n"]+left["V"])-(right["n"]+right["V"]))

def masked_seam(delta,bound,source_row,odd_q,binary_depth):
    """Actual source paired odd residue + explicit binary residue, bounded signed CRT."""
    N,R,D,K,lanes=source_row
    if abs(delta)>bound or odd_q<1 or odd_q%2==0 or D%odd_q or binary_depth<0:
        raise ValueError("illegal bound or aperture")
    odd=TC.SK.CT.masked_ternary(R,delta,odd_q)
    m=2**binary_depth;binary=delta%m
    Q=m*odd_q
    if Q<=2*bound:raise ValueError("insufficient cofinal aperture")
    residue=(binary+m*((odd-binary)*pow(m,-1,odd_q)%odd_q))%Q
    decoded=CC.signed_decode(residue,Q,bound)
    assert decoded==delta
    return dict(N=N,R=R,D=D,K=K,lanes=lanes,odd=odd,binary=binary,modulus=Q,decoded=decoded)

def gamma_tokens(s,q,rows,forward=True):
    """Actual GC on exact log-factor channels; no averaging away marked rays."""
    keys=set().union(*(r["tokens"].keys() for r in rows))
    return {key:GC.apply(s,F(q),[r["tokens"].get(key,F()) for r in rows],forward)
            for key in sorted(keys)}

def root_shells(max_runtime):
    """Exhaustive ordinary first-hit shells via exact finite inverse BFS."""
    if type(max_runtime) is not int or max_runtime<0:raise ValueError("nonnegative runtime")
    shell={1};out=[]
    for t in range(max_runtime+1):
        out.append(tuple(sorted(shell)))
        if t==max_runtime:break
        nxt={2*y for y in shell}
        nxt.update((y-1)//3 for y in shell if y%6==4 and y!=4)
        assert len(nxt)==len(shell)+sum(y%6==4 and y!=4 for y in shell)
        shell=nxt
    return out

def parity_code(x,budget):
    """Ordinary chronological code to FIRST 1, none if cap/cycle."""
    if type(x) is not int or x<=0 or type(budget) is not int or budget<0:
        raise ValueError("positive integer and finite cap")
    bits=[];seen=set();u=x
    while u!=1 and len(bits)<budget:
        if u in seen:return None
        seen.add(u);b=u%2;bits.append(b);u=3*u+1 if b else u//2
    return tuple(bits) if u==1 else None

def decode_code(bits):
    """Reverse decode a forward chronological word; reject illegal or early-root codes."""
    u=1
    for b in reversed(tuple(bits)):
        if type(b) is not int or b not in (0,1):raise ValueError("binary code")
        if b==0:u*=2
        else:
            if u%6!=4 or u==4:raise ValueError("illegal odd inverse or root self-reentry")
            u=(u-1)//3
    return u

def framed_code(bits):
    """Unary runtime header + raw parity word, hence prefix-free on legal root words."""
    bits=tuple(bits);decode_code(bits)
    return (1,)*len(bits)+(0,)+bits

def decode_frame(bits):
    bits=tuple(bits)
    try:n=bits.index(0)
    except ValueError as e:raise ValueError("missing frame separator") from e
    if bits[:n]!=(1,)*n or len(bits)!=2*n+1:raise ValueError("frame length")
    return decode_code(bits[n+1:])

def finite_address(word):
    """Ordinary binary *residue* for a valuation prefix, not a rooted code."""
    n,A,C,_,_=CC.mark(word);m=2**(A+1)
    r,M=CC.cylinder(word)
    assert m==M and (3**n*r+C)%m==2**A
    return dict(residue=r,modulus=m,valuation_sum=A,carry=C)

def gamma_bank_tokens(s,q,bank):
    """Grounded causal GC on per-edge factor marks, using the parent Q matrix."""
    rows={x:edge(x)["tokens"] if x!=ROOT else {} for x in bank["parent"]}
    keys=sorted(set().union(*(r.keys() for r in rows.values())))
    return {key:TC.gamma_grounded(bank,{x:r.get(key,F()) for x,r in rows.items()},s,q)
            for key in keys}

def shell_atom(x,shells):
    """An enumerated shell is a set; rank within it is the numerical atom address."""
    from bisect import bisect_left
    for L,S in enumerate(shells):
        i=bisect_left(S,x)
        if i<len(S) and S[i]==x:return L,i
    return None

def atom_code(L,i,shells):
    """Elias-gamma(L+1) header + fixed-width within-shell rank; complete shells required."""
    if type(L) is not int or not 0<=L<len(shells) or type(i) is not int or not 0<=i<len(shells[L]):
        raise ValueError("invalid runtime atom")
    head=tuple(map(int,bin(L+1)[2:]));width=(len(shells[L])-1).bit_length()
    return (0,)*(len(head)-1)+head+tuple((i>>j)&1 for j in range(width-1,-1,-1))

def decode_atom(bits,shells):
    bits=tuple(bits)
    if any(type(b) is not int or b not in (0,1) for b in bits):raise ValueError("binary atom")
    try:k=bits.index(1)
    except ValueError as e:raise ValueError("missing runtime header") from e
    if len(bits)<2*k+1:raise ValueError("short header")
    L=int("".join(map(str,bits[k:2*k+1])),2)-1
    if not 0<=L<len(shells):raise ValueError("runtime beyond witnessed shells")
    width=(len(shells[L])-1).bit_length()
    rest=bits[2*k+1:]
    if len(rest)!=width:raise ValueError("wrong rank width")
    i=int("".join(map(str,rest)),2) if width else 0
    if i>=len(shells[L]):raise ValueError("unused rank code")
    return L,i,shells[L][i]

def inverse_bank(max_depth,max_exp):
    """Finite terminal-residue index of all selected valuation words, no root assumption."""
    from itertools import product
    if max_depth<0 or max_exp<1:raise ValueError("word bank bounds")
    tables=[]
    for n in range(max_depth+1):
        H=3**n;table={}
        for w in product(range(1,max_exp+1),repeat=n):
            _,A,C,_,_=CC.mark(w);P=2**A;r=C*pow(P,-1,H)%H
            table.setdefault(r,[]).append((P,C,w))
        tables.append(table)
    return tables

def smaller_merger(y,max_steps,tables,check=True):
    """First strictly smaller unit sharing a legal terminal; conditional induction witness."""
    unit(y)
    if type(max_steps) is not int or max_steps<0:raise ValueError("nonnegative prefix cap")
    z=y;word=[]
    # Prefix zero is allowed: a smaller predecessor of source shares its future.
    for j in range(max_steps+1):
        best=None
        for m,table in enumerate(tables):
            H=3**m
            for P,C,w in table.get(z%H,()):
                num=P*z-C
                if num<=0 or num%H:continue
                x=num//H
                if x>=y or x%2==0 or x%3==0:continue
                # Eventual reachability uses unstopped T, including its root fixed point.
                # Never infer stopped runtime from these alternative words.
                if best is None or x<best[0]:
                    best=(x,w)
        if best is not None:
            x,w=best
            if check:
                if CC.apply(w,x)!=z or CC.apply(tuple(word),y)!=z:
                    raise AssertionError("merger mark mismatch")
                u=x
                for a in w:
                    u,v=CC.step(u)
                    assert v==a
            # The actual unstopped T map fixes 1; crossing it is still safe for
            # eventual reachability, but no runtime inference from such a witness.
            return dict(source=y,smaller=x,terminal=z,prefix=tuple(word),alternative=w,
                        prefix_depth=j)
        if z==1:break
        z,a=CC.step(z);word.append(a)
    return None

def runtime_partition(shells,s,q):
    """Root response sum on complete runtime shells, rigorous tail bound on rooted basin."""
    s=F(s);q=F(q)
    if s<=0 or not 0<q<F(1,2) or not shells:
        raise ValueError("positive order, 0<q<1/2, nonempty complete shells")
    H=len(shells)-1;g=GC.coefficients(s,H+2)
    lo=sum((len(shells[L])*g[L]*q**L for L in range(H+1)),F())
    first=g[H+1]*(2*q)**(H+1)
    ratio=2*q*max(F(1),F(H+1+s,H+2))
    if ratio>=1:raise ValueError("increase runtime aperture to bound tail")
    return lo,lo+first/(1-ratio)

class Components:
    """Union-find of independently legal forward edges; not a quotient of unknown paths."""
    def __init__(self):
        self.parent={};self.size={}
    def find(self,x):
        if x not in self.parent:self.parent[x]=x;self.size[x]=1
        while self.parent[x]!=x:
            self.parent[x]=self.parent[self.parent[x]];x=self.parent[x]
        return x
    def link(self,x,y,a):
        if CC.step(x)!=(y,a):raise ValueError("not a legal marked edge")
        x,y=self.find(x),self.find(y)
        if x==y:return
        if self.size[x]<self.size[y]:x,y=y,x
        self.parent[y]=x;self.size[x]+=self.size[y]
    def rooted(self,x):
        return self.find(x)==self.find(1)

def components(seeds,cap):
    """Finite capped paths; rooted component membership proves eventual reachability."""
    if type(cap) is not int or cap<0:raise ValueError("nonnegative path budget")
    C=Components();C.find(1);count=0
    for y in seeds:
        unit(y);C.find(y)
        for _ in range(cap):
            if y==1:break
            z,a=CC.step(y);C.link(y,z,a);count+=1;y=z
    return C,count
