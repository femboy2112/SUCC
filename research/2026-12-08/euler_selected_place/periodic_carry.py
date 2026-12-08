"""Exact periodic addresses and first nonzero rounding carries on selected BBP hits."""
from fractions import Fraction
from hashlib import sha256
from math import gcd, lcm
import json

LANES = [(1, 4), (4, -2), (5, -1), (6, -1)]
HITS = [(451, 597), (810, 1119), (1669, 2739), (1675, 2527)]


def primes(n):
    p = 2
    while p*p <= n:
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        yield n


def anchor(rows):
    # Each floor of a lane costs at most one before its signed weight.
    scale = 16**rows
    total = 0
    for k in range(rows):
        total += sum(c*(scale//(8*k+j)) for j,c in LANES)
        scale //= 16
    # Omitted terms at this scale are bounded by 8*16/15 < 9.
    error = 8*rows + 9
    return total-error, total+error


def nearest(a,b):
    return (2*a+b)//(2*b)


def period(j,h):
    q = 16**h-1
    den = q//gcd(j,q)
    s = h
    for p in primes(h):
        while s%p == 0 and pow(16,s//p,den)==1%den:
            s//=p
    return s


def probe_hits():
    rows = max(l for _,l in HITS) + 80
    lo,hi = anchor(rows)
    def centered(n,h):
        D = 16**(rows-n+1)
        q = 16**h-1
        a,b = lo%D,hi%D
        assert lo//D==hi//D
        j = nearest(q*a,D)
        assert j==nearest(q*b,D)
        return j, q*a-j*D, q*b-j*D,D

    results = []
    for n,l in HITS:
        h=l-n
        q=16**h-1
        j,a,b,D=centered(n,h)
        assert 0<a<b or a<b<0
        # The next h base-16 digits give floor(16^h z_n), independent
        # of the nearest-integer operation. Verify the boundary carry.
        digit=(lo%(16**(rows-n+1)))//(16**(rows-l+1))
        assert digit==(hi%(16**(rows-n+1)))//(16**(rows-l+1))
        old=gcd(j,q)
        for t in range(1,60):
            c=nearest(16**t*a,D)
            assert c==nearest(16**t*b,D)
            jnew,*_=centered(n+t,h)
            assert (jnew-16**t*j-c)%q==0
            if c==0:
                assert gcd(jnew,q)==old
                continue
            assert 1<=abs(c)<=8
            new=gcd(jnew,q)
            assert c%gcd(old,new)==0
            break
        else:
            raise AssertionError("insufficient holdout")
        results.append(dict(clocks=[n,l],lag=h,word_boundary_j_minus_word=j-digit,
                            least_period=period(j,h),word_cancelled_gcd=old,
                            first_nonzero_after=t,signed_carry=c,exit_cancelled_gcd=new,
                            residual_trillionths=[10**12*a//D,-((-10**12*b)//D)],
                            numerator_sha256=sha256(format(j,"x").encode()).hexdigest()))
    return results


def mobius(n):
    e=0
    for p in primes(n):
        if n%(p*p)==0:
            return 0
        e+=1
    return (-1)**e


def local_checks():
    # A small base allows exhaustive primitive-period and integer-atom controls.
    # Keep strict endpoints away from nearest-rounding ties.
    checks=0
    for base in (2,3):
        for h in range(1,7):
            Q=base**h-1
            for j in range(Q):
                residual=Fraction((-1)**j,7)
                x=(j+residual)/Q
                for s in range(1,h+1):
                    if h%s: continue
                    expected=0
                    for e in range(1,s+1):
                        if s%e: continue
                        y=(base**e-1)*x
                        err=abs(y-nearest(y.numerator,y.denominator))
                        expected+=mobius(s//e)*(err<=Fraction(base**e-1,6*Q))
                    den=Q//gcd(j,Q)
                    exact=next(i for i in range(1,h+1) if pow(base,i,den)==1%den)
                    assert expected==int(exact==s)
                    checks+=1
    return checks


def clock_checks():
    # Finite frequency over a complete period, then test Haar independence.
    ps=(7,13,19,37,73,43)
    orders={p:next(s for s in range(1,p) if pow(16,s,p)==1) for p in ps}
    L=lcm(*orders.values())
    cov=[]
    for i,p in enumerate(ps):
        for r in ps[i+1:]:
            e,f=orders[p],orders[r]
            count=sum(pow(16,t,p)==1 and pow(16,t,r)==1 for t in range(1,L+1))
            assert count*lcm(e,f)==L
            assert Fraction(count,L)/Fraction(1,e*f)==gcd(e,f)
            cov.append((p,r,count))
    assert orders[37]==orders[73]==9 and orders[43]==7
    return dict(orders=orders,clock_cycle=L,joint_counts=cov)

def signed_shells():
    # Extract each true z_n once, with a certified radius <=1/G.
    from collections import Counter
    from math import isqrt
    sizes=(73,173,451)
    last=2*max(sizes)+5
    rows=last+50
    G=16**24
    lo,hi=anchor(rows)
    z=[]
    for n in range(last+1):
        D=16**(rows-n+1)
        a,b=lo%D,hi%D
        assert lo//D==hi//D and (a*G//D)==(b*G//D)
        z.append(a*G//D)

    def prime(t):
        return t>1 and all(t%i for i in range(2,isqrt(t)+1))
    def centered(A):
        return A-G*nearest(A,G)
    result=[]
    for B in sizes:
        j=0
        while (j+1)**5<=B:
            j+=1
        blocks=[]
        block=0
        for n in range(B,2*B):
            block+=int(n>B and prime(2*n-1))
            blocks.append(block)
        counts=Counter()
        sectors=[0,0,0]
        direct=0
        for n in range(B,2*B):
            for l in range(n+1,2*B):
                if blocks[l-B]-blocks[n-B]<=j:
                    continue
                u=centered(z[l]-z[n])
                # Exact-minus-grid signed difference is <1/G. Reject any
                # case where this could change the nearest-integer branch.
                assert G-2*abs(u)>2
                c=nearest(16*u,G)
                w=16*u-c*G
                assert G-2*abs(w)>32
                # Independently retain the next gap before applying the cutoff.
                v=centered(z[l+1]-z[n+1])
                assert abs(v-w)<=17
                counts[c]+=1
                sectors[0]+=G-abs(v) if c==0 else 0
                sectors[1]+=max(0,-v) if c==1 else 0
                sectors[2]+=max(0,v) if c==-1 else 0
                direct+=16*max(0,G-16*abs(u))-G
        N=sum(counts.values())
        proxy=16*sum(sectors)-N*G
        assert abs(proxy-direct)<=272*N
        # Each selected v differs from its exact representative by <1/G.
        # Width of the signed interval for the ordered B^-2 normalization:
        center=Fraction(2*proxy,B*B*G)
        err=Fraction(2*16*N,B*B*G)
        result.append(dict(B=B,unordered_PS_far=N,zero=counts[0],plus_one=counts[1],
                           minus_one=counts[-1],other=N-counts[0]-counts[1]-counts[-1],
                           completed_signed_over_B2_billionths=[
                               ((center-err)*10**9).__floor__(),
                               ((center+err)*10**9).__ceil__()]))
    return result


def prime_word_census():
    h=9
    M=8192
    rows=M+h+60
    lo,hi=anchor(rows)
    Q=16**h-1
    first={}
    counts=[0]*4
    censors=0
    D=16**(rows+1)
    for n in range(1,M+1):
        D//=16
        a,b=lo%D,hi%D
        assert lo//D==hi//D
        j=nearest(Q*a,D)
        assert j==nearest(Q*b,D)
        typ=int(j%37==0)+2*int(j%73==0)
        counts[typ]+=1
        first.setdefault(typ,n)
        c=nearest(16*(Q*a-j*D),D)
        assert c==nearest(16*(Q*b-j*D),D)
        if typ and c:
            assert not ((typ%2 and (16*j+c)%37==0) or
                        (typ>=2 and (16*j+c)%73==0))
            censors+=1
    return dict(lag=h,start=1,stop=M,
                neither_only37_only73_both=counts,
                first_start_by_class=[first.get(i) for i in range(4)],
                nonzero_carry_exit_with_at_least_one_previously_cancelled_prime=censors)


if __name__=="__main__":
    print(json.dumps(dict(selected=probe_hits(),period_sieve_checks=local_checks(),
                          prime_clocks=clock_checks(),signed_shells=signed_shells(),
                          selected_prime_word_census=prime_word_census()),indent=2))
