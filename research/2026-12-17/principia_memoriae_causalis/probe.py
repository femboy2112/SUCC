"""Exact finite checks for HM-01--07. Only Python stdlib, no fitted data."""
from fractions import Fraction as F
from itertools import product
from math import lcm, prod
import json

def norm2(x):
    return sum(t*t for t in x)/len(x)

def inner(x,y):
    assert len(x)==len(y)
    return sum(a*b for a,b in zip(x,y))/len(x)

def add(x,y):
    assert len(x)==len(y)
    return tuple(a+b for a,b in zip(x,y))

def scale(x,c):
    return tuple(c*a for a in x)

def minus(x,y):
    return add(x,scale(y,-1))

def lift(x,K):
    assert K%len(x)==0
    return x*(K//len(x))

def difference(x):
    return tuple(x[a]-x[a-1] for a in range(len(x)))

def inverse_difference(e):
    assert sum(e)==0
    x=[F(0)]
    for t in e[1:]:
        x.append(x[-1]+t)
    mean=sum(x)/len(x)
    return tuple(t-mean for t in x)

def ramp(K):
    return tuple(F(K-1-2*a,2*K) for a in range(K))

def native(D):
    out=[1]
    for d in range(2,D+1):
        M=lcm(out[-1],d)
        if M>out[-1]:
            out.append(M)
    return out

def independent_birth(d):
    for p in range(2,d+1):
        if any(p%k==0 for k in range(2,p)):
            continue
        m=d
        while m%p==0:
            m//=p
        if m==1:
            return p
    return 1

def conductor_checks():
    L=1
    raw=0
    seq=[]
    for d in range(2,101):
        M=lcm(L,d)
        b=independent_birth(d)
        assert M//L==b
        if b>1:
            seq.append([d,b])
        L=M
        raw+=1
    assert independent_birth(6)==1 and independent_birth(12)==1
    assert independent_birth(8)==2 and independent_birth(9)==3
    n=0
    for ls in ([1,2,6,12,60],[1,3,9,45],[1,2,4,8,16,32]):
        past=[]
        for L,M in zip(ls,ls[1:]):
            b=M//L
            w=tuple(ramp(b)[a//L] for a in range(M))
            assert ramp(M)==add(scale(lift(ramp(L),M),F(1,b)),w)
            assert all(sum(w[r::L])==0 for r in range(L))
            assert norm2(w)==F(1,12)*(1-F(1,b*b))
            for v,K in past:
                assert inner(lift(v,M),w)==0
            past.append((w,M))
            rebuilt=tuple(F(0) for _ in range(M))
            for v,K in past:
                rebuilt=add(rebuilt,scale(lift(v,M),F(K,M)))
            assert rebuilt==ramp(M)
            assert norm2(rebuilt)==F(M*M-1,12*M*M)
            n+=1
    return {"divisor_birth_checks":raw,"strict_births_through_100":seq,
            "ramp_birth_checks":n}

def errors(ls,ks,ds):
    s=0
    out=[]
    for j,d in enumerate(ds,1):
        K=ks[j]; q=K//ls[j]
        old=(ks[j]//ks[j-1]*s)%q
        s=(old+d)%q
        u=ramp(q)
        c=tuple(q*(u[(r-old)%q]-u[(r-s)%q]) for r in range(K))
        # Independent signed source equation and centered inverse.
        e=tuple(F(q*(int(r%q==old)-int(r%q==s))) for r in range(K))
        assert c==inverse_difference(e)
        assert difference(c)==e
        assert norm2(c)==d*(q-d)
        out.append(c)
    return out,s

def actions(cs,ks):
    xs=[]; ys=[]; x=tuple(F(0) for _ in range(ks[0]))
    for j,c in enumerate(cs,1):
        K=ks[j]
        xx=add(lift(x,K),c)
        # Independent direct cumulative source and inverse.
        total=tuple(F(0) for _ in range(K))
        for ci in cs[:j]:
            total=add(total,lift(difference(ci),K))
        assert xx==inverse_difference(total)
        assert minus(xx,lift(x,K))==c
        y=scale(xx,F(1,K))
        prior=tuple(F(0) for _ in range(K)) if j==1 else scale(lift(ys[-1],K),F(ks[j-1],K))
        assert minus(y,prior)==scale(c,F(1,K))
        xs.append(xx);ys.append(y);x=xx
    B=sum(map(norm2,xs)); H=sum(map(norm2,ys))
    # Independent pairwise Gram evaluation, phases signed.
    b2=F(0);h2=F(0)
    for i,ci in enumerate(cs):
        for j,cj in enumerate(cs):
            K=max(len(ci),len(cj))
            ip=inner(lift(ci,K),lift(cj,K))
            b2+=(len(cs)-max(i,j))*ip
            h2+=sum(F(1,k*k) for k in ks[max(i,j)+1:])*ip
    assert B==b2 and H==h2
    assert F(1,4)*sum(map(norm2,cs))<=B<=len(cs)**2*sum(map(norm2,cs))
    if all(b>=2*a for a,b in zip(ks,ks[1:])):
        V=sum(norm2(c)/k**2 for c,k in zip(cs,ks[1:]))
        assert F(4,9)*V<=H<=4*V
    return B,H,xs

def history_checks():
    cases=0; paths=0; path_rows=[]
    for ls in ([1,2,6],[1,2,6,12],[1,2,6,12,60],[1,3,9]):
        for q in (1,2,3):
            ks=[q*l for l in ls]
            for ds in product(*[range(q) for _ in ls[1:]]):
                cs,s=errors(ls,ks,ds)
                B,H,xs=actions(cs,ks)
                assert H<=F(1,3)
                assert (B==0)==all(d==0 for d in ds)
                paths+=1
            cases+=1
    # Variable comparison bank and fixed future bank (authentic prefix).
    for ls,qs in [([1,2,6,12],[1,2,2,4]),([1,2,6,12],[12,6,2,1]),
                  ([1,3,9],[9,3,1]),([1,2,6],[6,3,1])]:
        ks=[a*b for a,b in zip(ls,qs)]
        for ds in product(*[range(q) for q in qs[1:]]):
            cs,s=errors(ls,ks,ds)
            B,H,xs=actions(cs,ks)
            assert (B==0)==all(d==0 for d in ds)
            paths+=1
        cases+=1
    # Exact cancellation and a noncanceling mutation on authentic 2,3.
    ls=[1,2,6]; ks=[2*l for l in ls]
    cs,s=errors(ls,ks,[1,1])
    B,H,xs=actions(cs,ks)
    assert s==0 and not any(xs[-1]) and norm2(xs[0])==1 and B==1
    assert H==F(1,16)
    cs,s=errors(ls,ks,[1,0])
    Bm,Hm,xsm=actions(cs,ks)
    assert s==1 and Bm==2 and any(xsm[-1])
    # General alternating near-sharp coercivity controls (not seam inputs).
    for N in (4,16,64):
        cs=[(F((-1)**j),F(-(-1)**j)) for j in range(N)]
        # Construct alternating X then take its innovations.
        innov=[cs[0]]+[minus(cs[j],cs[j-1]) for j in range(1,N)]
        assert sum(map(norm2,cs))==N
        assert sum(map(norm2,innov))==4*N-3
        assert F(N,4*N-3)>F(1,4)
    return {"schedule_cases":cases,"histories":paths,
            "neutral_loop_B":str(B),"neutral_loop_H":str(H),
            "mutation_B":str(Bm)}

def retrospective_checks():
    # Tiny exact bridge partitions at beta=4K log 2. Raw B rational
    # denominator divides K, so use dyadic weights, not floating exp().
    npaths=0; cases=[]
    for ls in ([1,2],[1,2,6],[1,2,6,12]):
        K=ls[-1]; qs=[K//l for l in ls]; ks=[K]*len(ls)
        Z=F(0); Zhalf=F(0); capZ=F(1); capHalf=F(1); events=[F(0) for _ in ls[1:]]
        R=[sum(F(1,2**(K*d*(q-d))) for d in range(1,q)) for q in qs[1:]]
        for r in R: capZ*=1+r
        for q in qs[1:]:
            capHalf*=1+sum(F(1,2**((K//2)*d*(q-d))) for d in range(1,q))
        for ds in product(*[range(q) for q in qs[1:]]):
            cs,s=errors(ls,ks,ds)
            B,H,_=actions(cs,ks); assert s==0
            power=4*K*B; assert power.denominator==1
            w=F(1,2**int(power))
            envelope=F(1,2**(K*sum(d*(q-d) for d,q in zip(ds,qs[1:]))))
            assert w<=envelope
            Z+=w; assert int(power)%2==0
            Zhalf+=F(1,2**(int(power)//2));npaths+=1
            for j,d in enumerate(ds):
                if d:events[j]+=w
        assert 1<=Z<=capZ and Z<=Zhalf<=capHalf
        assert Zhalf/Z<=capHalf
        for j,r in enumerate(R):
            assert events[j]<=capZ*r
        cases.append({"L":ls,"paths":prod(qs[1:]),
                      "partition_le_product":Z<=capZ, "mgf_le_half_product":Zhalf/Z<=capHalf})
    # Geometric entropy envelope at a=log 2, independent of action enumeration.
    for q in range(2,65):
        R=sum(F(1,2**(d*(q-d))) for d in range(1,q))
        assert R<=F(4,2**(q-1))
    # True native last binary birth: K=12, q_{N-1}=2; one late defect.
    ls=[1,2,6,12]; ks=[12]*4
    cs,s=errors(ls,ks,[0,1,0]);B,H,xs=actions(cs,ks)
    assert s==0 and B==2 and any(xs[-1])
    # Large prime vs binary ratio upper bounds use exact integers.
    for p in (2,3,5,7,11,31):
        tail=sum(F(4,2**(p*2**(k-1)-1)) for k in range(1,7))
        bound=F(4,2**(p-1))/(1-F(1,2**p))
        assert tail<=bound
    return {"exact_partition_paths":npaths,"partitions":cases,
            "geometric_envelopes":63,"late_binary_defect_B":str(B),
            "prime_tail_cases":6}

def main():
    return {"conductor":conductor_checks(),"history":history_checks(),
            "retrospective":retrospective_checks()}
if __name__=="__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
