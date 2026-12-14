"""Exact finite controls for Gandalf IV; Python standard library only.
No proof of the asymptotic Bourgain–Chang bound or pi normality is attempted.
"""
from fractions import Fraction as F
from math import isqrt, prod
from itertools import combinations, product


def isprime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p)+1))


def order16(p):
    v, t = 16 % p, 1
    while v != 1:
        v = v * 16 % p
        t += 1
    return t


def good_primes(B):
    return [p for p in range(4*B+1, 8*B+1)
            if isprime(p) and order16(p)**3 >= p]


def gaussian(last):
    x = y = F(0)
    ys = [y]
    for j in range(1, 8*last+1):
        x, y = x+y+F(1,j), y-x
        if j % 8 == 0:
            ys.append(y)
    return ys


def rail(n,p):
    k = 8*n//p
    c = (F(0),F(1,2),F(3,4),F(5,6))[k]
    return F((4*pow(16,n,p)*(-1)**((p-1)//2)*c.numerator
              *pow(c.denominator,-1,p)) % p,p)


def primary(x,p):
    d = x.denominator
    if d % p:
        return F(0)
    assert (d//p) % p
    return F((x.numerator*pow(d//p,-1,p))%p,p)


def reference(ys,q):
    """Tent interpolation of the sum law, without using any prime rail."""
    t = [F(0) for _ in range(q)]
    for y in ys:
        z = q*(y%1)
        k = z.__floor__()
        a = z-k
        t[k] += 1-a
        t[(k+1)%q] += a
    return [v/len(ys) for v in t]


def ref_table_sweep(y,q):
    """Independent exact Haar-fiber integration by boundary events."""
    y %= 1
    cuts = sorted({F(0), F(1)} | {F(i,q) for i in range(q)} |
                  {(y-F(i,q))%1 for i in range(q)})
    table = [[F(0) for _ in range(q)] for _ in range(q)]
    for left,right in zip(cuts,cuts[1:]):
        a=(left+right)/2
        i=(q*a).__floor__()
        j=(q*((y-a)%1)).__floor__()
        table[i][j]+=right-left
    return table


def table(ys,aa,q):
    N=len(ys)
    c=[[0]*q for _ in range(q)]
    for y,a in zip(ys,aa):
        i=(q*(a%1)).__floor__()
        j=(q*((y-a)%1)).__floor__()
        c[i][j]+=1
    return [[F(v,N) for v in row] for row in c]


def diagnostics(tab,t,q):
    row=[sum(r) for r in tab]
    col=[sum(tab[i][j] for i in range(q)) for j in range(q)]
    ref=[[t[(i+j+1)%q]/q for j in range(q)] for i in range(q)]
    D=sum(abs(tab[i][j]-ref[i][j]) for i,j in product(range(q),repeat=2))
    marginal=sum(abs(x-F(1,q)) for x in row+col)
    diag=[F(0)]*q
    for i,j in product(range(q),repeat=2):
        diag[(i+j+1)%q]+=tab[i][j]-row[i]*col[j]
    err=sum(abs(d-(v-F(1,q))) for d,v in zip(diag,t))
    assert sum(diag)==0 and marginal<=2*D and err<=3*D
    return D,marginal,err,sum(abs(v-F(1,q)) for v in t)


def lock_seed(ys,B):
    """Shell-dependent 3-power seed; no pi oracle. Exact integer rounding."""
    d=1
    while d<16**(2*B)*B*B:
        d*=3
    s=-F(round(d*ys[2*B]/16**(2*B)),d)
    return s


def bounds(x):
    k=(x*10**6).__floor__()
    return f'[{k},{k+1}]'


def main():
    count=0
    for q in (2,3,4,7,16):
        for y in (F(0),F(1,q),F(1,2*q),F(3,11),F(17,19),F(1)-F(1,97)):
            t=reference([y],q)
            tab=ref_table_sweep(y,q)
            assert all(tab[i][j]==t[(i+j+1)%q]/q for i,j in product(range(q),repeat=2))
            assert all(sum(row)==F(1,q) for row in tab)
            assert sum(t)==1
            count+=1
    print('PASS',count,'independent reference-table integrations')
    # Predeclared, disjoint shell starts. Use all good primes, no fitted selection.
    ys=gaussian(512)
    for B in (32,80,192):
        ns=range(B,2*B)
        ps=good_primes(B)
        assert len(ps)>=3
        Y=[(4*ys[n])%1 for n in ns]
        s=lock_seed(ys,B)
        Ylock=[(4*(ys[n]+16**n*s))%1 for n in ns]
        # 4y_N raw tail plus propagated error from the rounded endpoint seed.
        lock_bound=F(12,8*B+1)+F(12,16*B+1)+F(2,B*B)
        assert max(min(y,1-y) for y in Ylock)<=lock_bound
        aa={p:[rail(n,p) for n in ns] for p in ps}
        primary_cases=cuts=0
        for p in ps:
            for n,a in zip(ns,aa[p]):
                assert a==primary(4*ys[n],p)
                assert a==primary(4*(ys[n]+16**n*s),p)
                primary_cases+=1
            for n,a,c in zip(range(B,2*B-1),aa[p],aa[p][1:]):
                if 8*n//p==8*(n+1)//p:
                    assert (c-16*a)%1==0
                    cuts+=1
        # Verify multi-prime CRT on predetermined first/middle/last primes.
        chosen=(ps[0],ps[len(ps)//2],ps[-1]); crt_cases=0
        for r in (2,3):
            for pp in combinations(chosen,r):
                Q=prod(pp)
                for hh in (tuple(1 for _ in pp),tuple((-1)**i*(i+1) for i in range(r))):
                    for idx,n in enumerate(ns):
                        # each phase = 16^n * c_i/p_i; extract coefficient at n=0
                        c=sum(h*int(p*aa[p][idx])*pow(16,-n,p)*(Q//p)
                              for h,p in zip(hh,pp))%Q
                        assert all(c%p for p in pp)
                        assert sum(h*aa[p][idx] for h,p in zip(hh,pp))%1==F(c*pow(16,n,Q)%Q,Q)
                        crt_cases+=1
        print('SHELL',B,'good primes',len(ps),'primary+seed cases',primary_cases,
              'same-coefficient shifts',cuts,'CRT cases',crt_cases)
        for q in (4,8):
            for name,cloud in (('actual',Y),('locked',Ylock)):
                t=reference(cloud,q)
                rows=[diagnostics(table(cloud,aa[p],q),t,q) for p in ps]
                means=[sum(row[i] for row in rows)/len(rows) for i in range(4)]
                print(name,'q',q,'mean table L1 / marginal L1 / diagonal error / common resonance',
                      *(bounds(x) for x in means))
    # Exact high-order false friend, no independence claim beyond proper marginals.
    for q in (2,3,5):
        for r in (1,2,3):
            rows=[a+((-sum(a))%q,) for a in product(range(q),repeat=r)]
            for omit in range(r+1):
                assert len({a[:omit]+a[omit+1:] for a in rows})==q**r
            assert all(sum(a)%q==0 for a in rows)
    print('PASS 9 high-order proper-marginal / locked-sum controls')


if __name__=='__main__':
    main()
