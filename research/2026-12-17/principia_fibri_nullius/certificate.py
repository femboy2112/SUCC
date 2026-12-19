"""Exact rational HNR certificate. No BBP digits or zeta-zero inputs."""
from fractions import Fraction as F
from math import gcd, lcm, isqrt
import json

def tape(N):
    P=[F(0)]; Q=[F(0)]; delta=[F(0)]; force=[F(0)]; env=[1]
    for n in range(1,N+1):
        # Independent odd rearrangements from CC-03.
        p=F(4,8*n-7)-F(1,8*n-3)-F(3*n-1,(2*n-1)*(4*n-1))
        q=F(2,4*n-3)+F(2,8*n-5)+F(3*n,(2*n-1)*(8*n-1))
        P.append(16*P[-1]+p); Q.append(16*Q[-1]+q)
        dd=tuple(range(8*n-7,8*n))
        raw=sum((F(c)/d for c,d in zip((4,-4,-2,-4,-1,-1,F(1,2)),dd)),F(0))
        assert p-q==raw
        force.append(raw)
        delta.append(P[-1]-Q[-1])
        assert delta[n]==16*delta[n-1]+raw
        env.append(lcm(env[-1],*range(8*n-7,8*n,2)))
        assert env[n]%P[n].denominator==env[n]%Q[n].denominator==0
        assert env[n]%delta[n].denominator==env[n]%raw.denominator==0
    return P,Q,delta,force,env

