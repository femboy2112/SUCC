from fractions import Fraction as Q
from collections import Counter
from math import factorial, isqrt
from random import Random
import json

C=Counter()
def check(x,k):
    if not x: raise AssertionError(k)
    C[k]+=1

def force(n):
    return Q(4,8*n-7)-Q(2,8*n-4)-Q(1,8*n-3)-Q(1,8*n-2)

def beta(a,b):
    p=1
    for i in range(b):p*=a+i
    return Q(factorial(b-1),p)

def read_uniform(m,bit):
    if m<1:raise ValueError('positive range required')
    k=(m-1).bit_length()
    while True:
        v=0
        for _ in range(k):v=2*v+bit()
        if v<m:return v

def sample(bit):
    k=0
    while read_uniform(16,bit)==0:k+=1
    n=k+1;s=8*n-7
    lane=read_uniform(15,bit)
    j=3 if lane<6 else 4 if lane<10 else 5
    a=read_uniform(s,bit);b=read_uniform(s+j,bit)
    return n,j,a,b,a==b==0

def bits(v,k):return [int(d) for d in f'{v:0{k}b}'] if k else []
# Exact branch controls: scripted fair-bit inputs, not empirical probabilities.
for n in range(1,65):
    s=8*n-7
    for lane,j in ((0,3),(6,4),(10,5)):
        for a,b in ((0,0),(0,s+j-1),(s-1,0)):
            stream=iter([0]*(4*(n-1))+bits(1,4)+bits(15,4)+bits(lane,4)+bits(a,(s-1).bit_length())+bits(b,(s+j-1).bit_length()))
            got=sample(lambda:next(stream))
            check(got==(n,j,a,b,a==b==0),'literal sampler branch')
# Independent exact formula for alpha via alternating Machin series.
def atan_bounds(k,terms):
    a=sum((Q((-1)**i,(2*i+1)*k**(2*i+1)) for i in range(terms)),Q())
    b=a+Q((-1)**terms,(2*terms+1)*k**(2*terms+1))
    return min(a,b),max(a,b)
a,b=atan_bounds(5,180);c,d=atan_bounds(239,180)
lo=a-d/4;hi=b-c/4
H=144
terms=[Q(0)]+[force(n) for n in range(1,H+1)]
head=sum((terms[n]/16**n for n in range(1,H+1)),Q())
head_hi=head+force(H+1)/(15*16**H)
check(head<lo<hi<head_hi,'independent Machin contained in BBP interval')
U=Q(0);raw=[U];completed=[]
for n in range(0,129):
    if n:U=16*U+terms[n];raw.append(U%1)
    # All 129 scaled phases (not merely a decimal approximation) have certified integer parts.
    l=lo*16**n;h=hi*16**n
    k=l//1
    check(k==h//1,'Machin certified carry')
    tlo=sum((terms[n+j]/16**j for j in range(1,H-n+1)),Q())
    thi=tlo+force(H+1)/(15*16**(H-n))
    check(U+tlo<=l<h<=U+thi,'actual completed phase source containment')
    completed.append((l-k,h-k))
    if n:
        A=8*n+1;lower=beta(A,2)-2*beta(A,3);upper=beta(A,2)
        check(lower<=l-U<h-U<=upper,'beta bracket against independent Machin')
        check((1-lower/upper)<=Q(4,A+2),'tail reweighting bound')
# Independently integrate centered threshold average by sorted breakpoints.
def energy(xs):
    N=len(xs);zbar=sum(xs,Q())/N;points=sorted(Counter(xs).items());val=Q(0);last=Q(0);m=N
    for z,count in points+[(Q(1),0)]:
        a=Q(m,N)-zbar-Q(1,2)
        val+=((z+a)**3-(last+a)**3)/3
        m-=count;last=z
    return val

def b2(x):x%=1;return x*x-x+Q(1,6)
rows=[]
for B in (2,4,8,16,32,64):
    xs=raw[B:2*B];E=energy(xs);shift=energy([(16*x)%1 for x in xs]);P=E-shift/256
    check(E==sum((b2(x-y) for x in xs for y in xs),Q())/(2*B*B),'independent Green pair identity')
    check(P>=0,'primitive projection nonnegative')
    # Rounded toward zero for comparison with JS display, not proof of a limit.
    ys=[4*x*(1-x) for x in xs]
    ms=[sum((y**j for y in ys),Q())/B for j in range(1,4)]
    rows.append(dict(B=B,energy_floor_1e8=int(E*10**8),primitive_floor_1e8=int(P*10**8),moments_floor_1e6=[int(x*10**6) for x in ms]))
# Positive reference law of a prime birth: all p-1 units are exact distinct characters.
def primes_between(a,b):
    return [p for p in range(a,b) if p>=2 and all(p%d for d in range(2,isqrt(p)+1))]
gal=[]
for B in (8,16,32,64):
    ps=set(primes_between(8*B+1,16*B))
    bank=[]
    for t in range(B+1,2*B):
        for p,c in ((8*t-7,4),(8*t-3,-1)):
            if p in ps:bank.append((t,p,c));break
    for t,p,c in bank:
        for n in range(B,2*B):
            u=raw[n]*p
            check(u.denominator%p!=0,'p-integral coordinate')
            v=u.numerator*pow(u.denominator,-1,p)%p
            check(v==(0 if n<t else c*pow(16,n-t,p)%p),'literal birth coordinate')
        c0=c%p
        check({c0*j%p for j in range(1,p)}==set(range(1,p)),'unit character mean numerator -1')
        check(sum(c0*j%p==c0 for j in range(1,p))==1,'identity source pin')
    gal.append(dict(B=B,rails=len(bank)))
# False friend: first vacuum moment is correct while second is wrong.
w=Q(75,112);v=Q(224,225)
check(w*v==Q(2,3) and w*v*v!=Q(8,15),'scalar false friend')
print(json.dumps(dict(checks=sum(C.values()),counts=dict(C),raw_shells=rows,galois=gal,certified_carries=len(completed)),indent=2,sort_keys=True))
