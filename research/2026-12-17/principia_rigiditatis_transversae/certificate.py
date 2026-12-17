"""Exact arithmetic receipts for TR-01--06. No digits, no float proof inputs."""
from fractions import Fraction as F
from math import lcm, gcd
import json
from pathlib import Path

B_RAD = 16

def frac(x):
    return x % 1

def rp(n):
    return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)

def rq(n):
    return F(2,4*n-3)+F(2,8*n-5)+F(1,2*(2*n-1))-F(1,2*(8*n-1))

def envelopes(n):
    return lcm(2*n-1,4*n-1,8*n-7,8*n-3),lcm(2*n-1,4*n-3,8*n-5,8*n-1)

def prime(n):
    return n>=2 and all(n%d for d in range(2, __import__('math').isqrt(n)+1))

def births(B):
    return [(p+1)//2 for p in range(max(5,2*B-1),4*B-2,2) if prime(p)]

def order(p):
    v=16%p; d=1
    while v!=1:
        v=16*v%p; d+=1
    return d

def chronology(N, changes=None):
    changes=changes or {}; P=Q=V=a=F(0); H=1; k=0
    rows=[(P,Q,H,a,k,0)]
    for n in range(1,N+1):
        pn,qn=envelopes(n); g=gcd(pn,qn); d=changes.get(n,F(0))
        assert g*d==int(g*d)
        P=16*P+rp(n)+d; Q=16*Q+rq(n)+d
        # Recover gamma independently from exact signed null, using CRT.
        L=lcm(pn,qn); A=pn//g; C=qn//g
        z=L*(rp(n)-rq(n)); assert z.denominator==1
        gamma=F((int(z)*pow(C,-1,A))%A if A>1 else 0,pn)
        assert gamma==(F(2,15) if n==1 else rp(n))
        old_H,old_a=H,a; H=lcm(H,3,2*n-1)
        V=16*V+gamma+d
        a=frac(H*V)/H
        c=H*(16*old_a+gamma+d-a); assert c.denominator==1
        k=(16*(H//old_H)*k+int(c))%H
        assert F(k,H)+a==frac(P)
        assert k%(H//old_H)==int(c)%(H//old_H)
        assert ((V*H//1)%H)==k  # true floor, including negative mutated histories
        rows.append((P,Q,H,a,k,int(c)))
    return rows

def phases(rows):
    return [F(k,H) for _,_,H,_,k,_ in rows]

def G(x):
    x=frac(x); return x*x-x+F(1,6)

def energy(v,B):
    return sum((G(x-y) for x in v for y in v),F(0))/(B*B)

def local(v,B,t):
    p=2*t-1; D=order(p); suffix=v[t:2*B]
    E=energy(suffix,B)
    r=sum((G(x-y) if (i-j)%D==0 else G(p*(x-y))/p**2
           for i,x in enumerate(suffix) for j,y in enumerate(suffix)),F(0))/(B*B)
    assert r>=0 and r<=F(1,6)*(F(1,B)+F(1,D)+F(1,p*p))
    return E,r,E-r

def direct_local(v,B,t):
    p=2*t-1; suffix=v[t:2*B]
    return sum((energy([frac(x+F(pow(16,i,p)*a,p)) for i,x in enumerate(suffix)],B)
                for a in range(p)),F(0))/p

def nearest(x):
    return (x+F(1,2))//1

def lock_stage(B,N,changes):
    # Rational lookahead provides a rigorous bound on the actual completed reference.
    assert B>N
    Qs=[p for p in range(max(5,2*N+1),2*B,2) if prime(p)]
    M=__import__('math').prod(Qs)
    assert M>0
    base=chronology(2*B,changes)
    y=base[2*B][0]/16**B  # prior changes none after N
    j=nearest(-M*y)%M
    updates={}
    for p in Qs:
        t=(p+1)//2; a=j*pow((pow(16,B-t,p)*(M//p))%p,-1,p)%p
        if a>p//2: a-=p
        updates[t]=F(a,p)
    assert frac(sum((16**(B-t)*e for t,e in updates.items()),F(0)))==F(j,M)
    L=0
    while 16**(L+1)*B<=M: L+=1
    mutated=chronology(2*B,{**changes,**updates})
    for n in range(1,2*B+1):
        assert mutated[n][0]-mutated[n][1]==base[n][0]-base[n][1]
        assert mutated[n][3]==base[n][3]
        if n<=N: assert mutated[n]==base[n]
    actual=phases(mutated)
    # For n<=2B, compare raw/cofactor to lookahead arithmetic (no π input).
    for n in range(B,min(B+L,2*B)):
        dist=min(actual[n],1-actual[n]); H=mutated[n][2]
        assert dist<=F(1,B)+F(1,(8*n+1)**2)+F(1,H)
    return {**changes,**updates}, {"B":B,"prior_clock":N,"prime_count":len(Qs),"conductor_bits":M.bit_length(),"locked_clocks":L,"lock_fraction":str(F(L,B)),"nonzero_edits":sum(bool(e) for e in updates.values())}

def run():
    out={"scope":"exact finite receipts; asymptotic proof in manuscript", "cofactor_and_transverse":[],"locks":[]}
    # Fresh holdouts 11, 37, 97; direct j averaging for all smaller primes.
    for B in (5,11,19,37,64,97):
        rows=chronology(2*B); v=phases(rows); r=[]; s=[]; direct=0
        for t in births(B):
            E,R,S=local(v,B,t); r.append(R); s.append(S)
            if B<=11 or t==births(B)[-1]:
                assert R==direct_local(v,B,t); direct+=1
            # Exact off-passport perturbation must preserve anchor and null.
            if t==births(B)[0]:
                pert=chronology(2*B,{t:F(1,2*t-1)})
                for n in range(2*B+1):
                    assert pert[n][0]-pert[n][1]==rows[n][0]-rows[n][1]
                    assert pert[n][3]==rows[n][3]
                    assert phases(pert)[n]==frac(v[n]+(F(pow(16,n-t,2*t-1),2*t-1) if n>=t else 0))
        # Decimal summaries are display only; exact equality verified above.
        out['cofactor_and_transverse'].append({"B":B,"births":len(r),"direct_average_checks":direct,"R_B_display":float(sum(r)/len(r)),"Sigma_B_display":float(sum(s)/len(s)),"E_B_display":float(energy(v[B:2*B],B))})
    # An all-zero nonliteral cloud has positive pointwise stress despite a small reference.
    v=[F(0)]*130; B=64; sample=[local(v,B,t) for t in births(B)]
    assert sum(s for _,_,s in sample)>0
    assert 2*gcd(*envelopes(3))*rp(3)>1
    for n in range(4,1001):
        g=gcd(*envelopes(n)); assert 2*g*rp(n)<F(9,10)
        for j in (-3,-1,1,3):
            assert g*g*((rp(n)+F(j,g))**2-rp(n)**2)>=F(j*j,10)
    ch={}
    for B,N in ((97,5),(1501,194)):
        ch,receipt=lock_stage(B,N,ch);out['locks'].append(receipt)
    out['stiffness_clocks']=997;out['clock_3_negative_control']=True
    return out

if __name__=='__main__':
    result=run(); print(json.dumps(result,indent=2,sort_keys=True))
