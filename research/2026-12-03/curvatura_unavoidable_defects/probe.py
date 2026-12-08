"""Exact finite checks for Curvatura II; standalone, no pi-digit input."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm, prod
from random import Random
import json


def hratio(xs, ys=None):
    # exp(N H(X|Y)); integer-count certificate, no floating logs.
    if ys is None:
        ys = [None] * len(xs)
    c, j = Counter(ys), Counter(zip(ys, xs))
    return F(prod(n**n for n in c.values()), prod(n**n for n in j.values()))


def tv_joint(rows, b):
    n = len(rows)
    c, j = Counter(q for q, _ in rows), Counter(rows)
    return F(sum(abs(b*j[q,a]-k) for q,k in c.items() for a in range(b)), 2*b*n)


def budget(word, context, headers, B=4, L=3):
    starts = range(B)
    W = [tuple(word[i:i+L]) for i in starts]
    R = hratio(W, headers)
    for k in range(1,L+1):
        # product of exp(B H(k-word | context)) >= b^(B k J) / (b^(B L)/R)^k
        J = L-k+1
        laws = [[(context[i+j], tuple(word[i+j:i+j+k])) for i in starts] for j in range(J)]
        rs = [hratio([w for _,w in rows], [q for q,_ in rows]) for rows in laws]
        combined = [row for rows in laws for row in rows]
        rb = hratio([w for _,w in combined], [q for q,_ in combined])
        assert prod(rs) >= F(2**(B*k*J),1) / (F(2**(B*L),1)/R)**k
        assert rb >= prod(rs)
    # Exact min-mask deficit and finite endpoint transport.
    rows = list(zip(context[:B],word[:B])); c=Counter(q for q,_ in rows); j=Counter(rows)
    delta=tv_joint(rows,2)
    v=F(sum(min(j[q,a] for a in range(2)) for q in c),B)
    assert F(1,2)-v == delta
    mix=[(context[i+j],word[i+j]) for j in range(L) for i in starts]
    assert abs(tv_joint(rows,2)-tv_joint(mix,2))<=F(L-1,B)


def finite_checks():
    n=0
    for word in product(range(2),repeat=6):
        for table in product(range(2),repeat=4):
            for q0 in range(2):
                q=q0; context=[]
                for a in word:
                    context.append(q); q=table[2*q+a]
                budget(word,context,context[:4]); n+=1
    rng=Random(20261203); side=0
    for _ in range(1024):
        word=tuple(rng.randrange(2) for _ in range(6)); advice=tuple(rng.randrange(2) for _ in range(6))
        q=rng.randrange(2); context=[]; headers=[]
        table=tuple(rng.randrange(2) for _ in range(8))
        for a,m in zip(word,advice):
            context.append((q,m)); q=table[4*q+2*m+a]
        headers=[(context[i][0],advice[i:i+3]) for i in range(4)]
        budget(word,context,headers); side+=1
    # An exact passive perfect-prediction countermodel.
    word=(0,0,1,1,0,0); context=word; headers=[word[i:i+3] for i in range(4)]
    budget(word,context,headers)
    assert hratio(headers,headers)==1
    assert tv_joint(list(zip(context[:4],word[:4])),2)==F(1,2)
    # Uniform digit and uniformly chosen f-subset excluding it, exact conditional laws.
    from itertools import combinations
    tight=[]
    for b,f in [(2,1),(4,1),(4,2),(16,1),(16,4)]:
        rows=[(a,S) for a in range(b) for S in combinations(range(b),f) if a not in S]
        c=Counter(S for a,S in rows); j=Counter(rows)
        assert set(c.values())=={b-f}
        assert set(Counter(a for a,S in rows).values())=={len(rows)//b}
        assert all(j[a,S]==1 for a,S in rows)
        tight.append([b,f,len(rows)])
    return {'finite_automata_models':n,'advice_models':side,'entropy_checks_per_model':3,'sharp_advice_channels':tight}


def forcing(n):
    return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)


def reduced(n):
    return F(120*n*n-89*n+16,(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))


def register_checks():
    periods=jets=0
    for depth in range(1,11):
        M=2**depth; start=(depth+3)//4; x=0; seq=[0]
        for n in range(1,start+2*M+1):
            r=reduced(n); x=(16*x+r.numerator*pow(r.denominator,-1,M))%M; seq.append(x)
        for n in range(start,start+M):
            assert seq[n]==seq[n+M]; periods+=1
    for k in (1,2,3):
        q=16**k; M=16*q; seq=[0]
        for n in range(1,q+k+65):
            r=reduced(n); seq.append((16*seq[-1]+r.numerator*pow(r.denominator,-1,M))%M)
        for n in range(k+1,k+65):
            diff=(seq[n+q]-seq[n])%M
            assert diff==q*(11 if n%4<2 else 3); jets+=1
    return {'register_period_checks':periods,'return_jet_checks':jets}


def close_count(values,D,radius):
    # Exact count of ordered pairs, including diagonals and ties.
    assert 0<=radius<F(1,2)
    a=sorted(values); N=len(a); ext=a+[v+D for v in a]; R=radius.numerator*D//radius.denominator
    j=1; forward=0
    for i in range(N):
        j=max(j,i+1)
        while j<i+N and ext[j]-a[i]<=R: j+=1
        forward+=j-i-1
    return N+2*forward


def slow_count(values,D,radius):
    R=radius.numerator*D//radius.denominator
    return sum(min(abs(a-b),D-abs(a-b))<=R for a in values for b in values)


def source_checks():
    # Same-forcing zero-seeded rational state, not completed pi-digit approximation.
    Bmax=4096; maxd=256; end=2*Bmax+maxd
    rs=[forcing(n) for n in range(1,end+1)]
    assert all(r==reduced(n) and r.denominator%2 for n,r in enumerate(rs,1))
    D=lcm(*(r.denominator for r in rs)); seq=[0]
    for r in rs: seq.append((16*seq[-1]+r.numerator*(D//r.denominator))%D)
    # Independent Fraction evolution at small horizon.
    u=F(0)
    for n in range(1,129):
        u=(16*u+reduced(n))%1
        assert u==F(seq[n],D)
    rows=[]; cross=0
    for B in (64,256,1024,4096):
        t=forcing(B+1)/15
        for d in (16,256):
            for a in (0,2):
                I=range(B+(a-B)%4,2*B,4)
                values=[(seq[n+d]-seq[n])%D for n in I]; N=len(values)
                for L in (1,2,3):
                    radius=F(1,16**L)+2*t
                    C=close_count(values,D,radius)
                    if B<=256: assert C==slow_count(values,D,radius); cross+=1
                    E=F(16**L*C,N*N)
                    assert E>=F(16**L,N)
                    rows.append(dict(B=B,d=d,a=a,L=L,N=N,ordered_pairs=C,normalized=str(E)))
    # Exact rational same-forcing aliases: integer /16 seed changes all n>=1 by integers.
    for n in range(1,129):
        assert (seq[n]+16**(n-1)*D)%D==seq[n]
    return {'source_terms_checked':len(rs),'fraction_replay_terms':128,'pair_count_oracle_cases':cross,'alias_checks':128,'collision_rows':rows}


if __name__=='__main__':
    print(json.dumps({**finite_checks(),**register_checks(),**source_checks()},indent=2))
