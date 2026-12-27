"""Literal finite prime banks and exact three-port contrast (not a normality test)."""
from fractions import Fraction as F
from itertools import product
from math import lcm, prod, isqrt
from collections import defaultdict, Counter
from pathlib import Path
import importlib.util
HERE = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location("ct_parent", HERE.parent.parent/"2026-12-25"/"principia_cohaerentiae_cyclotomicae"/"coherence.py")
CC = importlib.util.module_from_spec(sp); sp.loader.exec_module(CC)
CORE = CC.P
LANES = CC.G.LANE_SOURCE.LANES

def val(n,p):
    if not n: raise ValueError("zero valuation")
    n=abs(n); a=0
    while n%p==0: a+=1; n//=p
    return a

def order(p):
    x=16%p; d=1
    while x!=1: x=x*16%p; d+=1
    return d

def coset(primes):
    primes=tuple(primes)
    if len(set(primes))!=len(primes) or any(p<5 or any(p%d==0 for d in range(2,isqrt(p)+1)) for p in primes):
        raise ValueError("distinct primes >= 5")
    L=lcm(24,*(order(p) for p in primes))
    return L,{p:val(16**L-1,p) for p in primes}

def orbit_certificate(p,a,L,s):
    q=p**a; t=p**max(0,a-s)
    orbit=[pow(16,L*j,q) for j in range(t)]
    assert len(set(orbit))==t
    if a>s: assert set(orbit)=={1+p**s*j for j in range(t)}
    support=sum((x-1)%p**max(0,a-s)==0 for x in orbit)
    assert t*support<=q
    return dict(p=p,a=a,period=t,support=support,square_bound=t*support,dc_zero=a>s)

def int_power_floor(p,B,num,den):
    x=1
    while (x*p)**den<=B**num: x*=p
    return x

def plan(B,exponents):
    primes=tuple(exponents); L,s=coset(primes); r=len(primes)
    q={p:p**a for p,a in exponents.items()}
    if prod(q.values())**4<=B**7: return dict(L=L,s=s,H=1,strides={},survivor=None)
    den=8*r*r
    H=int_power_floor(2,B,1,den) # power-of-two H, within factor two of B^delta
    survivor=max(primes,key=q.get)
    strides={p:int_power_floor(p,B,den-1,den) for p in primes if p!=survivor}
    return dict(L=L,s=s,H=H,strides=strides,survivor=survivor)

def derivative_certificate(B,exponents):
    a=plan(B,exponents); L=a["L"]; s=a["s"]; H=a["H"]
    results=[]
    for js in product(range(1,H),repeat=len(a["strides"])):
        if not a["strides"]: break
        d=exponents.copy()
        for p,j in zip(a["strides"],js):
            delta=j*a["strides"][p]
            for q in d:
                old=d[q]; d[q]=max(0,old-s[q]-val(delta,q))
                modulus=q**old
                z=(pow(16,L*delta,modulus)-1)%modulus if modulus>1 else 0
                assert d[q]==(old-val(z,q) if z else 0)
        results.append(d)
    return dict(plan=a,derivatives=results)

