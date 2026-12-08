"""Standalone Curvatura IV: exact birth blocks, selected gap, and shadow seeds."""
from fractions import Fraction as F
from collections import Counter, deque
from itertools import product
from math import gcd, lcm, isqrt, prod
from random import Random
import json


def r(n):
    return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)


def reduced(n):
    return F(120*n*n-89*n+16,(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))


def primes(n):
    a=bytearray(b'\1')*(n+1); a[:2]=b'\0\0'
    for p in range(2,isqrt(n)+1):
        if a[p]: a[p*p:n+1:p]=b'\0'*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if a[p]]


def odd_lcm(n, ps):
    factors=[]
    for p in ps:
        if p==2: continue
        if p>n: break
        z=p
        while z*p<=n: z*=p
        factors.append(z)
    return prod(factors)


def tent_sum(xs,D,K):
    a=sorted(xs); N=len(a); ext=a+[x+D for x in a]; sums=[0]
    for x in ext: sums.append(sums[-1]+x)
    total=N*D; j=1
    for i,x in enumerate(a):
        j=max(j,i+1)
        while j<i+N and K*(ext[j]-x)<D: j+=1
        k=j-i-1
        total+=2*(k*D-K*(sums[j]-sums[i+1]-k*x))
    return total


def kernel(t,D,b):
    t%=D; x=min(t,D-t)
    return b*max(0,D-2*b*x)-max(0,D-2*x)


def gap(xs,D,b):
    return F(b*tent_sum(xs,D,2*b)-tent_sum(xs,D,2),D)


def inner(a,c,D,b):
    return sum(v*w*F(kernel(i-j,D,b),D) for i,v in a.items() for j,w in c.items() if v and w)


def block_partition(B,p,d,ps):
    end=2*B-1+d; n0=B; b=16**p; births={}
    for ell in ps:
        if ell>8*end-7: break
        if ell<=8*(B+d) or ell%4!=1 or (16**d-1)%ell==0: continue
        t=(ell+7)//8 if ell%8==1 else (ell+3)//8
        n=t-d; idx=(n-n0+p-1)//p
        if idx<(B+p-1)//p: births.setdefault(idx,ell)
    N=len(range(B,2*B,p)); starts=sorted(births)
    blocks=[(0,starts[0] if starts else N,None)]
    blocks += [(j,k,births[j]) for j,k in zip(starts,starts[1:]+[N])]
    return [x for x in blocks if x[1]>x[0]]


def micro(x):
    a=x.numerator*10**9; k,s=divmod(a,x.denominator)
    return [k,k+(s!=0)]


