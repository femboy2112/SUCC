"""Exact first coefficient crossing, history envelopes and finite descent gate."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from collections import Counter
import json


def B(w):
    return sum(e * 2**j * 3**sum(w[j+1:]) for j,e in enumerate(w))


def envelope(k):
    y=3**k; ell=y.bit_length(); X=1<<ell
    j=[(3**i).bit_length()-1 for i in range(k)]
    bmax=sum(2**a * 3**(k-i-1) for i,a in enumerate(j))
    return ell, F(y-2**k,X-y),F(bmax,X-y)


def parity_replay(n,w):
    for e in w:
        assert n%2==e
        n=(3*n+1)//2 if e else n//2
    return n


def first_passage_words(K):
    stack=[((),1,1,0)]
    out={i:set() for i in range(K+1)}
    while stack:
        w,X,Y,k=stack.pop()
        if w and X>Y:
            out[k].add(w);continue
        stack.append((w+(0,),X*2,Y,k))
        if k<K:stack.append((w+(1,),X*2,Y*3,k+1))
    return out


K_SMALL=10
out=first_passage_words(K_SMALL)
word_checks=deficit_checks=anchor_checks=0
counts=[]
assert out[0]=={(0,)}
for k in range(1,K_SMALL+1):
    ell,lower,upper=envelope(k);X=1<<ell;Y=3**k;D=X-Y
    bounds=[(3**i).bit_length()-1 for i in range(k)]
    alt=set()
    for js in combinations(range(ell),k):
        if any(a>b for a,b in zip(js,bounds)):continue
        w=tuple(int(i in js) for i in range(ell));alt.add(w)
        b=B(w);c=F(b,D)
        assert lower<=c<=upper
        depths=[a-j for a,j in zip(bounds,js)]
        assert depths[0]==0 and all(d>=0 for d in depths)
        assert all(depths[i+1]-depths[i]<=bounds[i+1]-bounds[i]-1 for i in range(k-1))
        lost=sum(F(2**bounds[i]-2**js[i],3**(i+1)) for i in range(k))
        assert (upper-c)*F(D,Y)==lost
        assert lost>=F(sum(d>0 for d in depths),12)
        deficit_checks+=1
        r=(-b*pow(Y,-1,X))%X
        assert 0<r<X and r%2==1
        # The rational periodic center and all integer lifts share the literal history.
        x=c
        for e in w:
            assert x.numerator%2==e
            x=(3**e*x+e)/2
        assert x==c
        for h in (0,1,17):
            n=r+X*h; z=parity_replay(n,w)
            assert X*z==Y*n+b and (z<n)==(n>c)
            anchor_checks+=1
        word_checks+=1
    assert alt==out[k]
    cs=[F(B(w),D) for w in alt]
    assert min(cs)==lower and max(cs)==upper
    counts.append([k,ell,len(alt),str(lower),str(upper)])

# Adjacent block order: exact affine center commutator, checked with rational cycles.
commutators=0
for p in range(2,11):
    for w in product((0,1),repeat=p):
        D=2**p-3**sum(w);b=B(w);x=F(b,D)
        for j in range(1,p):
            u,v=w[:j],w[j:];du=2**len(u)-3**sum(u);dv=2**len(v)-3**sum(v)
            bu,bv=B(u),B(v)
            br=B(v+u)
            assert b-br==du*bv-dv*bu
            y=x
            for e in u:
                assert y.numerator%2==e
                y=(3**e*y+e)/2
            assert y==F(br,D) and D*(x-y)==du*bv-dv*bu
            commutators+=1

# Exact sharp envelope up to K. Reuse numerator recurrence for efficiency:
# Bmax(k+1)=3 Bmax(k)+2^floor(k log_2 3).
K=2000;Y=1;bmax=0;C=F(0);arg=0;milestones=[]
for k in range(1,K+1):
    bmax=3*bmax+(1<<(Y.bit_length()-1));Y*=3
    ell=Y.bit_length();c=F(bmax,(1<<ell)-Y)
    if c>C:C,arg=c,k
    if k in (10,50,100,500,1000,2000):
        milestones.append(dict(K=k,argmax=arg,floor=C.numerator//C.denominator))
    if k<=20:assert c==envelope(k)[2]
H=C.numerator//C.denominator
# Only integer seeds <= H can fail descent on a first-passage block of <= K odd events.
# Determine literal first-passage word (not ordinary first descent), with finite odd-count cap.
checked=unresolved=violations=0;max_k=0;max_steps=0;hist=Counter();max_seeds=[]
for n in range(2,H+1):
    x=n;X=Y=1;k=steps=0
    while True:
        e=x&1
        x=(3*x+1)//2 if e else x//2
        X*=2;steps+=1
        if e:Y*=3;k+=1
        if k>K:
            unresolved+=1;break
        if X>Y:
            checked+=1;hist[k]+=1
            if k>max_k:max_k=k;max_seeds=[n]
            elif k==max_k:max_seeds.append(n)
            max_steps=max(max_steps,steps)
            if x>=n:violations+=1
            break
    assert steps<=((3**(K+1)).bit_length()+1)
assert checked+unresolved==max(0,H-1)
assert violations==0
print(json.dumps(dict(first_passage_word_checks=word_checks,deficit_checks=deficit_checks,anchor_checks=anchor_checks,commutators=commutators,small_layers=counts,K=K,ceiling_floor=H,argmax=arg,milestones=milestones,finite_candidates=H-1,checked=checked,unresolved=unresolved,violations=violations,max_odd_events=max_k,max_steps=max_steps,max_event_seeds=max_seeds[:20],max_event_seed_count=len(max_seeds),histogram=dict(sorted(hist.items()))),indent=2))
