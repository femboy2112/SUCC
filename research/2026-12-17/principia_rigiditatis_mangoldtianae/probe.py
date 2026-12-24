"""Native Pascal conductors and exact 3-primary phase averages."""
from fractions import Fraction as F
from math import comb,lcm,gcd
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location(
    "relative",Path(__file__).resolve().parent.parent/
    "principia_rigiditatis_operis_relativi/probe.py")
rw=importlib.util.module_from_spec(spec)
spec.loader.exec_module(rw)
ar,cr,vc=rw.ar,rw.cr,rw.vc


def odd(n):
    return n//(n&-n)


def pp(n):
    """exp(Lambda(n)), including 1; independent trial factorization."""
    if n<2: return 1
    p=2
    while p*p<=n and n%p: p+=1
    if p*p>n: return n
    while n%p==0: n//=p
    return p if n==1 else 1


def lcms(n):
    seq=[1]
    for k in range(1,n+1):
        seq.append(lcm(seq[-1],k))
    return seq


def pascal(n):
    return n*lcm(*(comb(n-1,j) for j in range(n)))


def h_table(n):
    H=[1]
    for N in range(1,n+1):
        H.append(lcm(H[-1],3,2*N-1))
    return H


def depth(U):
    return ar.oc.val(U.denominator,3)


def dist(z):
    return min(z%1,(-z)%1)


def trace_payload(U):
    """Average P over a=1 mod3, fixed prime-to-3 component."""
    d=depth(U); q=3**max(0,d-1)
    ans=F(1)
    for j in rw.D:
        m=q//gcd(q,j)
        ans+=(F(1,2)-2*dist(m*j*U))/(m*m)
    return ans


def trace_direct(U):
    q=3**max(0,depth(U)-1)
    return sum((rw.p(U+F(t,q)) for t in range(q)),F())/q


def trace_bound(U):
    q=3**max(0,depth(U)-1)
    return sum((F(gcd(q,j)**2,2*q*q) for j in rw.D),F())


def subgroup(K):
    """Galois units fixing the prime-to-3 component and first ternary digit."""
    e=ar.oc.val(K,3)
    if e<1:return [1]
    Q=3**e; R=K//Q
    return [(1+R*((3*t)*pow(R,-1,Q)%Q))%K
            for t in range(3**(e-1))]


def relative_depth(U,V):
    return depth(V-U)


def angle_survives(U,V,v=1):
    return (v % 3**max(0,relative_depth(U,V)-1))==0


def trace_work(rows,raw):
    W=sum((w*(trace_payload(raw[M])-trace_payload(raw[N])) for N,M,K,w in rows),F())
    b=sum((w*(trace_bound(raw[N])+trace_bound(raw[M])) for N,M,K,w in rows),F())
    assert abs(W)<=b
    return W,b


def compensated(N,raw,corr,H,terms=8):
    x,e=rw.pi_lift(N,raw[N],terms)
    tail=sum((cr.force(N+j)/16**j for j in range(2,terms+1)),F())
    z=corr[N+1]/16+tail
    a=(raw[N+1]-corr[N+1])/16
    assert x-z==a
    assert 0<=a<F(1,16*H[N+1])
    return z,x,e,a


def receipt():
    raw,corr,anchors=rw.sew(1000)
    H=h_table(1001);L=lcms(8005)
    births=[(N,H[N]//H[N-1],2*N-1) for N in range(2,101) if H[N]!=H[N-1]]
    profiles=[]
    for a in range(3,8):
        q=3**a
        cuts=[(q+1)//4,(3*q+7)//8] if a%2 else [(q+7)//8,(q+1)//2,(5*q+3)//8,(3*q+1)//4]
        for lo,hi in zip(cuts,cuts[1:]):
            for word in ((1,1),(2,1),(1,2),(3,2),(1,1,1)):
                rows=rw.cohort(lo,hi,word)
                if not rows or max(max(r[:3]) for r in rows)>1000:continue
                W,b=trace_work(rows,raw)
                actual=sum((w*(rw.p(corr[M+1]/16)-rw.p(corr[N+1]/16)) for N,M,K,w in rows),F())
                profiles.append(dict(a=a,lo=lo,hi=hi,word=word,count=len(rows),
                    trace_work=str(W),trace_bound=str(b),selected_work=str(actual),
                    first_harmonic_angle_survivors=sum(angle_survives(raw[N],raw[M]) for N,M,_,_ in rows),
                    relative_depth_range=[min(relative_depth(raw[N],raw[M]) for N,M,_,_ in rows),
                    max(relative_depth(raw[N],raw[M]) for N,M,_,_ in rows)]))
    # Non-authentic test with rising active depth, phase locked near zero.
    alien=[dict(d=d,selected=str(rw.p(F(1,3**d))),
        trace=str(trace_payload(F(1,3**d)))) for d in range(2,10)]
    long_gaps=[]
    for N in range(1,651):
        h,_=cr.mark(N)
        if h<6: continue
        M=cr.step(N,"C")
        long_gaps.append(dict(N=N,M=M,h=h,source_depth=depth(raw[N]),
            target_depth=depth(raw[M]),relative_depth=relative_depth(raw[N],raw[M])))
    return dict(parent="6b8f5506968f76cc65df3b7b61aae71491eb90b6",
      births=births, pascal=[dict(n=n,L=L[n],row=pascal(n)//n) for n in range(1,31)],
      samples=[dict(N=N,depth=depth(raw[N]),H_bits=H[N].bit_length(),
          trace=str(trace_payload(raw[N])),trace_bound=str(trace_bound(raw[N])),
          projection_envelope=str(F(1,16*H[N+1]))) for N in (1,2,3,4,8,16,32,64,128,256,512)],
      cohorts=profiles,long_gaps=long_gaps,alien=alien)


if __name__=="__main__":
    print(json.dumps(receipt(),indent=2))
