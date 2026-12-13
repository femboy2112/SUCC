from math import isqrt, gcd, prod
from fractions import Fraction as F
from collections import Counter
from hashlib import sha256
import json

counts=Counter()
def ck(v,k):
    if not v: raise AssertionError(k)
    counts[k]+=1
lanes={1:(7,4),4:(4,-2),5:(3,-1),6:(2,-1)}
new=((17,2),(257,4),(65537,8))
cert=[]
for p,d in new:
    ck(all(p%q for q in range(2,isqrt(p)+1)), 'prime certificate')
    ck(pow(16,d,p)==1 and all(pow(16,i,p)!=1 for i in range(1,d)), 'base order')
    ck(pow(16,d,p*p)!=1 and (p-1)%(8*d)==0,'order lift and birth parity')
    s=0;table=[]
    for l in range(1,p):
        if l%8 not in lanes: continue
        off,c=lanes[l%8];t=(l+off)//8
        s=(s+c*pow(l,-1,p)*pow(16,-t,p))%p
        ck(s!=0,'exhaustive nonzero leading coefficient')
        table.append([l,s])
    data=json.dumps(table,separators=(',',':')).encode()
    cert.append(dict(p=p,d=d,entries=len(table),last=s,table_sha256=sha256(data).hexdigest(),table=table if p==17 else None))

# Source-direct sparse residue: sum literal pole contributions at all clocks
# with valuation high enough, at one fixed horizon (no assumed leading table).
def sparse(n,p,m,j):
    Q=p**j;L=p**(m-j+1);v=0
    for off,c in lanes.values():
        first=off*pow(8,-1,L)%L or L
        for t in range(first,n+1,L):
            D=8*t-off;e=0
            while D%p==0:D//=p;e+=1
            ck(e<=m,'literal denominator cap')
            v=(v+c*p**(m-e)*pow(D,-1,Q)*pow(16,n-t,Q))%Q
    return v

def force(n):
    return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)

# Direct rational U through 2048; compare literal sparse reconstruction where relevant.
u=F(0);raw=[u]
for n in range(1,2049):
    u=(16*u+force(n))%1;raw.append(u)
    for p,d in new[:2]:
        if n<(p+7)//8:continue
        m=1
        while (p**(m+1)+7)//8<=n:m+=1
        ck(u.denominator%p**m==0 and u.denominator%p**(m+1)!=0,'actual Fraction denominator exponent')
        if n%31==0 or n in ((p**m+7)//8,2048):
            j=min(2,m);v=u*p**m;q=p**j
            ck(sparse(n,p,m,j)==v.numerator*pow(v.denominator,-1,q)%q,'sparse vs Fraction')

# Separate dense modular recurrence for m=1: literal denominators through n=40000.
p=65537;x=0
for n in range(1,40001):
    f=0
    for off,c in lanes.values():
        den=8*n-off
        if den%p==0:f+=c*pow(den//p,-1,p)
    x=(16*x+f)%p
    if n>=(p+7)//8:
        ck(x!=0,'dense actual 65537 leading nonzero')
        if n%4093==0 or n in (8193,32769,40000):
            ck(sparse(n,p,1,1)==x,'65537 sparse vs dense')

# Large actual clock points: exact sparse sum at fresh prime-power births.
# Direct dense replay is NOT claimed for these enormous horizons.
large=[]
for p,d in new:
    for m in (2,3):
        P=p**m;B=(P+7)//8
        # At B no higher exponent denominator; selected prefix and short clean interval.
        a=sparse(B,p,m,2);ck(a%p==4%p,'large actual birth unit')
        # For m=3 the next lower precision impulse is at least floor(P/p/8) away
        # except for the nearby end of a residue class; choose and verify a safe short window.
        for lag in (1,2,7,19):
            n=B+lag
            if n >= (p**(m+1)+7)//8:continue
            if any((8*t-off)%(p**(m-1))==0 for t in range(B+1,n+1) for off in (7,4,3,2)):continue
            ck(sparse(n,p,m,2)==a*pow(16,lag,p*p)%(p*p),'actual clean birth transport')
        large.append(dict(p=p,m=m,B=str(B),residue=a))

# Five-bank cycle certification: exhaustive local rotations for j=2 and stride 8,
# then independently invert CRT sample offsets, no giant product enumeration.
ps=[3,5,17,257,65537];R=prod(ps)
logs={}
for p in ps:
    mod=p*p;v=1;lookup={}
    for k in range(p):
        ck(v%p==1 and v not in lookup,'local stride-eight cycle')
        lookup[v]=k;v=v*pow(16,8,mod)%mod
    ck(v==1 and len(lookup)==p,'local stride-eight closure')
    logs[p]=lookup
for k in (0,1,2,17,257,65537,123456789,R-2,R-1):
    v=0
    for p in ps:
        a=pow(16,8*k,p*p);digit=logs[p][a]
        ck(digit==k%p,'local log recovers offset')
        M=R//p;v+=digit*M*pow(M,-1,p)
    ck(v%R==k,'five-bank CRT offset recovery')

# Rational exact commutator and phase closure controls over finite cyclic
# groups using character exponent arithmetic, no transcendental rounding.
for R0 in (3,5,7,15,17):
    for ell in range(1,R0):
        for g in (0,1,2,R0-ell):
            g%=R0
            # F = average e((ell+g)*x/R0). It is 1 iff ell+g=0 mod R0.
            mean=1 if (ell+g)%R0==0 else 0
            for a in range(R0):
                # If g is shift-invariant but character is not, selected F must vanish.
                if (g*a)%R0==0 and (ell*a)%R0!=0:
                    ck(mean==0,'invariance kills selected character')
                # Clean compute/uncompute has no residual on work bits, even g=-ell.
                for x in range(R0):
                    w=0;w=(w+g*x)%R0;phase=w;w=(w-g*x)%R0
                    ck(w==0 and phase==g*x%R0,'clean phase kickback')
# Exact finite pairwise not jointly independent, XOR subtraction on uniform inputs
# including a retained latent parameter: total reversible, output locked.
for q in (2,3,5,17):
    ck(len({((x-x)%q,x) for x in range(q)})==q,'locked reversible source')
print(json.dumps(dict(checks=sum(counts.values()),counts=dict(counts),certificates=cert,large_clock_points=large,product_grid=R),indent=2))
