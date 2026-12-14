import random, math
from fractions import Fraction as Fr
from math import comb
import mpmath as mp
random.seed(20261214)
def A(y,q=3):
    t=q*y+1; a=(t & -t).bit_length()-1; return t>>a, a
def rw(word):
    j=len(word); K=0; C=0
    for a in word: C=3*C+(1<<K); K+=a
    mod=1<<(K+1); return ((1<<K)-C)*pow(3,-j,mod)%mod, K, C
# XC-01 on huge seeds, far outside x<2^24 (incremental C_w, K)
viol=0; tested=0
for trial in range(400):
    bits=random.choice([64,200,1000,3000]); x=random.getrandbits(bits)|1|(1<<(bits-1))
    y=x; K=0; C=0; minimal_prev=False
    for j in range(1,bits+3):
        C=3*C+(1<<K)
        y,a=A(y); K+=a
        mod=1<<(K+1); r=((1<<K)-C)*pow(3,-j,mod)%mod
        i_=(x==r); ii=(x<mod); iii=(y<2*3**j)
        iv=(y==((3**j*r+C)>>K)+2*3**j*((x-r)>>(K+1))) and (x-r)%mod==0
        if not (i_==ii==iii and iv): viol+=1
        if minimal_prev and not i_: viol+=1
        if j>=max(1,bits-1) and not i_: viol+=1
        minimal_prev=i_; tested+=1
print("XC-01 big-seed pairs tested",tested,"violations",viol,flush=True)
# XC-02 adversarial: nonminimal seeds on the M=7 boundary x=r_(a)+2^{a+1}l, small l, and all-ones prefixes
def gate_pass(x,M,j):
    if x<M: return False
    y=x;K=0
    for i in range(1,j+1):
        y,a=A(y);K+=a
        if M**(i+1)*(1<<K) > (3*M+1)**i*x: return False
    return True
fails={3:0,5:0,7:0,9:0}; n=0
for a in range(1,120):
    r,_,_=rw([a])
    for l in range(1,6):
        x=r+(1<<(a+1))*l
        for M in fails:
            for j in (1,2,3,5,10):
                # nonminimal at depth j?
                y=x;K=0
                for _ in range(j): y,b=A(y);K+=b
                if x>=(1<<(K+1)):
                    n+=1
                    if not gate_pass(x,M,j): fails[M]+=1
for k in range(3,200):
    x=(1<<k)-1+(1<<(k+5))  # nonminimal lift of all-ones prefix
    for M in fails:
        for j in range(1,k+1,7):
            y=x;K=0
            for _ in range(j): y,b=A(y);K+=b
            if x>=(1<<(K+1)):
                n+=1
                if not gate_pass(x,M,j): fails[M]+=1
print("XC-02 adversarial nonminimal checks",n,"gate failures by M",fails)
# Omega_2 exact rationals
def Omega2(x):
    W=Fr(1);S=Fr(0);y=x;seen={}
    j=0
    while True:
        y,a=A(y); j+=1; W*=Fr(3,1<<a); S+=W*W
        if y==1: break
    return S+W*W*Fr(9,16)/(1-Fr(9,16))
for x,claim in [(1,Fr(9,7)),(3,Fr(1089,448)),(7,Fr(19437849,1835008)),(9,Fr(191455713,29360128)),(11,Fr(1701009,458752))]:
    print("Omega2",x,Omega2(x),Omega2(x)==claim)
for x in (27,97,871): print("Omega2",x,float(Omega2(x)))
# P_{4,2}(1) exact via backward tree: sum over x' with A^4 x'=1 of W_4(x')^2, gaps up to 80
def preds(y,amax=90):
    out=[]
    for a in range(1,amax):
        v=(1<<a)*y-1
        if v%3==0: out.append(((v//3),a))
    return out
def P(y,j,amax=60):
    tot=Fr(0); lay=[(y,0)]
    for _ in range(j):
        lay=[(p,K+a) for (z,K) in lay for (p,a) in preds(z,amax) ]
        lay=[(p,K) for p,K in lay if K<amax]
    for p,K in lay: tot+=Fr(3**(2*j),4**K)
    return tot
p41=P(1,4,40); thr=(1/(3*math.exp(1/3)*7**(1/6)))**2
print("P_{4,2}(1) >=",float(p41),"threshold x=3 j=4:",thr, "claim 0.1441275 / 0.0298215")
# census count and integral anchors
cnt=0; pos=0; posint=set(); negint=set()
def comps(K,j):
    # compositions of K into j positive parts
    if j==1: yield (K,); return
    for a in range(1,K-j+2):
        for rest in comps(K-a,j-1): yield (a,)+rest
for j in range(1,11):
    Kmax=math.ceil(j*math.log2(3))+6
    for K in range(j,Kmax+1):
        for w in comps(K,j):
            cnt+=1
            C=0;KK=0
            for a in w: C=3*C+(1<<KK); KK+=a
            d=(1<<K)-3**j
            if d>0: pos+=1
            if C%d==0:
                x=C//d
                if x>0: posint.add((w,x))
                else: negint.add(x)
print("census words",cnt,"positive anchors",pos,"pos integral",sorted(set(x for _,x in posint)),len(posint),"neg integral values",sorted(negint))
# F_q roots
mp.mp.dps=30
for q in (3,5,7):
    F=lambda s: mp.mpf(q)**(s-1)/(2**s-1)-1
    roots=[mp.findroot(F,s0) for s0 in (0.3,0.6,1.0,2.0)]
    mn=mp.findroot(lambda s: mp.diff(lambda t: mp.log(mp.mpf(q)**(t-1)/(2**t-1)),s),1.4)
    print("q",q,"roots",sorted(set(round(float(r),9) for r in roots)),"argmin",float(mn),"min",float(mp.mpf(q)**(mn-1)/(2**mn-1)))
print("2/(3pi^2)=",mp.mpf(2)/(3*mp.pi**2))
# 5x+1 orbit of 7
y=7;seen=set();S=0
for i in range(20000):
    if y in seen: print("REPEAT",i);break
    seen.add(y); y,a=A(y,5); S+=a
print("5x+1 orbit of 7: bits",y.bit_length(),"mean gap",S/20000)
# aperture numbers
for s in (2,1.438032659):
    print("XC-11 s",s,[(2**s/(2**s-1))**j for j in (20,60)])
