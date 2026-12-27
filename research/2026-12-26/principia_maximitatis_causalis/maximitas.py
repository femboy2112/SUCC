"""Signed odd carrier, complete same-depth inverse envelope, cyclotomic deck lift."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from itertools import combinations
from math import comb
import sys,json,random,hashlib
base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/'principia_dualitatis_observatoris'))
import duality as du
sys.path.insert(0,str(base/'principia_solenoidis_adelici'))
import solenoid as so
cc=du.cc;rc=du.rc

def step(x):
    if type(x) is not int or x%2!=1:raise ValueError('signed odd integer')
    a=cc.valuation(3*x+1);y=(3*x+1)//2**a
    assert (y>0)==(x>0)
    return y,a

def trace(x,n):
    w=[];xs=[x]
    for _ in range(n):
        x,a=step(x);w.append(a);xs.append(x)
    return tuple(w),xs

def boundary(y,n,A,C):
    if type(y) is not int or y%2!=1:raise ValueError('signed odd terminal')
    w=cc.decode(n,A,C);p=2**A;h=3**n
    if du.mark(w)!=(n,A,C) or (p*y-C)%h:raise ValueError('invalid boundary')
    x=(p*y-C)//h
    if x%2!=1 or (x>0)!=(y>0):raise ValueError('invalid signed source')
    ww,xs=trace(x,n)
    if ww!=w or xs[-1]!=y:raise ValueError('illegal replay')
    return x,w,xs

def unit_inverse(y,n):
    """Construct one n-preimage at A<=4n−2, ending with unrestricted source."""
    if n<1 or y%2!=1 or y%3==0:raise ValueError('odd ternary unit')
    a_rev=[];z=y
    for j in range(n):
        a=1 if z%3==2 else 2
        if j<n-1 and ((2**a*z-1)//3)%3==0:a+=2
        z=(2**a*z-1)//3;a_rev.append(a)
        if j<n-1:assert z%3
    w=tuple(reversed(a_rev));assert sum(w)<=4*n-2 and trace(z,n)[0]==w
    return z,w

def dp(N,K):
    # (A,C mod3^n) -> (count,min C,min word,max C,max word)
    row={(0,0):(1,0,(),0,())};rows=[row]
    for n in range(1,N+1):
        h=3**n;nx={}
        for (s,r),(m,lo,lw,hi,hw) in row.items():
            p=2**s;rr=(3*r+p)%h;l=3*lo+p;u=3*hi+p
            for a in range(1,K-s+1):
                key=(s+a,rr);old=nx.get(key)
                if old is None:nx[key]=(m,l,lw+(a,),u,hw+(a,))
                else:
                    cnt,low,v,high,w=old
                    if l<low:low,v=l,lw+(a,)
                    if u>high:high,w=u,hw+(a,)
                    nx[key]=(cnt+m,low,v,high,w)
        row=nx;rows.append(row)
    return rows

def brute(N,K):
    rows=[{(0,0):(1,0,(),0,())}]
    for n in range(1,N+1):
        row={}
        for A in range(n,K+1):
            for w in du.compositions(A,n):
                C=du.mark(w)[2];key=(A,C%3**n)
                if key not in row:row[key]=(1,C,w,C,w)
                else:
                    cnt,l,lw,h,hw=row[key]
                    if C<l:l,lw=C,w
                    if C>h:h,hw=C,w
                    row[key]=(cnt+1,l,lw,h,hw)
        rows.append(row)
    return rows

def table(n,row):
    """All terminal odd residue classes. Four winner charts, with exact density."""
    h=3**n;groups={};count=defaultdict(int)
    inv={A:pow(2**A,-1,h) for A in range(n,6*n-1)}
    for (A,r),(m,lo,lw,hi,hw) in row.items():
        if A>6*n-2:continue
        count[A]+=m
        y=(r*inv[A])%h;y=y if y%2 else y+h
        assert y%3 and 0<y<2*h
        P=2**A;xp=(P*y-hi)//h;xn=(P*(y-2*h)-lo)//h
        assert 0<xp<2*P and -2*P<xn<0 and xp%2 and xn%2
        p=(A,xp,hi,hw);z=(A,-xn,lo,lw)
        if y not in groups:groups[y]=[p,z,p,z]
        else:
            old=groups[y]
            for i,c in enumerate((p,z)):
                if c[:2]<old[i][:2]:old[i]=c
                if (c[1],c[0])<(old[i+2][1],old[i+2][0]):old[i+2]=c
    assert len(groups)==2*3**(n-1)
    assert all(count[A]==comb(A-1,n-1) for A in range(n,6*n-1))
    tail=sum((F(1,2**v[0][0]) for v in groups.values()),F())
    assert all(v[0][0]==v[1][0]<=4*n-2 for v in groups.values())
    # Exact Hölder bound: tail^3*(9-4sqrt(2))^n <= (2/3)*3^n.
    aa,bb=1,0
    for _ in range(n):aa,bb=9*aa-8*bb,9*bb-4*aa
    u=F(2,3)*3**n-tail**3*aa;v=-tail**3*bb
    assert v>=0 and (u>=0 or 2*v*v>=u*u)
    cp=sum(v[2][0]>v[0][0] for v in groups.values())
    cn=sum(v[3][0]>v[1][0] for v in groups.values())
    return groups,dict(n=n,cap=6*n-2,classes=len(groups),excluded_density=str(1-tail),tail_density=str(tail),excluded_float=float(1-tail),holder_exact=True,positive_central_clock_exceptions=cp,negative_central_clock_exceptions=cn,table_sha256=hashlib.sha256(repr(sorted(groups.items())).encode()).hexdigest())

def optimum(y,n,groups):
    h=3**n;y0=(y-1)%(2*h)+1;q=(y-y0)//(2*h)
    if y0 not in groups:raise ValueError('terminal not odd ternary unit')
    i=0 if q>=1 else 2 if q==0 else 3 if q==-1 else 1
    A,_,C,w=groups[y0][i]
    x,ww,xs=boundary(y,n,A,C);assert w==ww
    return dict(y=y,q=q,sign=1 if y>0 else -1,x=x,A=A,C=C,w=w,history=xs)

def brute_opt(y,n,K):
    h=3**n;best=None
    for A in range(n,K+1):
        for w in du.compositions(A,n):
            C=du.mark(w)[2]
            if (2**A*y-C)%h:continue
            x,_,_=boundary(y,n,A,C);item=(abs(x),A,C,w)
            if best is None or item[:2]<best[:2]:best=item
    return best

def canonical(x,w):
    n,A,C=du.mark(w);P=2**A;H=3**n
    xw,dx,yw,dy=cc.lattice(w);q=(x-xw)//dx;y=(H*x+C)//P
    assert x==xw+2*P*q and y==yw+2*H*q
    assert trace(x,n)[0]==tuple(w) and (x<0)==(q<0)==(y<0)
    return xw,yw,q,y

def fracpart(v,p):
    v=F(v);q=v.denominator
    while q%p==0:q//=p
    m=v.denominator//q
    return F(v.numerator*pow(q,-1,m)%m,m) if m>1 else F(0)

def character(g,h):
    h=F(h);z2,z3,zr=map(F,g)
    return (h*zr-so.local_fraction(h*z2,2)-so.local_fraction(h*z3,3))%1

def section(g):
    """Rational samples of canonical adelic section; deck in Z[1/6]."""
    z2,z3,zr=map(F,g);d=fracpart(z2,2)+fracpart(z3,3)
    d+= (zr-d).__floor__()
    s=(z2-d,z3-d,zr-d)
    assert 0<=s[2]<1 and s[0].denominator%2 and s[1].denominator%3
    q=d.denominator
    while q%2==0:q//=2
    while q%3==0:q//=3
    assert q==1
    return s,d

def lift(g,w):
    n,A,C=du.mark(w);l=F(3**n,2**A);c=F(C,2**A);s,d=section(g)
    target=tuple(l*z+c for z in g);st,dt=section(target)
    sb,k=section(tuple(l*z+c for z in s))
    assert sb==st and dt==l*d+k
    return st,dt,k

# Exact Q[z]/(z^4-z^2+1), coefficient chart; no complex rounding.
def ring(a=0):return (F(a),F(0),F(0),F(0))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,k):return tuple(k*x for x in a)
def mul(a,b):
    t=[F(0)]*7
    for i,x in enumerate(a):
        for j,y in enumerate(b):t[i+j]+=x*y
    for k in range(6,3,-1):t[k-2]+=t[k];t[k-4]-=t[k]
    return tuple(t[:4])
def power(a,n):
    out=ring(1)
    for _ in range(n):out=mul(out,a)
    return out
Z=(F(0),F(1),F(0),F(0));I=power(Z,3);W=power(Z,4)
AL=add(ring(1),I);BE=add(ring(1),scale(W,-1))
def conjugate(a):
    out=ring()
    for i,c in enumerate(a):out=add(out,scale(power(Z,11*i%12),c))
    return out

def ring_mark(w):
    n,A,C=du.mark(w)
    P=mul(power(scale(I,-1),A),power(AL,2*A))
    H=mul(power(scale(power(W,2),-1),n),power(BE,2*n))
    assert P==ring(2**A) and H==ring(3**n)
    return P,H,ring(C)

def ring_deck(g,w):
    """Four-coordinate adelic cover of Q(zeta12) / Z[1/6]^4."""
    n,A,C=du.mark(w)
    s=[];d=[];k=[]
    for i in range(4):
        if i==0:t,dt,kt=lift(g[i],w)
        else:
            l=F(3**n,2**A);origin,dd=section(g[i]);t,dt=section(tuple(l*z for z in g[i]))
            tt,kt=section(tuple(l*z for z in origin));assert tt==t and dt==l*dd+kt
        s.append(t);d.append(dt);k.append(kt)
    return s,d,k

def signed_phase(x,m):
    y,a=step(x);a0=1 if y%3==2 else 2;k=(a-a0)//2
    phi,_=du.vp.log4(3*x+1,m);ell,_=du.vp.log4(2**a0*y,m);theta=(-ell)%3**m
    wrap,r=divmod(k-phi,3**m);assert r==theta
    assert (k-theta)%3**m==0 if cc.valuation(x,3)>=m else cc.valuation((k-theta)%3**m,3)==cc.valuation(x,3)
    return dict(x=x,y=y,a=a,a0=a0,k=k,phi=phi,theta=theta,wrap=wrap,m=m)

def mask_tape(x,w,R,D):
    n,A,C=du.mark(w);xs=trace(x,n)[1]
    marks=[du.mark(w[:i]) for i in range(n+1)]
    d=27;assert D%d==0
    vals=xs+[m[2] for m in marks];L=max(1,*map(abs,vals))
    b=2**(2*L).bit_length();M=b*d;masked=[];residues=[]
    for v in vals:
        ph=cc.masked_report(R,v,d);r=int(d*ph)
        assert r==v%d
        decoded=cc.signed_decode((v%b+b*((r-v%b)*pow(b,-1,d)%d))%M,M,L)
        assert decoded==v and cc.masked_report(R,v+d,d)==ph
        masked.append(str(ph));residues.append(v%b)
    recon,ww,ys=boundary(xs[-1],n,A,C);assert (recon,ww,ys)==(x,tuple(w),xs)
    Q=[F(2**m[1],4**i) for i,m in enumerate(marks)]
    Y=[q*(v+1) for q,v in zip(Q,xs)];Z0=[q*(v-1) for q,v in zip(Q,xs)]
    Fys=[Y[0]]+[Q[i]*F(2**a-2,4) for i,a in enumerate(w)]
    Fzs=[Z0[0]]+[Q[i]*F(4-2**a,4) for i,a in enumerate(w)]
    assert cc.order(1,F(3,4),Fys)==Y and cc.order(1,F(3,4),Fzs)==Z0
    channels={}
    for name,seq in [('states',xs),('carry',[m[2] for m in marks]),('precision',Q),('plus',Y),('minus',Z0),('force_plus',Fys),('force_minus',Fzs)]:
        u=cc.order(F(1,2),F(1,3),seq);assert cc.order(F(-1,2),F(1,3),u)==list(map(F,seq))
        channels[name]=list(map(str,u))
    deck=[];ramified=[];gauges=[];amplitudes=[]
    for i in range(n+1):
        s,j,k=lift((F(x),)*3,w[:i]);assert s==(0,0,0) and j==xs[i];deck.append(str(j))
        pp,hh,co=ring_mark(w[:i]);assert scale(pp,xs[i])==add(scale(hh,x),co)
        ni,ai,ci=marks[i];P=2**ai;H=3**ni
        gauge=mul(power(AL,ai),power(BE,ni));assert mul(gauge,conjugate(gauge))==ring(P*H)
        gauges.append(gauge);amplitudes.append(scale(gauge,xs[i]))
        if i and D%H==0:
            assert 0<2*ci<P*H
            r=int(cc.masked_report(R,ci,H)*H)
            z=(ci%P+P*((r-ci%P)*pow(P,-1,H)%H))%(P*H)
            assert cc.signed_decode(z,P*H,ci)==ci
            ramified.append(dict(i=i,P=P,H=H,C=ci,raw_binary=ci%P,raw_ternary=r))
    # GT covariant Gamma, scalar ring gauge specialization on the signed deck.
    cfs=cc.coefficients(F(1,2),n+1);q=F(1,3);direct=[];invs=[]
    for i,g in enumerate(gauges):
        ni,ai,_=marks[i];invs.append(scale(conjugate(g),F(1,2**ai*3**ni)))
        u=ring()
        for j in range(i+1):u=add(u,scale(mul(mul(g,invs[j]),amplitudes[j]),cfs[i-j]*q**(i-j)))
        direct.append(u)
    expected=[scale(g,v) for g,v in zip(gauges,cc.order(F(1,2),q,xs))]
    assert direct==expected
    unframed=[mul(g,v) for g,v in zip(invs,direct)]
    decoded=[cc.order(F(-1,2),q,[v[k] for v in unframed]) for k in range(4)]
    assert decoded[0]==list(map(F,xs)) and all(not any(a) for a in decoded[1:])
    return dict(x=x,w=w,states=xs,marks=marks,L=L,moduli=(b,d),masked=masked,binary=residues,gamma=channels,deck=deck,ramified=ramified,covariant=[[str(z) for z in v] for v in direct],cuts=[rc.cut_seam(w,i) for i in range(n+1)],phase_rows=[signed_phase(v,5) for v in xs[:-1]])

def run():
    # Independent brute extrema and all-clock comparisons in small complete banks.
    small=dp(4,12);assert small==brute(4,12)
    rows=dp(8,46);tables=[];stats=[];checks=0;certs=[];holdouts=[]
    for n in range(1,9):
        g,s=table(n,rows[n]);tables.append(g);stats.append(s)
        rng=random.Random(1103+n)
        for y0 in list(sorted(g)) if n<=4 else rng.sample(sorted(g),160):
            for q in (-2**70,-2,-1,0,1,2**70):
                y=y0+2*3**n*q
                o=optimum(y,n,g);checks+=1
                z,w=unit_inverse(y,n);assert abs(o['x'])<=abs(z)
                if n<=3 and q in (-1,0): # direct all-clock brute
                    best=brute_opt(y,n,6*n-2);assert best[:2]==(abs(o['x']),o['A'])
                if q in (-1,0) and len(certs)<48:certs.append(o)
        for _ in range(300):
            x=2*rng.randrange(-10**7,10**7)+1;w,xs=trace(x,n);o=optimum(xs[-1],n,g)
            assert abs(o['x'])<=abs(x);checks+=1
            if abs(o['x'])<abs(x) and len(holdouts)<48:holdouts.append(dict(original=x,original_word=w,opt=o))
    # Equal terminal lift, and explicit positive clock-order falsifier.
    w,xs=trace(251,22);assert xs[-1]==1 and sum(w)==43
    assert trace(1,22)[0]==(2,)*22
    clock_alias=dict(x=251,n=22,A=sum(w),C=du.mark(w)[2],w=w,root_A=44,y=1)
    # Signed collisions at depth two: 113/85 and negative complement.
    g=tables[1];signed_alias=[optimum(y,2,g) for y in (1,19,-17,-35)]
    # Independently verify rational adelic sections and cocycle at nonzero base.
    rng=random.Random(942);section_checks=0;ring_checks=0;lift_examples=[]
    for _ in range(400):
        g=[tuple(F(rng.randrange(-2000,2000),rng.choice((1,2,3,4,5,6,9,10,27,35))) for j in range(3)) for i in range(4)]
        u=tuple(rng.randrange(1,7) for j in range(rng.randrange(1,6)));v=tuple(rng.randrange(1,7) for j in range(rng.randrange(1,6)))
        s,d,k=ring_deck(g,u);g1=[tuple(x+di for x in si) for si,di in zip(s,d)]
        t,e,h=ring_deck(g1,v);tt,ee,kk=ring_deck(g,u+v);assert (t,e)==(tt,ee)
        lv=F(3**len(v),2**sum(v));assert kk==[lv*a+b for a,b in zip(k,h)]
        # Same-source deck translation does not alter the base.
        shift=F(rng.randrange(-500,500),2**rng.randrange(5)*3**rng.randrange(4))
        gg=[tuple(x+shift for x in a) for a in g]
        st,dt,kt=ring_deck(gg,u);assert st==s and kt==k
        l=F(3**len(u),2**sum(u));assert all(b-a==l*shift for a,b in zip(d,dt))
        for axis in g:
            hh=F(rng.randrange(-100,100),2**rng.randrange(4)*3**rng.randrange(3))
            ss,dd=section(axis);assert character(ss,hh)==character(axis,hh)
            assert character(tuple(l*x+F(du.mark(u)[2],2**sum(u)) for x in axis),hh)==character(axis,l*hh)
        section_checks+=1
        P,H,C=ring_mark(u);PP,HH,CC=ring_mark(v);PPP,HHH,CCC=ring_mark(u+v)
        assert (PPP,HHH,CCC)==(mul(P,PP),mul(H,HH),add(mul(HH,C),mul(P,CC)))
        ring_checks+=1
        if len(lift_examples)<3:lift_examples.append(dict(g=[[str(x) for x in a] for a in g],u=u,v=v,deck=list(map(str,ee)),base=[[str(x) for x in a] for a in tt]))
    _,R,D,_,lanes=list(cc.talisman_rows(100))[-1];masks=[]
    for x in (-127,-17,-7,-5,-1,1,7,27,85,113,837799):
        w,_=trace(x,7);masks.append(mask_tape(x,w,R,D))
    return dict(brute_cells=sum(map(len,small)),complete_checks=checks,stats=stats,certificates=certs,holdouts=holdouts,clock_alias=clock_alias,signed_alias=signed_alias,section_checks=section_checks,cyclotomic_checks=ring_checks,lift_examples=lift_examples,talisman=dict(row=100,R=str(R),D=D,lanes=list(map(str,lanes))),masks=masks)
if __name__=='__main__':print(json.dumps(run(),separators=(',',':')))
