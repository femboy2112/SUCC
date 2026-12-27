"""Exact Syracuse marginal, marked entropy, affine attractor and Gamma receipts.
No assertion that Haar represents selected ordinary integer orbits.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import importlib.util
import sys
import hashlib
from math import comb

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("er_sustentatio",HERE.parent.parent/"2026-12-26/principia_sustentationis_virasorianae/sustentatio.py")
SV=importlib.util.module_from_spec(sp);sys.modules[sp.name]=SV;sp.loader.exec_module(SV)
CV=SV.CV;D=SV.D;GT=SV.GT;GC=SV.GC;CC=SV.CC;DB=SV.DB

@dataclass(frozen=True)
class Law:
    n:int
    den:int
    counts:tuple
    def p(self,r):return F(self.counts[r%len(self.counts)],self.den)
    def hash(self):
        h=hashlib.sha256()
        for x in (self.n,self.den,*self.counts):
            b=x.to_bytes(max(1,(x.bit_length()+7)//8),"big")
            h.update(len(b).to_bytes(8,"big"));h.update(b)
        return h.hexdigest()
    def verify(self):
        return len(self.counts)==3**self.n and sum(self.counts)==self.den and all(x>=0 for x in self.counts)

def next_law(old):
    """Exact infinite geometric exponent fold via cyclic resolvent 2P=T(P+nu)."""
    n=old.n+1;M=3**n;L=2*3**(n-1);b=pow(2,-1,M)
    orbit=[1]
    for _ in range(1,L):orbit.append(orbit[-1]*b%M)
    assert orbit[-1]*b%M==1 and len(set(orbit))==L
    v=[old.counts[(r-1)//3] if r%3==1 else 0 for r in orbit]
    assert sum(v)==old.den
    Q=2**L-1
    p0=sum((v[-a]*(1<<(L-a)) for a in range(1,L+1)))
    p=[p0]
    for j in range(1,L):
        z=p[-1]+Q*v[j-1];assert z%2==0;p.append(z//2)
    assert 2*p0==p[-1]+Q*v[-1]
    out=[0]*M
    for r,c in zip(orbit,p):out[r]=c
    ans=Law(n,old.den*Q,tuple(out))
    assert ans.verify() and all(ans.counts[r]>0 for r in orbit)
    assert all(sum(ans.counts[r+k*3**old.n] for k in range(3))==old.counts[r]*Q for r in range(3**old.n))
    return ans

def direct_next(old):
    """Independent modular pushforward, sums the full geometric tail per residue."""
    M=3**(old.n+1);L=2*3**old.n;Q=(1<<L)-1
    out=[0]*M
    for x,w in enumerate(old.counts):
        if not w:continue
        for a in range(1,L+1):
            y=(3*x+1)*pow(2,-a,M)%M
            out[y]+=w*(1<<(L-a))
    return Law(old.n+1,old.den*Q,tuple(out))

def laws(n):
    if type(n) is not int or n<0:raise ValueError("nonnegative depth")
    out=[Law(0,1,(1,))]
    for _ in range(n):out.append(next_law(out[-1]))
    return out

def oscillation(old,new):
    if new.n!=old.n+1 or new.den%old.den:raise ValueError("adjacent laws")
    Q=new.den//old.den;M=len(old.counts)
    return F(sum(abs(3*c-Q*old.counts[y%M]) for y,c in enumerate(new.counts)),3*new.den)

# Certified dyadic-log interval: finite rational atanh series, rigorous geometric tail.
SCALE=1<<32
GRID=1<<16
def ln_unit(x,terms=12):
    x=F(x)
    if not 1<=x<=2:raise ValueError("normalized ln domain")
    z=(x-1)/(x+1);zz=z*z;v=z;tot=F()
    for j in range(terms):
        tot+=2*v/(2*j+1);v*=zz
    return tot,tot+2*v/((2*terms+1)*(1-zz))
LN2=ln_unit(2)

def floor_int(x):return x.numerator//x.denominator
def ceil_int(x):return -floor_int(-x)

@lru_cache(maxsize=GRID+1)
def mantissa(k):
    lo,_=ln_unit(F(k,GRID));_,hi=ln_unit(F(k+1,GRID))
    return floor_int(lo/LN2[1]*SCALE),ceil_int(hi/LN2[0]*SCALE)

def log2_enclosure(num,den=1):
    """Enclose log2(num/den) in exact rationals with common denominator SCALE."""
    if num<=0 or den<=0:raise ValueError("positive ratio")
    k=num.bit_length()-den.bit_length()
    if k>=0:
        if num<den<<k:k-=1
    elif num<<(-k)<den:k-=1
    if k>=0:den<<=k
    else:num<<=-k
    assert den<=num<2*den
    if num==den:return F(k),F(k)
    j=num*GRID//den
    lo,hi=mantissa(j);return F(k*SCALE+lo,SCALE),F(k*SCALE+hi,SCALE)

def entropy(law):
    dlo=dhi=0
    for c in law.counts:
        if c:
            lo,hi=log2_enclosure(law.den,c)
            dlo+=c*int(lo*SCALE);dhi+=c*int(hi*SCALE)
    return F(dlo,law.den*SCALE),F(dhi,law.den*SCALE)

def entropy_rows(ls):
    l3,h3=log2_enclosure(3);out=[]
    old=(F(0),F(0))
    for l in ls:
        h=entropy(l);n=l.n
        increment=(h[0]-old[1],h[1]-old[0]) if n else (F(0),F(0))
        delta=(n*l3-h[1],n*h3-h[0])
        hidden=(2*n-h[1],2*n-h[0])
        out.append(dict(n=n,H=h,h=increment,D=delta,hidden=hidden,
            letter_hidden=(2-increment[1],2-increment[0]) if n else (F(0),F(0))))
        old=h
    return out

def entropy_gamma(ls,shape=F(1,2),rho=F(1,3)):
    """Rational outer enclosures on entropies; exact formal log-lane transport separately."""
    shape,rho=F(shape),F(rho)
    if not shape>0 or not 0<=rho<=1:raise ValueError("positive Gamma")
    rows=entropy_rows(ls);n=range(len(rows));ramp=GC.apply(shape,rho,list(n));mass=GC.apply(shape,rho,[1]*len(rows))
    out={}
    for k in ("H","D","hidden"):
        a,b=zip(*(r[k] for r in rows))
        out[k]=list(zip(GC.apply(shape,rho,a),GC.apply(shape,rho,b)))
    l3,h3=log2_enclosure(3)
    for i in n:
        pred=( (2-h3)*ramp[i]+out["D"][i][0],(2-l3)*ramp[i]+out["D"][i][1])
        assert max(pred[0],out["hidden"][i][0])<=min(pred[1],out["hidden"][i][1])
    return dict(rows=rows,filtered=out,ramp=ramp,mass=mass)

def formal_entropy_gamma(ls,shape=F(1,2),rho=F(1,3)):
    """H=Σ rational coefficient * log2(integer ratio). Formal transport/inverse.
    Tokens are not presumed linearly independent logs.
    """
    raw=[]
    for law in ls:
        lane={}
        for c in law.counts:
            if c:
                k=F(law.den,c)
                if k!=1:lane[k]=lane.get(k,F())+F(c,law.den)
        raw.append(lane)
    tokens=sorted(set().union(*(r.keys() for r in raw)))
    out={k:GC.apply(shape,rho,[r.get(k,F()) for r in raw]) for k in tokens}
    for k,v in out.items():assert GC.apply(-shape,rho,v)==[r.get(k,F()) for r in raw]
    return dict(raw=raw,filtered=out)

def projected(e):
    CV.validate(e);M=3**e.n
    r=e.C*pow(2,-e.V,M)%M
    assert r==e.states[-1]%M
    return r

def posterior(e,law,with_ports=True):
    """One exact tagged posterior atom, all original signed carry and deck retained."""
    r=projected(e)
    if law.n!=e.n:raise ValueError("endpoint depth")
    p=law.p(r);mass=F(1,2**e.V)
    assert p>=mass
    fiber=rank_fibres(e.n,e.V).get((e.V,r),0)
    assert fiber>=1
    out=dict(event=e,residue=r,probability=p,mass=mass,posterior=mass/p,
             V=e.V,C=e.C,L=e.L,L1=e.L1,E=e.E,fiber_count=fiber,rank_posterior=F(1,fiber))
    if with_ports:
        ports=SV.port_event(e);row=ports["ports"][-1]["row"];odd=ports["ports"][-1]["odd"]
        aux={}
        for k,v in (("residue",r),("law_den",law.den),("law_count",law.counts[r]),
                    ("mass_den",2**e.V),("posterior_num",(mass/p).numerator),("posterior_den",(mass/p).denominator),("fiber_count",fiber)):
            z=DB.masked_seam(v,abs(v),row,odd,(2*abs(v)).bit_length()+1)
            assert z["decoded"]==v;aux[k]=z["decoded"]
        out.update(ports=ports,probability_ports=aux)
    return out

def recent_series(recent):
    """Most recent-first input; exact common R and Q3 partial sum."""
    word=tuple(recent);V=0;z=F()
    for j,a in enumerate(word):
        if type(a) is not int or a<1:raise ValueError("positive valuation")
        V+=a;z+=F(3**j,2**V)
    m=GT.mark(tuple(reversed(word)))
    assert z==F(m.C,m.P)
    return z

def vp(x,p):
    x=F(x)
    if not x:raise ValueError("nonzero valuation")
    a,b=abs(x.numerator),x.denominator;k=0
    while a%p==0:a//=p;k+=1
    while b%p==0:b//=p;k-=1
    return k

def real_ternary_coupling(word,x=F(1,2),y=F(-5,4)):
    a0,b0=F(x),F(y)
    if a0==b0:raise ValueError("distinct initial conditions")
    x,y=a0,b0
    for a in word:
        x=(3*x+1)/2**a;y=(3*y+1)/2**a
    m=GT.mark(word);assert x-y==F(m.H,m.P)*(a0-b0)
    assert vp(x-y,3)==m.n+vp(a0-b0,3)
    return dict(x=x,y=y,ratio=F(m.H,m.P),valuation=vp(x-y,3))

def reciprocal_gamma(word,shape=F(1,2),rho=F(3,4)):
    """Finite exact filter in both places; p-integrality tested for common attenuation."""
    w=tuple(word);v=[F()]
    for a in w:v.append((3*v[-1]+1)/2**a)
    out=GC.apply(shape,rho,v)
    assert GC.apply(-shape,rho,out)==v
    co=[z*rho**j for j,z in enumerate(GC.coefficients(shape,len(v)))]
    if vp(shape,3)>=0 and rho and vp(rho,3)>0:
        assert all(not z or vp(z,3)>=j*vp(rho,3) for j,z in enumerate(co))
        assert all(not z or vp(z,3)>=0 for z in out)
    return dict(raw=v,filtered=out,coefficients=co)

def stopped_products(N,u):
    """Finite exact first-hit distribution in original and tilted measures.
    Prune V>2N: cannot hit u>=1 by time N. No independent sampling.
    """
    u=F(u)
    if N<1 or u<=1:raise ValueError("positive horizon, barrier>1")
    live={0:(F(1),F(1))};hit={}
    for j in range(1,N+1):
        nxt={}
        for V,(p,t) in live.items():
            for a in range(1,2*N-V+1):
                W=V+a;M=F(3**j,2**W)
                z=p/F(2)**a;s=t*F(3,4**a)
                assert z*M==s
                if M>=u:
                    assert M<F(3,2)*u
                    x,y=hit.get((j,W),(F(),F()));hit[(j,W)]=(x+z,y+s)
                else:
                    x,y=nxt.get(W,(F(),F()));nxt[W]=(x+z,y+s)
        live=nxt
    P=sum(p for p,t in hit.values());T=sum(t for p,t in hit.values())
    assert F(2,3)*T/u<=P<=T/u<=1/u
    return dict(P=P,tilted=T,hits=len(hit))

def rank_mass(n,V):
    if not 1<=n<=V:raise ValueError("positive ranks")
    return F(comb(V-1,n-1),2**V)

def haar_cost_moments():
    # Exact moments via geometric series derivatives, see manuscript.
    return dict(E_a=F(2),Var_a=F(2),E_B=F(5,2),E_F=F(5,2),E_u=F(0),E_T=F(5),
                Var_B=F(25,4),Var_F=F(125,4),Cov_BF=F(-25,4),Var_u=F(50),
                tilted_E_a=F(4,3),tilted_E_B=F(15,4),tilted_E_F=F(5,12),tilted_E_u=F(10,3))

def expected_gamma_cost(n,shape=F(1,2),rho=F(1,3)):
    if n<1:raise ValueError("nonempty horizon")
    m=haar_cost_moments()
    ramp=GC.apply(shape,rho,list(range(n+1)))
    g=[z*rho**j for j,z in enumerate(GC.coefficients(shape,n))]
    energy=m["Var_u"]*sum((n-j)*z*z for j,z in enumerate(g))
    return dict(mean_B=[m["E_B"]*x for x in ramp],mean_F=[m["E_F"]*x for x in ramp],
                mean_u=[F() for _ in ramp],expected_energy=energy)

def rank_fibres(n,Vmax):
    """Exact count of words by (V,Y mod3^n) up to rank cap; no tail renormalization."""
    if type(n) is not int or type(Vmax) is not int or not 1<=n<=Vmax:raise ValueError("positive rank cap")
    dp={(0,0):1}
    for i in range(1,n+1):
        M=3**i;inv=pow(2,-1,M)
        powers=[1]
        for _ in range(Vmax):powers.append(powers[-1]*inv%M)
        out={}
        for (V,r),count in dp.items():
            for a in range(1,Vmax-V-(n-i)+1):
                k=(V+a,(3*r+1)*powers[a]%M)
                out[k]=out.get(k,0)+count
        dp=out
    totals={}
    for (V,r),c in dp.items():totals[V]=totals.get(V,0)+c
    assert all(totals[V]==comb(V-1,n-1) for V in range(n,Vmax+1))
    return dp