def delivery(n,p,k=None,cutoff=None):
    rows=[]
    for off,w in LANES:
        den=8*(n-1)+off; a=val(den,p)
        if a==0 or (k is not None and a>k) or (cutoff is not None and p**a<cutoff): continue
        q=p**a
        rows.append((den,w,a,F(w*pow(den//q,-1,q),q)))
    return rows

def shallow_force(n,p,k):
    f=sum((x[3] for x in delivery(n,p,k=k)),F())*p**k
    assert f.denominator==1
    return int(f)%p**k

def shallow_period(p,k):
    return 2**(2*k) if p==2 else (p-1)*p**(3*k)

def shallow_certificate(p,k):
    q=p**k; J=shallow_period(p,k); transient=(k+3)//4 if p==2 else 0
    u=0; vals=[]
    for n in range(1,2*J+transient+1):
        u=(16*u+shallow_force(n,p,k))%q; vals.append(u)
    assert vals[transient:transient+J]==vals[transient+J:transient+2*J]
    return dict(p=p,k=k,period=J,transient=transient)

def bank(start,end,cutoffs,shallow):
    """Signed deliveries before mod 1. Exact complementary carry at every row."""
    if not 1<=start<=end: raise ValueError("range")
    if any(p**shallow.get(p,0)>=q for p,q in cutoffs.items()): raise ValueError("overlapping depths")
    deep={p:F() for p in cutoffs}; low={p:F() for p in shallow}; raw=F(); out=[]
    epoch=0
    for n in range(1,end+1):
        lanes=[(8*(n-1)+off,w) for off,w in LANES]
        force=sum((F(w,d) for d,w in lanes),F()); raw=16*raw+force
        ds={p:delivery(n,p,cutoff=q) for p,q in cutoffs.items()}
        ls={p:delivery(n,p,k=k) for p,k in shallow.items()}
        if any(ds.values()): epoch+=1
        for states,records in ((deep,ds),(low,ls)):
            for p in states: states[p]=16*states[p]+sum((x[3] for x in records[p]),F())
        comp=raw-sum(deep.values(),F())-sum(low.values(),F())
        assert raw==comp+sum(deep.values(),F())+sum(low.values(),F())
        if n>=start: out.append(dict(n=n,lanes=lanes,force=force,raw=raw,deep=deep.copy(),shallow=low.copy(),complement=comp,deep_deliveries=ds,shallow_deliveries=ls,epoch=epoch))
    return out

def cadd(x,y): return (x[0]+y[0],x[1]+y[1])
def csub(x,y): return (x[0]-y[0],x[1]-y[1])
def cmul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def cscale(x,a): return (x[0]*a,x[1]*a)
def csum(xs): return tuple(map(sum,zip(*xs))) if xs else (F(),F())
def cconj(x): return (x[0],-x[1])
def norm2(x): return x[0]**2+x[1]**2
def unit(turn):
    I=CC.C.IO.I; a,b,c,d=I.unit(turn)
    return (F(a+b,2*I.SCALE),F(c+d,2*I.SCALE)),F(b-a+d-c,2*I.SCALE)
def root4(j): return ((F(1),F()),(F(),F(1)),(F(-1),F()),(F(),F(-1)))[j%4]

def contrast(samples,K=4,h=1):
    """samples: (clock/epoch, auxiliary bins, 3 core bins, Gaussian rational W).
    Empty cells get 0, all cell counts retained. No fitted phase alignment."""
    if K not in (2,4) or h%K==0: raise ValueError("nontrivial exact root grid")
    assert samples
    groups=Counter(); counts=Counter(); sums=defaultdict(lambda:(F(),F()))
    actual=[]; auxn=len(samples[0][1]); cells=list(product(range(K),repeat=3)); auxiliaries=list(product(range(K),repeat=auxn))
    for R,y,b,w in samples:
        assert len(b)==3 and len(y)==auxn
        groups[R]+=1; counts[R,y,b]+=1; sums[R,y,b]=cadd(sums[R,y,b],w)
        actual.append(cmul(root4(h*sum(b)*4//K),w))
    N=len(samples); delta=F(); G=(F(),F()); Dn=F(); raw=(F(),F())
    for R,m in groups.items():
        weight=F(m,N*K**(3+auxn))
        for y in auxiliaries:
            g={b:cscale(sums[R,y,b],F(1,counts[R,y,b])) if counts[R,y,b] else (F(),F()) for b in cells}
            d=g.copy()
            for i in range(3):
                d={b:csub(d[b],cscale(csum([d[b[:i]+(k,)+b[i+1:]] for k in range(K)]),F(1,K))) for b in cells}
            for b in cells:
                z=root4(h*sum(b)*4//K)
                delta+=abs(F(counts[R,y,b],N)-weight)
                G=cadd(G,cscale(cmul(z,d[b]),weight))
                raw=cadd(raw,cscale(cmul(z,g[b]),weight))
                Dn+=weight*norm2(d[b])
    assert G==raw and norm2(G)<=Dn
    A=cscale(csum(actual),F(1,N))
    return dict(actual=A,reference=G,triple_norm_squared=Dn,l1_discrepancy=delta,cells=len(counts),rows=N,groups=len(groups),max_receiver_norm_squared=max(norm2(w) for _,_,_,w in samples))

def literal_probe(B=32,aux=(7,),K=2,width=4):
    primes=CORE+tuple(aux); cuts={p:p for p in primes}; shallow={2:3,3:1}
    rows=bank(B,2*B-1,cuts,shallow)
    parent=CC.signed_lane_ports(B,2*B-1,{p:p for p in CORE})
    assert all(x["raw"]==y["raw"] and all(x["deep"][p]==y["ports"][p] for p in CORE) for x,y in zip(rows,parent))
    d=0
    while 16**d<B**4: d+=1
    high=16**(d+1); N=2*B+d+width+16
    J=bank(N,N,cuts,shallow)[0]["raw"]; cap=CC.C.IO.SRC.forcing(N+1)/15
    weights=CC.C.IO.V.crew_prior(width)["weights"]
    zs=[]; ws=[]; errs=[]
    for row in rows:
        t=row["n"]+d+1; u=J*F(16)**(t-N)
        port=high*sum((row["deep"][p] for p in CORE),F())
        # All signed auxiliary, shallow, complementary and analytic carry remains in W.
        z,ez=unit(u); w,ew=unit(u-port)
        e=7*cap*F(16)**(t-N)
        zs.append(z); ws.append(w); errs.append(max(ez,ew)+e)
    # Zero-extended, unnormalized finite Gamma convolution, no circular seam.
    filt=[csum([cscale(zs[t-j],w) for j,w in enumerate(weights) if t>=j]) for t in range(B)]
    adj=[csum([cscale(filt[t+j],w) for j,w in enumerate(weights) if t+j<B]) for t in range(B)]
    samples=[]; selected=[]
    for row,w,y in zip(rows,ws,adj):
        bins=tuple(int(K*((high*row["deep"][p])%1)) for p in primes)
        # A coarse clock only, rather than singleton epochs, for finite calibration.
        R=row["n"]%2
        samples.append((R,bins[3:],bins[:3],w))
        selected.append((R,bins[3:],bins[:3],cmul(cconj(y),w)))
    err=max(errs)
    return dict(B=B,prime_bank=primes,K=K,source_rows=len(rows),weights=weights,
                missing_weight=1-sum(weights),unit_error=err,
                receiver_error=2*err+err**2,literal=contrast(samples,K),gamma=contrast(selected,K),
                lift=16**d,gamma_energy=sum((norm2(y) for y in filt),F())/B)

def periodic_restart(B=96,clock=12,primes=CORE+(7,17)):
    """Single same-force foreign ancestor. No mutation to the native stream."""
    if clock not in (12,24): raise ValueError("primitive clock")
    s=B; N=2*B+20
    M=lcm(*(d for n in range(1,s+1) for d in (2*n-1,4*n-1,8*n-7,8*n-3)))
    Q=M
    for p in set(primes)|{2,3}:
        while Q%p==0: Q//=p
    assert M%Q==0 and Q%2
    rr=bank(s,N,{p:p for p in primes},{2:3,3:1})
    J=rr[-1]["raw"]; G=J*F(16)**(s-N)
    target=F(1,16**clock-1)
    k=(Q*(target-G)).__floor__()
    if k%2==0:k-=1
    delta=F(k,Q)
    assert abs(target-G-delta)<F(2,Q)
    assert delta.numerator%2 and delta.denominator%2
    assert (rr[0]["raw"]+delta).denominator%2
    assert (delta/16).denominator%2==0 # predecessor audit
    for row in rr[:B]:
        n=row["n"]; shift=16**(n-s)*delta
        assert all(shift.denominator%p for p in primes)
        assert (row["raw"]+shift).denominator%2
        # actual source force remains exactly the same under homogeneous shift
        if n>s:
            assert row["raw"]+shift-16*(rr[n-s-1]["raw"]+shift/16)==row["force"]
    cap=CC.C.IO.SRC.forcing(N+1)/15
    error=F(2*16**(B-1),Q)+cap*F(16)**(2*B-1-N)
    return dict(B=B,clock=clock,primes=primes,Q_bits=Q.bit_length(),delta=delta,
                error=error,primitive_lower=CC.periodic_counter(clock)["coefficient_modulus_lower"],
                predecessor_rejected=True)
