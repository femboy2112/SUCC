"""Exact finite audits of the offset-bearing shortcut Collatz pyramid."""
from collections import Counter, defaultdict
from fractions import Fraction
from math import comb
import json

def v(n,p):
    assert n
    k=0
    while n%p==0:
        n//=p;k+=1
    return k

def carries(a,b,p):
    c=count=0
    while a or b or c:
        c=(a%p+b%p+c)//p
        count+=c
        a//=p;b//=p
    return count

def direct(r,n):
    w=0;x=r
    for i in range(n):
        b=x%2;w|=b<<i;x=(3*x+1)//2 if b else x//2
    return w,x

def offset(w,n):
    c=k=0
    for i in range(n):
        if w>>i&1:c=3*c+(1<<i);k+=1
    return k,c

def decode(c,k):
    w=0
    for i in range(k,0,-1):
        j=v(c,2); w|=1<<j; c-=2**j*3**(i-1)
    assert c==0
    return w

checks=Counter()
rows=[[(0,0)]]
mom=[(1,0,0)]
summary={}
first_contracting_failure=None
first_strict_growth=None
for n in range(1,17):
    nxt=[[] for _ in range(n+1)]
    for k,node in enumerate(rows):
        for w,c in node:
            nxt[k].append((w,c))
            nxt[k+1].append((w|(1<<(n-1)),3*c+(1<<(n-1))))
    newmom=[]
    seen=set()
    for k,node in enumerate(nxt):
        assert len(node)==comb(n,k);checks['node_count']+=1
        cs=[c for w,c in node];p3=3**k;m=2**n
        assert min(cs)==p3-2**k and max(cs)==2**(n-k)*(p3-2**k)
        assert len(set(cs))==len(cs);checks['extrema_and_injection']+=2
        N0,M0,Q0=mom[k] if k<len(mom) else (0,0,0)
        N1,M1,Q1=mom[k-1] if k else (0,0,0)
        h=2**(n-1);expected=(N0+N1,M0+3*M1+h*N1,Q0+9*Q1+6*h*M1+h*h*N1)
        actual=(len(cs),sum(cs),sum(c*c for c in cs))
        assert actual==expected;newmom.append(expected);checks['moment_recurrence']+=1
        subgroups=defaultdict(list)
        for w,c in node:
            r=(-c*pow(p3,-1,m))%m
            assert r not in seen;seen.add(r);checks['residue_unique']+=1
            assert offset(w,n)==(k,c) and decode(c,k)==w;checks['offset_roundtrip']+=2
            y=(p3*r+c)//m
            assert direct(r,n)==(w,y);checks['direct_collatz']+=1
            if k:
                z=c*pow(m,-1,p3)%p3
                assert y%p3==z and Fraction(y,p3)==Fraction(r,m)+Fraction(c,m*p3);checks['seed_phase_transport']+=2
            if n<=9:
                for w2,c2 in subgroups[k]:
                    assert v(c-c2,2)==v(w-w2,2);checks['pair_2adic_isometry']+=1
                subgroups[k].append((w,c))
            if p3<m:
                x=r or m
                desc=(p3*x+c)//m<x
                assert desc==(x*(m-p3)>c);checks['descent_gate']+=1
                if not desc and first_contracting_failure is None and x>1:
                    first_contracting_failure=dict(n=n,k=k,word=''.join(str((w>>i)&1) for i in range(n)),c=c,x=x,end=(p3*x+c)//m)
                if (p3*x+c)//m>x and x>2 and first_strict_growth is None:
                    first_strict_growth=dict(n=n,k=k,word=''.join(str((w>>i)&1) for i in range(n)),c=c,x=x,end=(p3*x+c)//m)
        if n<=12 and k:
            for ell in range(1,min(k,3)+1):
                q=3**ell
                groups=Counter()
                for w,c in node:
                    j=tuple(i for i in range(n) if w>>i&1)[-ell:]
                    groups[j]+=1
                by_suffix=Counter()
                for j,count in groups.items():
                    assert count==comb(j[0],k-ell);checks['suffix_multiplicity']+=1
                    z=sum(2**i*3**(ell-1-t) for t,i in enumerate(j))%q
                    by_suffix[z]+=count
                assert by_suffix==Counter(c%q for c in cs);checks['suffix_histogram']+=1
        if n in (4,8,12,16) and k==n//2:
            sortedcs=sorted(cs)
            mods=Counter(c*pow(2**n,-1,3)%3 for c in cs)
            summary[str(n)]={'count':len(cs),'min':str(Fraction(min(cs),m)),'max':str(Fraction(max(cs),m)),
                'mean':str(Fraction(sum(cs),m*len(cs))),'median_lower':str(Fraction(sortedcs[(len(cs)-1)//2],m)),
                'z3_mod3_counts':dict(mods)}
            for d in range(1,min(3,n//2)+1):
                freq=Counter(((w&((1<<d)-1)) | ((w>>(n-d))<<d)) for w,c in node)
                tv=sum(abs(Fraction(freq[j],len(cs))-Fraction(1,2**(2*d))) for j in range(2**(2*d)))/2
                assert tv<=Fraction((2*d)*(2*d-1),2*n);checks['end_coupling_tv']+=1
                summary[str(n)][f'end_tv_d{d}']=str(tv)
    assert len(seen)==2**n;checks['row_residue_cover']+=1
    rows=nxt;mom=newmom
# Independently group finite words by reversed-gap pair sums and convolve
# the conditional two-gap distributions. This checks the exact conditioned
# Pascal interference factorization, not Tao's infinite-scale estimate.
for n in range(1,11):
    for k in range(1,n+1):
        q=3**k
        groups=defaultdict(Counter)
        for w in range(2**n):
            if w.bit_count()!=k: continue
            _,c=offset(w,n)
            ds=[n-i for i in range(n-1,-1,-1) if w>>i&1]
            g=[ds[0]]+[b-a for a,b in zip(ds,ds[1:])]
            tail=n+1-ds[-1]
            assert all(x>=1 for x in g+[tail]) and sum(g)+tail==n+1
            checks['gap_composition']+=1
            pair=tuple(g[i]+g[i+1] for i in range(0,k-1,2))
            rem=g[-1] if k%2 else 0
            groups[(pair,rem,tail)][c*pow(2**n,-1,q)%q]+=1
        for (pair,rem,tail),hist in groups.items():
            h=Counter({0:1});d=0
            for j,b in enumerate(pair):
                z=Counter(3**(2*j)*(pow(2,-d-b,q)*(2**(b-a)+3))%q for a in range(1,b))
                z2=Counter()
                for x,cx in h.items():
                    for y,cy in z.items(): z2[(x+y)%q]+=cx*cy
                h=z2;d+=b
            if rem:
                u=3**(k-1)*pow(2,-(d+rem),q)%q
                h=Counter({(x+u)%q:cx for x,cx in h.items()})
            assert h==hist;checks['paired_convolution']+=1
for n in range(151):
    for k in range(n+1):
        for p in (2,3,5,7):
            assert v(comb(n,k),p)==carries(k,n-k,p);checks['kummer']+=1
# Independent signed carry/affine checks.
for x in range(4096):
    q=1;y=0
    for i in range(16):
        b=(x>>i)&1
        z=3*b+q
        y|=(z%2)<<i;q=z//2
        assert q in (0,1,2)
    assert y==3*x+1 and q==0;checks['binary_transducer']+=1
for j in range(10):
    for r in range(2**j):
        m=2**j;s=(3*r+1)%m;q=(3*r+1)//m
        for t in (0,1):
            assert (3*(r+m*t)+1)%(2*m)==s+m*((q+t)%2)
            checks['haar_child_orientation']+=1
for x in range(-12,13):
    a=Fraction(x,3)
    for y in range(-12,13):
        b=Fraction(y,3)
        assert 3*(a+b+Fraction(1,3))+1==(3*a+1)+(3*b+1)
        assert 3*(3*a*b+a+b)+1==(3*a+1)*(3*b+1)
        checks['transported_ring']+=2
# The same k and n can encode the same coarse 3-adic cylinder, but not the same 2-adic route.
assert offset(1,4)==(1,1) and offset(4,4)==(1,4)
assert 1%3==4%3 and 1%16!=4%16
# Two actual shortcut cycles (positive and negative); same affine gate supports both.
assert direct(1,2)==(1,1)
assert direct(-1,1)==(1,-1)
checks['hostile_controls']+=4
# Cross-place volume and actual point-value counterexample are exact rationals.
assert Fraction(3,2)*2*Fraction(1,3)==1
assert Fraction(16,5)*Fraction(1,16)*5==1
checks['volume_and_point']+=2
print(json.dumps({'checks':dict(checks),'total':sum(checks.values()),
 'center_nodes':summary,'contracting_slope_non_descent_witness':first_contracting_failure, 'contracting_slope_strict_growth_witness':first_strict_growth},indent=2,sort_keys=True))
