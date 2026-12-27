"""Exact native signed history compensation budget, causal Gamma and born ports."""
from fractions import Fraction as F
from pathlib import Path
from math import prod
import importlib.util
import sys

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("sv_compensatio",HERE.parent/"principia_compensationis_virasorianae/compensatio.py")
CV=importlib.util.module_from_spec(sp);sys.modules[sp.name]=CV;sp.loader.exec_module(CV)
D,C,GC,GT=CV.D,CV.C,CV.GC,CV.D.GT
DB=C.FR.DB
CC=DB.CC

def ceil_log2(x):
    """Exact ceiling log2 of positive rational, including negative results."""
    x=F(x)
    if x<=0:raise ValueError("positive ratio")
    k=x.numerator.bit_length()-x.denominator.bit_length()
    if F(2)**k>x:k-=1
    assert F(2)**k<=x<F(2)**(k+1)
    return k+(F(2)**k!=x)

def from_seed(x,n):
    if type(n) is not int or n<1:raise ValueError("positive finite turn count")
    w,xs=D.signed_trace(x,n)
    m=GT.mark(w);u=GT.address(m)["U"]
    q,r=divmod((x-1)//2-u,m.P)
    assert not r
    e=D.event(w,q);assert e.states==xs
    return e

def raw_budget(e):
    CV.validate(e)
    keys="n V P H C F0 L L1 E x q B F T d b f u".split()
    raw={k:[] for k in keys};m=GT.Mark();B=F0=0
    for i,x in enumerate(e.states):
        b=f=0
        if i:
            a=e.word[i-1];r=CV.rank(a)
            b,f=r.added,r.surplus
            B+=b;F0+=f;m=m.then(GT.Mark.step(a))
        L,L1=C.phase_pair(m.V,m.n);E=55*m.n-34*m.V
        q,rem=divmod((e.states[0]-1)//2-(GT.address(m)["U"] if i else 0),m.P)
        assert not rem
        if i:
            assert D.event(e.word[:i],q).states==e.states[:i+1]
        d=B-F0
        assert d==13*i-L1==5*(2*i-m.V) and 29*d==5*(E+L1)
        T=B+F0
        assert B<=5*i and F0<=5*m.V and T<=5*m.V
        assert m.P*x==m.H*e.states[0]+m.C
        for k,z in zip(keys,(i,m.V,m.P,m.H,m.C,m.F0,L,L1,E,x,q,B,F0,T,d,b,f,b-f)):
            raw[k].append(z)
    assert raw["C"][-1]==e.C and raw["q"][-1]==e.q
    return raw

def ratio_receipt(e,start=0,end=None):
    """Exact price of signed rank debt on any authentic chronological segment."""
    CV.validate(e);end=e.n if end is None else end
    if not 0<=start<end<=e.n:raise ValueError("nonempty chronological segment")
    w=e.word[start:end];xs=e.states[start:end+1];m=GT.mark(w)
    n=m.n;x,y=xs[0],xs[-1];d=5*(2*n-m.V)
    factors=tuple(F(3)+F(1,z) for z in xs[:-1])
    A=prod(factors,start=F(1));correction=prod((F(1)+F(1,3*z) for z in xs[:-1]),start=F(1))
    price=F(2)**(d//5)
    assert all(t>0 for t in factors) and A==m.H*correction==F(m.P*y,x)
    assert price==F(4**n*abs(y),abs(x))/A
    assert m.P*y==m.H*x+m.C
    return dict(word=w,states=xs,n=n,V=m.V,C=m.C,P=m.P,H=m.H,d=d,price=price,
                product=A,correction=correction,sign=1 if x>0 else -1)

def unit_minima(n):
    """First n positive odd 3-units >=5."""
    out=[];y=5
    while len(out)<n:
        out.append(y);y+=2
        if y%3==0:y+=2
    return tuple(out)

def floor_envelope(e,start=0,end=None):
    z=ratio_receipt(e,start,end)
    xs=z["states"];n=z["n"];x,y=xs[0],xs[-1]
    if x>0:
        if any(t<5 or t%3==0 for t in xs):raise ValueError("requires positive root-free ternary units")
        base=F(5,4) # 4/(3+1/5)
    else:base=F(4,3)
    lower=base**n*F(abs(y),abs(x))
    assert z["price"]>=lower
    bound=5*ceil_log2(lower)
    assert z["d"]>=bound
    out=dict(z,base=base,lower=lower,lower_debt=bound)
    if x>0 and len(set(xs[:-1]))==n:
        mins=unit_minima(n)
        assert all(t>=v for t,v in zip(sorted(xs[:-1]),mins))
        cap=prod((F(3*t+1,3*t) for t in mins),start=F(1))
        assert z["correction"]<=cap and cap**9<=F(16,15)**9*n
        lower=F(4,3)**n*F(y,x)/cap
        assert z["price"]>=lower>=out["lower"]
        source_min=F(z["P"],z["H"])*y/cap
        assert x>=source_min
        descent=F(z["P"],z["H"])>cap
        if descent:assert y<x
        out.update(distinct_cap=cap,distinct_lower=lower,distinct_lower_debt=5*ceil_log2(lower),
                   source_min=source_min,descent=descent)
    return out

def gamma_budget(e,shape=F(1,2),rho=F(1,3)):
    """Native positive causal Gamma (including undiscounted), not a resource law."""
    shape,rho=F(shape),F(rho)
    if shape<=0 or not 0<=rho<=1:raise ValueError("positive shape, nonnegative discount <=1")
    raw=raw_budget(e);n=e.n
    native,native_fil,native_inv=C.gamma_tape(e.word,shape,rho)
    for k,v in native.items():
        if k in raw:assert raw[k]==v
        else:raw[k]=v
    fil={k:GC.apply(shape,rho,v) for k,v in raw.items()}
    assert all(fil[k]==native_fil[k] and native_inv[k]==raw[k] for k in native)
    inv={k:GC.apply(-shape,rho,v) for k,v in fil.items()}
    assert raw==inv
    mass=GC.apply(shape,rho,[1]*(n+1));ramp=fil["n"]
    def diff(v):return [v[0]]+[b-a for a,b in zip(v,v[1:])]
    for k,l in (("B","b"),("F","f"),("d","u")):assert diff(fil[k])==fil[l]
    for i in range(n+1):
        assert fil["B"][i]-fil["F"][i]==fil["d"][i]
        assert fil["b"][i]-fil["f"][i]==fil["u"][i]
        assert fil["B"][i]+fil["F"][i]==fil["T"][i]
        assert fil["b"][i]+fil["f"][i]==fil["T"][i]-(fil["T"][i-1] if i else 0)
    mixed=[min(b,f) for b,f in zip(fil["b"],fil["f"])]
    assert all(b+f-abs(u)==2*t for b,f,u,t in zip(fil["b"],fil["f"],fil["u"],mixed))
    if rho==1:
        assert all((shape+1)*R==i*M for i,(R,M) in enumerate(zip(ramp,mass)))
    reserve=max(0,*raw["d"]);filtered_reserve=max(F(0),*(v/m for v,m in zip(fil["d"],mass)))
    assert 0<=filtered_reserve<=reserve
    assert all(v<=reserve for v in raw["d"]) and all(v<=filtered_reserve*m for v,m in zip(fil["d"],mass))
    # Finite inverse-kernel l1 norm and convolution energy, exact arithmetic.
    A=sum(abs(a*rho**j) for j,a in enumerate(GC.coefficients(-shape,n+1)))
    Eraw=sum(u*u for u in raw["u"]);Egamma=sum(u*u for u in fil["u"])
    assert A*A*Egamma>=Eraw>=5*raw["T"][-1]
    if shape<=1:assert A<=2
    return dict(event=e,raw=raw,filtered=fil,mass=mass,ramp=ramp,mixed=mixed,
                raw_reserve=reserve,gamma_reserve=filtered_reserve,
                inverse_l1=A,raw_energy=Eraw,gamma_energy=Egamma)


def rational_floor(e,start=0,end=None):
    """Convenient rational subcritical rate bounds, no numerical logarithm."""
    z=floor_envelope(e,start,end);x=z["states"][0];n=z["n"]
    assert F(5,4)**10>2**3 and F(4,3)**100>2**41 and F(16,15)**5<2
    if x>0:
        C0=5*ceil_log2(F(x,5));bound=F(3,2)*n-C0
        if "distinct_cap" in z:
            distinct=F(41,20)*n-C0-1-F(5,9)*ceil_log2(n)
            assert z["d"]>=distinct;z["rational_distinct"]=distinct
    else:bound=F(41,20)*n-5*ceil_log2(abs(x))
    assert z["d"]>=bound
    z["rational_lower"]=bound
    return z

def gamma_floor(e,shape=F(1,2),rho=F(1,3)):
    """Filter exact floor envelopes on a rootless unit/sign-aligned event."""
    z=gamma_budget(e,shape,rho)
    lower=[0];strong=[0]
    for i in range(1,e.n+1):
        r=floor_envelope(e,0,i)
        lower.append(r["lower_debt"])
        strong.append(r.get("distinct_lower_debt",r["lower_debt"]))
    # B>=max(d,0) and d>=lower on each prefix. Filter positive part of lower.
    f=GC.apply(shape,rho,lower);g=GC.apply(shape,rho,strong)
    pos=GC.apply(shape,rho,[max(0,t) for t in strong])
    assert all(a>=b>=c for a,b,c in zip(z["filtered"]["d"],g,f))
    assert all(a>=b for a,b in zip(z["filtered"]["B"],pos))
    return dict(z,lower=lower,strong_lower=strong,filtered_lower=f,filtered_strong=g,filtered_B_lower=pos)

def prime_power_part(D0,p):
    power=1
    while D0%p==0:
        D0//=p;power*=p
    return power

def floor_power(n,p):
    power=1
    while power*p<=n:power*=p
    return power

def first_birth(p,k):
    """Exact first chronological forcing row with p^k in denominator (p=11,13)."""
    if p not in (11,13) or type(k) is not int or k<1:raise ValueError("prime and depth")
    M=p**k;inv=pow(8,-1,M)
    j=min((r*inv)%M or M for r in (7,4,3,2))
    lanes=CC.poles(j);assert sum(lanes).denominator%M==0
    return j

def birth_port(row):
    n,R,D0,K,lanes=row
    p11,p13=(prime_power_part(D0,p) for p in (11,13))
    Q=p11*p13
    assert p11>=floor_power(n,11) and p13>=floor_power(n,13)
    assert D0%Q==0 and 16*Q>10*n
    return p11,p13,Q

def sharp_width(V,n):
    if not 1<=n<=V:raise ValueError("positive ranks")
    return V-1 if n>1 and V>n else 0

def typed_decode(V,n,res,width=None):
    """Decode complete carry from the typed binary residue, not generic signed CRT."""
    k=sharp_width(V,n) if width is None else width
    if type(k) is not int or k<sharp_width(V,n) or not 0<=res<2**k:raise ValueError("binary aperture")
    original=(V,n,res,k);w=[]
    while n>1 and V>n:
        d=(res-3**(n-1))%2**k
        a=(d&-d).bit_length()-1 if d else k
        if not 1<=a<=V-n+1:raise ValueError("invalid typed residue")
        w.append(a);V-=a;n-=1;res=d>>a;k-=a
    w.extend([1]*n if V==n else [V])
    m=GT.mark(w);V,n,res,k=original
    if (m.V,m.n,m.C%2**k)!=(V,n,res):raise ValueError("unrealizable typed residue")
    return m,tuple(w)

def port_event(e):
    """Aligned *declared* one native Talisman row per accelerated turn.
    Four binary bits suffice for the generic signed B aperture. All other
    signed values retain explicit bounds; carry decoded from typed residue.
    """
    raw=raw_budget(e);rows=list(CC.talisman_rows(e.n));out=[]
    for i,row in enumerate(rows,1):
        p11,p13,odd=birth_port(row)
        V=raw["V"][i];c=raw["C"][i];width=sharp_width(V,i)
        res=c%2**width;m,w=typed_decode(V,i,res,width)
        assert w==e.word[:i] and m.C==c
        # Compare actual masked odd CRT lanes, not synthetic independent source data.
        report=[]
        for p in (p11,p13):
            turn=CC.masked_report(row[1],c,p)
            assert turn==F(c%p,p)
            report.append(int(turn*p))
        b=DB.masked_seam(raw["B"][i],5*i,row,odd,4)
        assert b["decoded"]==raw["B"][i]
        others={}
        for k in ("F","T","d","b","f","u","q","x","F0","L","L1","E"):
            v=raw[k][i]
            bound=5*V if k in ("F","T","d","b","f","u") else abs(v)
            bits=V+4 if k in ("F","T","d","b","f","u") else (2*bound).bit_length()+1
            t=DB.masked_seam(v,bound,row,odd,bits);assert t["decoded"]==v
            others[k]=v
        out.append(dict(i=i,row=row,odd=odd,p11=p11,p13=p13,bits_B=4,typed_width=width,
                        binary=res,odd_carry=tuple(report),C=c,B=b["decoded"],other=others,
                        prefix_q=raw["q"][i],x=raw["x"][i],word=w))
    return dict(event=e,raw=raw,ports=out)

def block_budget(w):
    # CV local cost on literal word, distinct from a first-hitting assertion.
    r=[CV.rank(a) for a in w]
    B=sum(z.added for z in r);F0=sum(z.surplus for z in r)
    return B,F0,B-F0

def fibonacci_budget(word,k,q=0):
    """Retain every actual valuation word and its carry across CA substitution."""
    if k<1:raise ValueError("positive substitution depth")
    w=tuple(word);out=[]
    for j in range(k+1):
        e=D.event(w,q);B,F0,d=block_budget(w)
        assert (B,F0,d)==(sum(CV.rank(a).added for a in w),sum(CV.rank(a).surplus for a in w),5*(2*e.n-e.V))
        if j:
            parent=out[-1]["event"]
            assert (e.V,e.n)==(parent.V+parent.n,parent.V)
            assert B==5*(parent.V-parent.n) and F0==0
            assert C.unsigma(w)==parent.word
            assert C.sigma_mark(GT.mark(parent.word))==GT.mark(w)
        if j>=2:assert B==5*out[-2]["event"].n
        out.append(dict(event=e,B=B,F=F0,d=d))
        w=C.sigma(w)
    return out

def root_cover(M=1001,cap=2000):
    """Finite proof DAG: each exact edge has first-hit remaining turn rank.
    A path can be reconstructed with all ordered valuations/full carry.
    """
    if type(M) is not int or M<3 or type(cap) is not int or cap<1:raise ValueError("finite cover")
    rows={1:(0,0,1)}
    for x in range(1,M,2):
        u=x;pending=[];seen=set()
        while u not in rows:
            if u in seen or len(pending)>=cap:raise ValueError("cover not certified")
            seen.add(u)
            t=3*u+1;a=(t&-t).bit_length()-1;y=t>>a
            pending.append((u,a,y));u=y
        for z,a,y in reversed(pending):rows[z]=(rows[y][0]+1,a,y)
    assert verify_cover(M,rows)
    return rows

def verify_cover(M,rows):
    if type(M) is not int or M<3 or rows.get(1)!=(0,0,1) or any(x not in rows for x in range(1,M,2)):return False
    for x,(r,a,y) in rows.items():
        if x==1:continue
        if not all(type(t) is int for t in (x,r,a,y)):return False
        if not(x>0 and x%2 and y>0 and y%2 and r>0 and a>0):return False
        if y not in rows or rows[y][0]!=r-1 or 2**a*y!=3*x+1:return False
    return True

def calibrated_floor(e,cover,M=1001):
    CV.validate(e)
    if not verify_cover(M,cover) or any(x<M for x in e.states):raise ValueError("requires certified floor and all positive states above it")
    z=ratio_receipt(e);base=F(4*M,3*M+1)
    lower=base**e.n*F(e.states[-1],e.states[0])
    assert z["price"]>=lower and z["d"]>=5*ceil_log2(lower)
    out=dict(z,base=base,lower=lower,lower_debt=5*ceil_log2(lower))
    if base**500>2**207:
        # log2(x_end/x_start) >= -ceil(log2(x_start/M)).
        rate=F(207,100)*e.n-5*ceil_log2(F(e.states[0],M))
        assert z["d"]>=rate;out["rational_lower"]=rate
    return out

def fibonacci_horizon(e,cover,M=1001):
    """Exact exponential source-height certificate for a finite standard Fibonacci prefix."""
    CV.validate(e)
    if not verify_cover(M,cover):raise ValueError("invalid rooted cover")
    w=(2,)
    while len(w)<e.n:w=C.sigma(w)
    if e.word!=w[:e.n]:raise ValueError("not standard Fibonacci prefix")
    assert all(w[i:i+3]!=(2,2,2) for i in range(len(w)-2))
    # All positive low seeds hit root in <=L accelerated turns.
    L=max(cover[x][0] for x in range(1,M,2))
    if e.states[0]<0:
        t=e.n;base=F(3);minimum=1
    else:
        t=max(0,e.n-L-3);base=F(3)+F(1,M);minimum=M
        if not t:return dict(event=e,usable=0,cover_depth=L,lower=F(1))
        assert min(e.states[:t+1])>=M
    m=GT.mark(e.word[:t]);V=m.V
    # FR-05 proven prefix discrepancy, checked exactly via Q(phi) in finite probe.
    assert C.FR.qsign((V+1,-t))>0 and C.FR.qsign((-V-1,t+1))>0
    assert V>=8*t//5
    bound=F(minimum*2**(8*t//5))/base**t
    strong=F(abs(e.states[t])*2**V)/base**t
    assert abs(e.states[0])>=strong>=bound
    return dict(event=e,usable=t,cover_depth=L,base=base,lower=bound,strong=strong)

def gamma_calibrated(e,cover,M=1001,shape=F(1,2),rho=F(1,3)):
    """Apply the certified floor envelope to every prefix on the common tape."""
    z=calibrated_floor(e,cover,M)
    g=gamma_budget(e,shape,rho)
    lower=[0]
    for i,x in enumerate(e.states[1:],1):
        lower.append(5*ceil_log2(z["base"]**i*F(x,e.states[0])))
    assert all(a>=b for a,b in zip(g["raw"]["d"],lower))
    L=GC.apply(shape,rho,lower)
    assert all(a>=b for a,b in zip(g["filtered"]["d"],L))
    return dict(g,calibrated_lower=lower,filtered_calibrated_lower=L)

def cover_document(M=1001):
    rows=root_cover(M)
    return {"floor":M,"edges":[[x,*rows[x]] for x in sorted(rows)],
            "seed_count":len(range(1,M,2)),"max_seed_turns":max(rows[x][0] for x in range(1,M,2)),
            "meaning":"[odd source, remaining root turns, valuation, exact odd successor]; root is [1,0,0,1]"}