def synthetic():
    # Exact group averaging; actual causal support is triangular in birth time.
    D=3*5*7*11; b=2; q=(3,5,7); groups=((0,),(1,2),(3,4)); xs=(11,42,73,201,173)
    coef=((1,1,2,1,2),(0,2,4,1,3),(0,0,0,3,6))
    total=0; cross=F(0); means=F(0); variance=F(0); models=0
    pair_mean=F(0)
    for a in product(*(range(1,l) for l in q)):
        vals=[(x+sum((a[k]-1)*coef[k][i]*(D//q[k]) for k in range(3)))%D for i,x in enumerate(xs)]
        assert gap(vals,D,b)==inner(Counter(vals),Counter(vals),D,b)
        M=[]; drifts=[]
        for j,indices in enumerate(groups):
            v=Counter(vals[i] for i in indices); c=Counter()
            for u in range(1,q[j]):
                for i in indices:
                    z=(vals[i]+(u-a[j])*coef[j][i]*(D//q[j]))%D
                    c[z]+=F(1,q[j]-1)
            assert inner(c,c,D,b)<=F(4*b*b*len(indices)**2,(q[j]-1)**2)
            z=v.copy(); z.subtract(c); M.append(z); drifts.append(c)
        cross+=sum(inner(M[i],M[j],D,b) for i in range(3) for j in range(i))
        variance+=sum(inner(v,v,D,b) for v in M)
        total+=gap(vals,D,b); models+=1
    assert cross==0 and variance/models<=sum(len(g)**2 for g in groups)*(b-1)
    # Independent direct pair expectation over only active difference coordinates.
    for i,j in product(range(5),repeat=2):
        active=[k for k,l in enumerate(q) if (coef[k][i]-coef[k][j])%l]
        sub=F(0); count=0
        for a in product(*(range(1,q[k]) for k in active)):
            t=xs[i]-xs[j]+sum((u-1)*(coef[k][i]-coef[k][j])*(D//q[k]) for k,u in zip(active,a))
            sub+=F(kernel(t,D,b),D); count+=1
        pair_mean+=sub/count
    assert pair_mean==total/models
    return dict(family_models=models,mean_gap=str(F(total,models*25)),cross_expectation=str(cross),martingale_variance=str(variance/models))


def actual():
    d=16; Bs=(256,1024,4096,8192,16384); end=2*max(Bs)+d; ps=primes(8*end); D=odd_lcm(8*end,ps); Q=2**80
    x=0; small=F(0); history=deque([0]); grid=[]; source_checks=0
    for n in range(1,end+1):
        f=reduced(n); assert f==r(n) and D%f.denominator==0; source_checks+=1
        x=(16*x+f.numerator*(D//f.denominator))%D
        if n<=128:
            small=(16*small+r(n))%1; assert x*small.denominator==small.numerator*D
        history.append(x)
        if n>=d:
            v=(x-history.popleft())%D; grid.append(v*Q//D)
    rows=[]
    for B,p in product(Bs,(1,4)):
        b=16**p; xs=[grid[n] for n in range(B,2*B,p)]; N=len(xs); blocks=block_partition(B,p,d,ps)
        total=gap(xs,Q,b); intra=sum(gap(xs[i:j],Q,b) for i,j,_ in blocks); sq=sum((j-i)**2 for i,j,_ in blocks)
        assert 0<=intra<= (b-1)*sq
        err=F(2*b*b+2,Q); avg=total/N**2; within=intra/N**2; cross=(total-intra)/N**2
        assert avg>=0
        L0=sum(j-i for i,j,l in blocks if l is None); Lmax=max(j-i for i,j,l in blocks)
        lmin=min(l for i,j,l in blocks if l is not None)
        freshsq=sum((j-i)**2 for i,j,l in blocks if l is not None)
        mean_upper=min(F(b-1),3*(F((b-1)*(L0**2+freshsq),N*N)+F(4*b*b,(lmin-1)**2)))
        rows.append(dict(B=B,p=p,N=N,blocks=len(blocks),prefix=L0,max_block=Lmax,selected_gap_nano=[micro(max(F(0),avg-err))[0],micro(avg+err)[1]],within_block_nano=[micro(max(F(0),within-err))[0],micro(within+err)[1]],cross_block_nano=[micro(cross-2*err)[0],micro(cross+2*err)[1]],within_upper_nano=micro(F((b-1)*sq,N*N))[1],ensemble_mean_upper_nano=micro(mean_upper)[1]))
    return dict(source_terms=source_checks,denominator_bits=D.bit_length(),rows=rows)


def source_small(B,d):
    end=2*B+d; D=odd_lcm(8*end,primes(8*end)); u=[F(0)]; a=[0]
    for n in range(1,end+1):
        f=r(n); u.append(16*u[-1]+f); a.append((16*a[-1]+f.numerator*(D//f.denominator))%D)
    v=[(a[n+d]-a[n])%D for n in range(2*B+1)]
    return D,u,v


def birth_counts_and_shadow():
    out=[]; checks=0; imbalanced=0; shadow=[]; d=16
    for B in (32,64,128,256):
        D,u,v=source_small(B,d); ps=primes(8*(2*B+d)); blocks=block_partition(B,1,d,ps)
        # At actual first birth n+d, recover one-sided close counts from l-primary mass.
        for j,k,l in blocks:
            if l is None: continue
            n=B+j; t=(l+7)//8 if l%8==1 else (l+3)//8; c=4 if l%8==1 else -1
            assert t==n+d and D%l==0 and D%(l*l)!=0
            assert v[n]*pow(D//l,-1,l)%l==c%l
            assert all(x%l==0 for x in v[B:n])
            for K in (2,32):
                neg=pos=0; Aplus=Aminus=0
                for z in v[B:n]:
                    w=(v[n]-z)%D
                    if w*2>D: w-=D
                    if 0<w*K<D: pos+=1; Aplus+=D-K*w
                    if 0<-w*K<D: neg+=1; Aminus+=D+K*w
                inv=pow(D//l,-1,l); u0=pow(K*c,-1,l)
                assert (-Aplus*inv*u0)%l==pos and (Aminus*inv*u0)%l==neg
                assert ((Aplus+Aminus)%l==0)==(pos==neg)
                imbalanced+=pos!=neg; checks+=1
        # Rational shadow: all original source primes and low registers retained,
        # early integer carries retained, but selected near-locked phase changed.
        M=2**12*3**3*5**2; H=2*B+d+8
        xlo=sum(r(j)/16**j for j in range(1,H+1)); xhi=xlo+r(H+1)/(15*16**H)
        k=(xhi*16**B).__ceil__(); target=F(k,16**B)-xlo
        Q=1+M*D*16**(2*B+d+8)*B**2
        a=(target*Q/M).__ceil__(); s=F(M*a,Q)
        assert 0<s<2*F(1,16**B) and gcd(Q,M*D)==1 and s.denominator%2
        assert abs(xlo+s-F(k,16**B))+xhi-xlo < F(1,16**(2*B+d)*B**2)
        early=(B-1)//5
        assert all((u[n]+16**n*s).__floor__()==u[n].__floor__() for n in range(early+1))
        Dq=D*s.denominator
        shifted=[(v[n]*s.denominator+(16**d-1)*16**n*s.numerator*D)%Dq for n in range(B,2*B)]
        original=gap(v[B:2*B],D,16)/B**2; hostile=gap(shifted,Dq,16)/B**2
        HB=F(16*d,prod(8*B+j for j in (1,2,3)))
        assert hostile>=15-2*16**2*(F(2,B**2)+HB)
        shadow.append(dict(B=B,early_carries=early+1,seed_denominator_bits=s.denominator.bit_length(),original_gap_nano=micro(original),shadow_gap_nano=micro(hostile),seed_is_nonzero=True))
    return dict(birth_count_checks=checks,imbalanced_arrivals=imbalanced,shadows=shadow)


if __name__=='__main__':
    print(json.dumps(dict(synthetic=synthetic(),actual=actual(),birth_and_shadow=birth_counts_and_shadow()),sort_keys=True,separators=(',',':')))
