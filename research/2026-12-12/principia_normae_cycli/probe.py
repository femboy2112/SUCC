from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb
import json

counts = Counter()
def ck(v, k):
    if not v: raise AssertionError(k)
    counts[k] += 1

def v_p(n,p):
    assert n>0
    k=0
    while n%p==0: n//=p;k+=1
    return k

def step(x):
    y=3*x+1;a=(y&-y).bit_length()-1
    return y>>a,a

def charge(u):
    if not u:return 0
    s=v_p(u,3)
    return (u//3**s)*4**s

def canonical(q):
    if not q:return 0
    r=v_p(q,2)
    return (q//2**r)*2**(r%2)*3**(r//2)

def neutral(u):
    if not u:return 0,0
    k=v_p(u,2)//2
    return 3**k*(u//4**k),k

def excursion(q):
    u=canonical(q);y,a=step(2*u+1);v=(y-1)//2
    t,k=neutral(v)
    return charge(t),1+k,a

# Actual source trajectories with exact finite vacuum completion.
rows=[];max_steps=total_steps=0;negative_nonterminal=0;positive_nonterminal=0
for x0 in range(3,2002,2):
    x=x0;K=0;C=0;D=Q(0);history=[];S=Q(0)
    for m in range(1,10001):
        y,a=step(x)
        S+=Q(2**K,3**m)
        D+=Q((2**a-4)*2**K,3**m)
        C=3*C+2**K;K+=a
        xi=Q(2**K-C,3**m)
        gap=Q(2**K*(y-1),3**m)
        ck(2**a*(y-1)==3*(x-1)-(2**a-4),'centered recurrence')
        ck(x0-xi==gap and xi==1+D,'cycle completion identity')
        ck(Q(2**K*y,3**m)==x0+S,'positive product ledger')
        ck(gap==0 or gap.numerator%2**(K+1)==0,'2-adic completion congruence')
        ck(y==1 or (y%3!=0 and 5*gap>4*x0),'sharp real separation')
        if y!=1:
            ck(xi.denominator==3**max(0,m-v_p(y-1,3)),'exact ternary denominator debt')
            ck(xi.denominator*(x0+1)>2**m,'exponential denominator debt')
            ck(2**m<x0+1 or xi.denominator>1,'integrality deadline')
            negative_nonterminal+=xi<0;positive_nonterminal+=xi>0
        history.append((x,a,y));x=y
        if x==1:break
    ck(x==1,'finite seed control')
    max_steps=max(max_steps,m);total_steps+=m
    # Inter-injection blocks in the literal source.
    inds=[i for i,t in enumerate(history) if t[1]==1]
    for s,t in zip(inds,inds[1:]):
        u=(history[s][0]-1)//2;v=(history[t][0]-1)//2
        w=[a for _,a,_ in history[s:t]]
        bad=(w==[1] or w==[1,2])
        ck(v<=2*u if bad else 16*v<=15*u,'burst contraction bound')
    if x0 in (3,5,7,27,97,871,1999):rows.append({'seed':x0,'accelerated_steps':m,'completion':str(xi)})

# Sharpness sequence: all one-step endpoints equal 5.
sharp=[]
for a in range(1,42,2):
    x=(5*2**a-1)//3;y,k=step(x)
    ck(y==5 and k==a,'sharp-gap source family')
    ratio=Q(4*2**a,3*x)
    ck(ratio>Q(4,5),'sharp-gap strict inequality')
    sharp.append([a,str(ratio)])

# Exhaustive finite cycle-signature quotient and actual macro replay.
for u in range(1,50001):
    q=charge(u);w,k=neutral(u);x=2*u+1
    ck(q%3!=0 and canonical(q)==w,'canonical neutral class')
    for _ in range(k):
        x,a=step(x);ck(a==2,'neutral run exact')
    ck(x==2*w+1 and step(x)[1]!=2,'maximal neutral run')
    z,dt,a=excursion(q);x,a0=step(x)
    ck(a==a0 and a!=2,'defect gate')
    for _ in range(dt-1):
        x,a0=step(x);ck(a0==2,'macro neutral replay')
    ck(charge((x-1)//2)==z,'macro endpoint')
    r=v_p(q,2);base=q//2**r
    fibre=[2**(r-2*s)*3**s*base for s in range(r//2+1)]
    ck(u in fibre and all(charge(v)==q for v in fibre),'exact charge fibre')

# A contracting actual step can increase the cycle charge without bound.
mut=[]
for s in range(2,31):
    u=16*3**(s-1)+2;x=2*u+1;y,a=step(x);v=(y-1)//2
    ck(a==4 and v==3**s and charge(u)==u and charge(v)==4**s,'charge amplification control')
    mut.append([s,str(Q(charge(v),charge(u)))])

# Exact sparse-injection cycle certificate. Finite seed replay above excludes
# cycles with u <= 1000. Remaining cycles have u>=1001 everywhere.
L=1001;A=Q(3*L+1,2*L)
def excesses(total,k):
    if k==0:
        if total==0: yield ()
    elif k==1: yield (total,)
    else:
        for s in range(total+1):
            for tail in excesses(total-s,k-1):yield (s,)+tail

cycle_rows=[]
for r in range(1,9):
    tested=possible=positive=integers=0;k=0
    while A**r*Q(3,4)**k>=1:
        H=0
        while A**r*Q(3,4)**k>=2**H:
            if k==0 and H>0:
                H+=1;continue
            possible+=comb(r+k-1,k)*(comb(H+k-1,k-1) if k else 1)
            for locs in combinations(range(1,r+k),k):
                for ex in excesses(H,k):
                    w=[1]*(r+k)
                    for i,h in zip(locs,ex):w[i]=2+h
                    C0=0;K0=0
                    for a in w:C0=3*C0+2**K0;K0+=a
                    D0=2**K0-3**len(w);tested+=1
                    if D0<=0:continue
                    positive+=1
                    if C0%D0:continue
                    integers+=1;x=C0//D0
                    if x>=2*L+1 and x%2:
                        y=x;actual=[]
                        for a in w:y,aa=step(y);actual.append(aa)
                        ck(not(y==x and actual==w),'reject candidate cycle')
            H+=1
        k+=1
    ck(tested==possible,'exact signature word census')
    cycle_rows.append({'a1':r,'words':tested,'positive_fixed_point_words':positive,'integer_fixed_points':integers,'nonexpanding_max':k-1})
# Stronger count-only filter: for an actual cycle 2^K > 3^m, while
# 2^K/3^m <= ((3L+1)/(3L))^r.  Since A < (4/3)^2, k < 2r.
ck(A < Q(16,9),'finite count range')
count_candidates=[]
for r in range(1,36):
    for k in range(2*r):
        m=r+k;P=3**m
        K=max(r+2*k,P.bit_length())
        upper=(3*L+1)**r*P
        lower=(3*L)**r*2**K
        if lower<=upper:
            count_candidates.append({'a1':r,'m':m,'K':K,'k':k,'H':K-r-2*k})
        ck(r>=35 or lower>upper,'count-only exclusion through 34 injections')
ck(count_candidates==[{'a1':35,'m':41,'K':65,'k':6,'H':18}],'first unexcluded count class')
print(json.dumps({'checks':sum(counts.values()),'counts':dict(counts),'seed_control':{'seeds':1000,'steps':total_steps,'max_steps':max_steps,'negative_nonterminal_completions':negative_nonterminal,'positive_nonterminal_completions':positive_nonterminal,'examples':rows},'sharpness':sharp,'amplification':mut,'cycle_census':cycle_rows,'first_unexcluded_count_classes':count_candidates},indent=2))
