#!/usr/bin/env python3
"""Exact rational checks for causal solenoid and compensated primary gate.
Only entropy/log and decimal displays are floating point. No pi digits imported.
"""
from fractions import Fraction as F
from math import gcd, lcm, log, isqrt
from collections import defaultdict
import json

b=16

def g(n):
    return 15*(F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2))

def gmod(n,M):
    return 15*(4*pow(8*n-7,-1,M)-pow(8*n-3,-1,M)-(3*n-1)*pow((2*n-1)*(4*n-1),-1,M))%M

def clock(n,m):
    M=2**m
    return sum(b**j*gmod(n-j,M) for j in range((m+3)//4))%M

def source(N):
    gs=[F(0)]+[g(n) for n in range(1,N+1)]
    L=lcm(*(z.denominator for z in gs))
    m=[0]; a=[0]; G=[0]; M=b**4
    for n in range(1,N+1):
        z=gs[n]; u=z.numerator; d=z.denominator
        G.append(u*(L//d))
        m.append((b*m[-1]+G[-1])%L)
        a.append((b*a[-1]+u*pow(d,-1,M))%M)
    return gs,L,G,m,a

def energy(xs,D):
    N=len(xs); assert N and D>0
    t=[N*x-i*D for i,x in enumerate(sorted(xs))]
    return F(1,6*N*N)+F(2*(N*sum(v*v for v in t)-sum(t)**2),N**4*D*D)

def signed(xs,ys,D):
    N=len(xs); assert N and len(ys)==N
    c=A=Q=last=0
    for x,s in sorted([(x,1) for x in xs]+[(y,-1) for y in ys]):
        A+=(x-last)*c; Q+=(x-last)*c*c; c+=s; last=x
    assert c==0
    return F(2*(D*Q-A*A),D*D*N*N)

def pair(xs,ys,D):
    N=len(xs)
    def K(x,y):
        z=F((x-y)%D,D); return z*z-z+F(1,6)
    return (sum(K(x,y) for x in xs for y in xs)+sum(K(x,y) for x in ys for y in ys)-2*sum(K(x,y) for x in xs for y in ys))/N**2

def primes_to(N):
    a=bytearray(b'\1')*(N+1); a[:2]=b'\0\0'
    for p in range(2,isqrt(N)+1):
        if a[p]: a[p*p::p]=b'\0'*((N-p*p)//p+1)
    return [p for p in range(2,N+1) if a[p]]

def order(p):
    d=p-1; t=d; factors=[]; j=2
    while j*j<=t:
        if t%j==0:
            factors.append(j)
            while t%j==0:t//=j
        j+=1
    if t>1:factors.append(t)
    for j in factors:
        while d%j==0 and pow(b,d//j,p)==1:d//=j
    assert pow(b,d,p)==1
    return d

def periodic_entropy(N,d):
    q,r=divmod(N,d)
    return log(N)-((d-r)*q*log(q) if q else 0)/N-(r*(q+1)*log(q+1) if r else 0)/N

def prime_packet(B,L,m,all_clocks=False):
    ps=[p for p in primes_to(7*B) if 5*B<p<7*B and p%4==1]
    ds={p:order(p) for p in ps}; checks=0
    ns=list(range(B,2*B)) if all_clocks else sorted({B, B+1, B+B//4, B+B//2, 2*B-2,2*B-1})
    for p in ps:
        assert L%p==0 and L%(p*p)!=0
        np=(p+(7 if p%8==1 else 3))//8; s=60 if p%8==1 else -15
        inv=pow(L//p,-1,p)
        for n in ns:
            assert m[n]*inv%p==s*pow(b,n-np,p)%p; checks+=1
    chosen=[]; per=1
    while per<B and len(chosen)<3 and ds:
        p=max(ds,key=lambda p:lcm(per,ds[p]))
        if p in chosen:break
        chosen.append(p);per=lcm(per,ds[p])
    full=lcm(*ds.values()) if ds else 1
    info={}
    for M in (1,16,2**max(0,int(log(B,2)/4))):
        total=0.0
        for t in range(min(M,B)):
            N=(B-1-t)//M+1
            total+=N/B*(sum(periodic_entropy(N,d//gcd(d,M)) for d in ds.values())-periodic_entropy(N,full//gcd(full,M)))
        info[str(M)]=round(total/B,8)
    return {'primes':len(ps),'primary_checks':checks,'packet':chosen,'packet_period':per,'joint_period_bits':full.bit_length(),'conditional_total_correlation_per_B':info}

def gate(B,L,G,m,a,calibrate=False):
    groups=defaultdict(lambda:[[],[],[]]); one=defaultdict(lambda:[[],[]]); checks=pair_checks=twirl_checks=0
    invs={r:pow(b**r,-1,L) for r in range(1,5)}
    for n in range(B,2*B):
        for r in range(1,5):
            if n<r:continue
            nu=m[n]*invs[r]%L; theta=m[n-r]; D=b**r
            delta=sum(b**j*G[n-j] for j in range(r))
            assert (D*nu-D*theta-delta+(a[n]%D)*L)%(D*L)==0; checks+=1
            if r>1:assert b*nu%L==m[n]*invs[r-1]%L
            if n%2==0 or r>2:continue
            key=(r,a[n]%b); assert key[1]%2==1
            omega=((1-b**(r-1))*theta+b**(r-1)*nu)%L
            groups[key][0].append(theta); groups[key][1].append(omega)
            groups[key][2].append((b*theta-key[1]*L)%(b*L))
            if r==2:one[a[n]%(b*b)][0].append(theta);one[a[n]%(b*b)][1].append(nu)
    count=sum(len(x[0]) for x in groups.values())
    actual=ideal=prim=F(0)
    for (r,key),(xs,ys,zs) in groups.items():
        N=len(xs); J=signed(xs,ys,L); J0=signed([b*x for x in xs],zs,b*L)
        Q=energy(xs,L)-energy([b*x%L for x in xs],L)/b**2
        assert Q>=0 and J0>=Q/16 # sin(pi/16)>=2/16
        if calibrate:
            assert J==pair(xs,ys,L) and J0==pair([b*x for x in xs],zs,b*L); pair_checks+=2
            twirl=sum(signed([b*x for x in xs],[(b*x-j*L)%(b*L) for x in xs],b*L) for j in range(b))
            assert twirl==2*b*Q;twirl_checks+=1
        actual+=N*J/count; ideal+=N*J0/count;prim+=N*Q/count
    oneJ=sum(len(x)/ (count//2)*float(signed(x,y,L)) for x,y in one.values())
    E=energy(m[B-2:2*B-2],L)
    # Rigorous bound for the effect of the tiny real forcing in the amplified chart.
    eta=F(max(abs(G[n]) for n in range(B-3,2*B)),L)
    # J changes by at most four times average angular displacement of the second cloud.
    assert abs(actual-ideal)<=4*F(b+1,b)*eta
    # Exact weaker finite inverse check: mixture primitive norm and stationarity handled in paper.
    assert ideal>=prim/16
    merged=[x for xs,_,_ in groups.values() for x in xs]
    assert energy(merged,L)-energy([b*x%L for x in merged],L)/b**2<=prim
    assert E<=4*prim+eta+F(2,B*B)
    return {'B':B,'E_raw':round(float(E),12),'D_two':round(float(actual),12),'D_shift':round(float(ideal),12),'primitive':round(float(prim),12),'J_depth2':round(oneJ,12),'field_checks':checks,'pair_checks':pair_checks,'twirl_checks':twirl_checks,'forcing_eta':round(float(eta),12)}

def run():
    # Exhaustive finite isometry via compatible permutations at every tested precision.
    cc=0
    for m in range(1,13):
        M=2**m; v=[clock(t,m) for t in range(M)]
        assert len(set(v))==M
        if m>1:assert all(v[t]%(M//2)==clock(t%(M//2),m-1) for t in range(M))
        assert all(v[t]%2==t%2 for t in range(M));cc+=M
    Bs=(64,128,256,512,1024)
    gs,L,G,m,a=source(128)
    R=F(0); direct=0
    for n in range(1,129):
        R=b*R+gs[n]
        assert R%1==F(m[n],L) and R.numerator*pow(R.denominator,-1,b**4)%b**4==a[n]
        for r in range(1,min(4,n)+1):
            nu=(R-a[n]%b**r)/b**r
            assert nu%1==F(m[n]*pow(b**r,-1,L)%L,L);direct+=1
        assert a[n]%b**min(n,4)==clock(n,4*min(n,4))
    rows=[]
    # Use a fresh exact common denominator per shell to avoid importing future primes.
    for B in Bs:
        gs,L,G,m,a=source(2*B+1)
        row=gate(B,L,G,m,a,B<=128)
        row.update(prime_packet(B,L,m,B<=256));rows.append(row)
        print("checked B="+str(B),file=__import__("sys").stderr,flush=True)
    # Changed integral-at-2 rational seed, chosen near minus the genuine limit.
    B=128;N=2*B+12;gs,L,G,m,a=source(N)
    z=F(0)
    for n in range(1,N+1):z=b*z+gs[n]
    q=b**(2*B+12)+1;s=F(round(-q*z/b**N),q)
    D=lcm(L,q); M=[(m[n]*(D//L)+pow(b,n,D)*s.numerator*(D//q))%D for n in range(N+1)]
    G2=[v*(D//L) for v in G]
    a2=[(a[n]+pow(b,n,b**4)*s.numerator*pow(q,-1,b**4))%b**4 for n in range(N+1)]
    assert all(a2[n]==a[n] for n in range(B-4,2*B))
    locked=gate(B,D,G2,M,a2,True)
    assert energy(M[B-2:2*B-2],D)>F(4,25)
    assert locked['D_two']>0.2 # diagnostic only; exact pair and transport assertions above
    out={'clock_permutation_checks':cc,'direct_solenoid_checks':direct,'shells':rows,'changed_seed_lock':locked,'notes':'All arithmetic tests above are exact except entropy/log and decimal displays. Finite samples, no asymptotic inference.'}
    print(json.dumps(out,indent=2))

if __name__=='__main__':run()