def primes(x):
    sieve=bytearray(b'\x01')*(x+1)
    sieve[:2]=b'\x00\x00'
    for p in range(2,isqrt(x)+1):
        if sieve[p]: sieve[p*p::p]=b'\x00'*((x-p*p)//p+1)
    return [p for p in range(3,x+1,2) if sieve[p]]

def maxima(x,ps):
    for p in ps:
        if p>x: break
        q=p
        while q*p<=x:q*=p
        yield p,q

def pick(B,q):
    low,high=8*B+1,16*B-9
    if q<=4*B-5:
        t=(low+q-1)//q
        if (t*q)%8==0:t+=1
        d=t*q
    elif q in (4*B-3,4*B-1):d=3*q
    elif q<=8*B-5:d=2*q
    elif q in (8*B-3,8*B-1):return q,True
    else:d=q
    assert low<=d<=high and d%8 and d%q==0
    return d,False

def shell(B,T,ps):
    P,Q,D,f,E=T;N=2*B-1
    actual=lcm(*(D[n].denominator for n in range(B,N+1)))
    joint=lcm(*(v.denominator for n in range(B,N+1) for v in (P[n],Q[n])))
    inside=lcm(*(f[n].denominator for n in range(B+1,N+1)))
    assert actual==joint==E[N] and E[N]%inside==0
    K=E[N]//inside
    assert lcm(inside,D[B].denominator)==E[N]
    assert gcd(int(E[N]*D[B]),K)==1
    witness_count=0;edge=0
    if B>=4:
        assert ((8*B-3)*(8*B-1))%K==0
        expected_K=1
        for p,q in maxima(16*B-9,ps):
            assert q>=9
            d,at_edge=pick(B,q);n=d//8+1
            assert f[n].denominator%q==0
            if at_edge:
                assert n==B and D[n].denominator%q==0
                edge+=1
                expected_K*=p
            else:
                assert B<n<=N
                assert D[n].denominator%q==0 or D[n-1].denominator%q==0
                assert inside%q==0
            witness_count+=1
        assert expected_K==K
    return {"B":B,"bits":E[N].bit_length(),"K":K,"prime_witnesses":witness_count,"edge_witnesses":edge}

def prefix(N,T,ps):
    P,Q,D,f,E=T;ld=lf=lj=1
    for n in range(1,N+1):
        ld=lcm(ld,D[n].denominator);lf=lcm(lf,f[n].denominator)
        lj=lcm(lj,P[n].denominator,Q[n].denominator)
        assert ld==lf==lj==E[n]
    births=set()
    number=0
    for p in ps:
        q=p
        while q<=8*N-1:
            n=q//8+1
            assert D[n].denominator%q==0 and f[n].denominator%q==0
            births.add(n)
            number+=1
            q*=p
    return sorted(births),number

def crt(a,m,b,n):
    g=gcd(m,n)
    assert (b-a)%g==0
    k=n//g
    s=0 if k==1 else ((b-a)//g*pow(m//g,-1,k))%k
    return (a+m*s)%(m*k),m*k

def unit(E,seed):
    a=seed%E
    while gcd(a,E)!=1:a=(a+1)%E
    return a

def quantize(x,bits):
    return F(((x%1)*2**bits).__floor__(),2**bits)

def nearest_integer(x):
    return (x+F(1,2)).__floor__()

def local_decode(y0,y1,r):
    m=r.denominator
    b=nearest_integer(m*(y1-16*y0))%m
    return (b*pow(r.numerator,-1,m))%m if m>1 else 0,m

def decode_shell(B,T,seed):
    _,_,D,f,E=T;N=2*B-1;L=E[N]
    a=unit(L,seed)
    bits=(68*(16*B)**7).bit_length()
    y={n:quantize(a*D[n],bits) for n in range(B,N+1)}
    x,M=0,1
    for n in range(B+1,N+1):
        b,m=local_decode(y[n-1],y[n],f[n])
        x,M=crt(x,M,b,m)
    K=L//M
    # K (y_B - x Delta_B) = t(E Delta_B) mod K.
    if K>1:
        k=nearest_integer(K*(y[B]-x*D[B]))%K
        t=k*pow(int(L*D[B]),-1,K)%K
        x+=M*t
    assert x%L==a
    return bits,K

def decode_sparse(N,T,ps,seed):
    _,_,D,f,E=T;a=unit(E[N],seed)
    births,_=prefix(N,T,ps)
    clocks={t for n in births for t in (n-1,n)}
    bits=(68*(8*N)**7).bit_length()
    y={n:quantize(a*D[n],bits) for n in clocks}
    x,M=0,1
    for n in births:
        b,m=local_decode(y[n-1],y[n],f[n]);x,M=crt(x,M,b,m)
    assert M==E[N] and x==a
    return {"N":N,"bits_per_report":bits,"clock_count":len(clocks-{0}),
            "total_bits":bits*len(clocks-{0})}

def erasures(B,T,ps):
    _,_,D,f,E=T;N=2*B-1
    all_m=lcm(*(f[n].denominator for n in range(B+1,N+1)))
    K=E[N]//all_m
    cases=[set(),{B},{N},{B+1,B+2},{n for n in range(B,N+1) if n%7==0}]
    for erased in cases:
        good=[n for n in range(B+1,N+1) if n not in erased and n-1 not in erased]
        lost=set(range(B+1,N+1))-set(good)
        assert len(lost)<=2*len(erased)
        c=lcm(*(f[n].denominator for n in good));rhs=K
        for n in lost:rhs*=f[n].denominator
        assert rhs%(E[N]//c)==0
    return len(cases)

def phi(E):
    n=E;out=E
    for p in range(2,isqrt(n)+1):
        if n%p==0:
            out=out//p*(p-1)
            while n%p==0:n//=p
    if n>1:out=out//n*(n-1)
    return out

def tower(T):
    _,_,D,f,E=T
    # Actual A_2, with normalized conditional means on genuine unit groups.
    N=2;units=[a for a in range(E[N]) if gcd(a,E[N])==1]
    norm=[];ranks=[];stage=1
    for n in range(N+1):
        if n:stage=lcm(stage,f[n].denominator)
        assert stage==E[n]
        sizes={};sums={};count=0
        for a in units:
            r=a%E[n];s=F((a%11)-5)+(F(1) if a==1 else 0)
            sizes[r]=sizes.get(r,0)+1;sums[r]=sums.get(r,F(0))+s
            if (a-1)%stage==0:count+=1
        assert count==phi(E[N])//phi(E[n])
        assert len(sizes)==phi(E[n]) and set(sizes.values())=={count}
        ranks.append(count)
        norm.append(sum((s*s/sizes[r] for r,s in sums.items()),F(0)))
    assert norm==sorted(norm)
    return {"N":N,"ranks":ranks,"energies":[str(x) for x in norm],
            "nonnegative_debt":[str(norm[n+1]-norm[n]) for n in range(N)]}

def algebra_check():
    # Exhaustive regular-action pair entries on actual E_1=105;
    # use intermediate divisor apertures to test kernel/coset sectors.
    L=105; units=[a for a in range(L) if gcd(a,L)==1]
    rows=[]
    for d in (1,3,15,105):
        kernel=[a for a in units if (a-1)%d==0]
        classes={}
        for a in units:
            for b in units:
                relative=a*pow(b,-1,L)%L
                allowed=a%d==b%d
                assert allowed==(relative in kernel)
                classes.setdefault(relative,0);classes[relative]+=1
        assert set(classes.values())=={len(units)}
        assert len(kernel)*phi(d)==len(units)
        rows.append({"divisor":d,"blocks":len(kernel),"matrix_size":phi(d),
                     "erasure_fidelity":str(F(1,phi(d)))})
    return rows

def gap_check(B,T,seed):
    _,_,D,f,E=T;N=2*B-1
    a=unit(E[N],seed)
    if a==1:return 0
    F_B=lcm(*(f[n].denominator for n in range(B+1,N+1)))
    K=E[N]//F_B
    def dist(t):return min(t%1,-t%1)
    vals=[dist((a-1)*f[n]) for n in range(B+1,N+1)]
    if any(vals):
        assert max(vals)>=F(1,max(f[n].denominator for n in range(B+1,N+1)))
    else:
        assert dist((a-1)*D[B])>=F(1,K)
    return 1

def receipt():
    Bmax=1024;T=tape(2*Bmax-1);P,Q,D,f,E=T
    ps=primes(8*(2*Bmax-1)-1)
    bcases=list(range(1,129))+[137,211,257,511,1024]
    rows=[shell(b,T,ps) for b in bcases]
    births,qp=prefix(2*Bmax-1,T,ps)
    assert E[20]//D[20].denominator==13  # literal non-saturation
    a=unit(E[20],1+D[20].denominator)
    # ensure actual alias inside known congruence class, not accidental unit search.
    a=next(1+t*D[20].denominator for t in range(1,13) if gcd(1+t*D[20].denominator,E[20])==1)
    assert a!=1 and (a-1)*D[20]%1==0 and (a-1)*D[18]%1!=0
    decoded=[]
    for b in (1,2,3,7,13,31,127,257):
        for seed in (1,123456789,10**90+17):
            bits,K=decode_shell(b,T,seed);decoded.append((b,bits,K))
    sparse=[decode_sparse(n,T,ps,10**40+23) for n in (1,7,31,127,512)]
    gap=sum(gap_check(b,T,10**i+7) for b in (1,2,3,7,31,127) for i in range(1,8))
    return {"shells":len(rows),"max_B":Bmax,
            "prime_witness_checks":sum(r["prime_witnesses"] for r in rows),
            "edge_checks":sum(r["edge_witnesses"] for r in rows),
            "small_shells":[str(E[2*b-1]) for b in (1,2,3)],
            "selected_rows":[r for r in rows if r["B"] in (7,13,31,64,127,137,211,257,511,1024)],
            "prefix_clocks":2*Bmax-1,"prime_power_birth_checks":qp,"distinct_birth_clocks":len(births),
            "instantaneous_alias":{"n":20,"E_over_D":13,"fails_at_clock":18},
            "noisy_shell_decodes":len(decoded),"sparse_prefix_decodes":sparse,
            "erasure_cases":sum(erasures(b,T,ps) for b in (7,31,127)),
            "gap_sample_checks":gap,"tower":tower(T),"algebra":algebra_check(),
            "status":"exact finite certificates and holdouts; analytic proofs in manuscript"}

if __name__=="__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))
