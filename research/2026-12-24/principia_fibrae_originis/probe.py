"""FO exact prime packet and endpoint-aligned phase witness; no digit inputs."""
import importlib.util
import hashlib
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("mo",HERE.parent/"principia_memoriae_originis"/"probe.py")
mo=importlib.util.module_from_spec(sp);sp.loader.exec_module(mo)
go=mo.go
b=16


def primes(limit):
    sieve=bytearray(b"\x01")*(limit+1)
    sieve[:2]=b"\x00\x00"
    for p in range(2,math.isqrt(limit)+1):
        if sieve[p]:
            sieve[p*p::p]=b"\x00"*((limit-p*p)//p+1)
    return [p for p in range(2,limit+1) if sieve[p]]


def packet(N,ps):
    # label: p, literal row, literal numerator, literal denominator,
    # and signed representative in A_N, not an independently rounded phase
    out=[]
    for p in ps:
        if p>8*N:break
        if p<=5:continue
        if p%4==1 and p>2*(N+1):
            if p%8==1:j,c,D=(p+7)//8,4,p
            else:j,c,D=(p+3)//8,-1,p
            coeff=F(1,4*p)
        elif p%4==3 and 3*p>8*N+6 and p<=4*N:
            j,c,D=(p+1)//4,-1,2*p;coeff=F(-1,8*p)
        else:continue
        assert j<=N
        # Independent primary calculation of b^(-j)*c/D.
        rr=c*pow(b,-j,p)*pow(D//p,-1,p)%p
        assert (p*coeff).denominator%p
        assert rr==(p*coeff).numerator*pow((p*coeff).denominator,-1,p)%p
        out.append((p,j,c,D,coeff))
    return out


def packet_sum(P):
    return sum((z[4] for z in P),F())


def literal(j):
    return F(4,8*j-7)-F(2,8*j-4)-F(1,8*j-3)-F(1,8*j-2)


def signed_check(N,P,A):
    S=packet_sum(P);C=A-S
    for p,j,c,D,s in P:
        assert C.denominator%p
        assert (p*A).denominator%p
        # There is exactly one nonintegral contribution at this p.
        assert (A-s).denominator%p
    return S,C


def add(I,J):
    return [I[0]+J[0],I[1]+J[1]]


def scale(I,a):
    return sorted([a*I[0],a*I[1]])


def diff(I,J):
    return add(I,scale(J,-1))


def shift(I,a):
    return [I[0]+a,I[1]+a]


def point(x):
    return [x,x]


def bound_square(x):
    lo,hi=x
    return [0 if lo<=0<=hi else min(lo*lo,hi*hi),max(lo*lo,hi*hi)]


def norm2(c):
    return add(bound_square(c["real"]),bound_square(c["imaginary"]))


def mean(I):
    return go.mean_character(I)


def packet_switch(old,new):
    old=set(old);new=set(new)
    entering=sorted(new-old);leaving=sorted(old-new)
    impulse=packet_sum(entering)-packet_sum(leaving)
    assert impulse==packet_sum(new)-packet_sum(old)
    return dict(entering=entering,leaving=leaving,impulse=impulse)


def bank(B,t0,M,h,Q,mark_h,k=0,parity=True):
    assert B>t0+M and M>=2
    ages=list(range(t0,t0+M));L=len(Q)+1
    last=2*B+L
    U=mo.raw_prefix(last,literal)
    ps=primes(8*last)
    packets={N:packet(N,ps) for N in range(B-ages[-1],2*B-t0)}
    S={N:signed_check(N,P,U[N]/b**N)[0] for N,P in packets.items()}
    switches={N:packet_switch(P,packets[N+1]) for N,P in packets.items()
              if N+1 in packets and P!=packets[N+1]}
    bad=[]
    for n in range(B,2*B):
        N0=n-t0
        predicted=any(x in switches for x in range(N0-M+1,N0))
        actual=any(packets[n-t]!=packets[N0] for t in ages)
        assert predicted==actual
        if actual:bad.append(n)
    assert len(bad)<=M*len(switches)
    delta=F(len(bad),B)
    # same absolute endpoint n, common future cutoff n+L+12:
    # all virtual fields share the same uncomputed tail, retain exact intervals.
    rows={t:[] for t in ages}
    wphase=[];checkpoints=[]
    for n in range(B,2*B):
        cut=n+L+12
        G=shift(list(go.tail_interval(n,cut-n)),U[n])
        p0=b**n*S[n-t0]
        # parity is an actual full-labelled packet functional, not just its sum
        W0=mark_h*p0+(F(len(packets[n-t0])%2,2) if parity else F(0))
        w=shift(scale(G,h),W0-h*p0)
        wphase.append(w)
        for t in ages:
            N=n-t
            P=b**n*S[N];Z=b**t*U[N];K=Z-P
            Y=scale(list(go.tail_interval(N,cut-N)),b**t)
            D=[b**t*literal(N+j+1) for j in range(len(Q))]
            qd=mo.dot(Q,D)
            assert shift(Y,Z)==G
            for j,x in enumerate(D):
                assert b**t*(U[N+j+1]-b*U[N+j])==x
                l=scale(list(go.tail_interval(N+j,cut-N-j)),b**(t+1))
                r=scale(list(go.tail_interval(N+j+1,cut-N-j-1)),b**t)
                assert shift(r,x)==l
            W=mark_h*P+(F(len(packets[N])%2,2) if parity else F(0))
            # Selected phase versus transversely twisted fixed endpoint.
            actual=shift(scale(Y,k),W+h*K+qd)
            if not parity and h==k==mark_h and not any(Q):
                assert actual==scale(G,h)
            f=shift(scale(Y,k-h),qd)
            frozen=add(w,f)
            # Interval arithmetic duplicate errors are correlated (one cutoff);
            # compare lower endpoints using exact common-tail transport.
            if n not in bad:
                assert actual[0]==frozen[0] if h==0 else (
                    actual[0]<=frozen[1] and frozen[0]<=actual[1])
                assert W+h*K+qd+k*Y[0]==W0+h*(G[0]-p0)+(k-h)*Y[0]+qd
            rows[t].append(dict(n=n,N=N,P=P,K=K,Z=Z,Y=Y,D=D,
                                actual=actual,f=f,frozen=frozen,weight=w))
        if n in (B,(3*B)//2,2*B-1):
            checkpoints.append(dict(n=n,cut=cut,G=G,reference_packet=packets[n-t0]))
    grams=[]
    for a in ages:
        for c in ages:
            if a>=c:continue
            v=mean([diff(x["f"],y["f"]) for x,y in zip(rows[a],rows[c])])
            grams.append(dict(t=a,u=c,character=v,norm2=norm2(v)))
    # Bound |Gram| by sqrt using exact rational upper bound (dyadic arithmetic).
    def sqrtup(x):
        D=2**32
        z=math.isqrt((x*D*D).numerator//(x*D*D).denominator)
        if F(z*z,D*D)<x:z+=1
        return F(z,D)
    eps=max((sqrtup(v["norm2"][1]) for v in grams),default=F(0))
    actuals=[];frozen_sq=[]
    for t in ages:
        a=mean([x["actual"] for x in rows[t]])
        c=mean([x["frozen"] for x in rows[t]])
        q=norm2(c);frozen_sq.append(q)
        # Numerical finite certificate via independent upper/lower intervals.
        assert norm2(dict(real=diff(a["real"],c["real"]),imaginary=diff(a["imaginary"],c["imaginary"])))[0]<=4*delta*delta
        actuals.append(dict(t=t,actual=a,frozen=c,actual_norm2=norm2(a),frozen_norm2=q))
    # A finite rigorous lower bound for observed frozen energy cannot exceed
    # the exact Gram upper bound. Uncertain intervals remain as intervals.
    frozen_mean=[sum(q[i] for q in frozen_sq)/M for i in (0,1)]
    bound=F(1,M)+F(M-1,M)*eps
    assert frozen_mean[0]<=bound
    return dict(B=B,t0=t0,M=M,h=h,Q=Q,k=k,mark_h=mark_h,parity=parity,
                literal_events=[go.event(j) for j in range(1,last+1)],
                checkpoints=checkpoints,packets=packets,switches=switches,
                exceptional=bad,exception_fraction=delta,rows=rows,grams=grams,
                actuals=actuals,frozen_mean2=frozen_mean,gram_bound=bound,eps=eps)


def encode(x):
    return json.dumps(x,sort_keys=True,separators=(",",":"),default=str)


def digest(x):
    return hashlib.sha256(encode(x).encode()).hexdigest()


def compact(x):
    return dict(B=x["B"],t0=x["t0"],M=x["M"],h=x["h"],Q=x["Q"],k=x["k"],mark_h=x["mark_h"],parity=x["parity"],
                events=len(x["literal_events"]),switches=len(x["switches"]),
                exceptional=len(x["exceptional"]),exception_fraction=x["exception_fraction"],
                eps=go.outward([x["eps"],x["eps"]]),gram_bound=go.outward([x["gram_bound"]]*2),
                frozen_mean2=go.outward(x["frozen_mean2"]),
                actuals=[dict(t=z["t"],actual_norm2=go.outward(z["actual_norm2"]),
                              frozen_norm2=go.outward(z["frozen_norm2"]),
                              char={k:go.outward(v) for k,v in z["actual"].items() if k!="error"})
                          for z in x["actuals"]],sha256=digest(x))


def select_age(certified_squared_upper, cap):
    """Finite selector for precomputed certified character bounds.
    Inputs: {age: [upper bound |mode_i|^2,...]}. No seed choices.
    """
    ages=sorted(certified_squared_upper)
    assert ages and cap>=0
    cap=min(cap,min(len(v) for v in certified_squared_upper.values()))
    for J in range(cap,0,-1):
        for t in ages:
            if all(q<=F(1,J*J) for q in certified_squared_upper[t][:J]):
                return J,t
    return 0,ages[0]


def run():
    # Finite calibration banks (chosen explicitly, not a claim of asymptotic rates):
    # short-age lock of twisting phase; nonresonant mixed complement character;
    # innovation derivative holdout; exact resonant diagonal.
    data=[bank(67,2,3,1,[],1),
          bank(131,4,3,1,[],2),
          bank(257,6,4,2,[1,-1],-1),
          bank(521,5,2,1,[],1),
          bank(97,5,3,1,[],1,k=1,parity=False)]
    return dict(scope="actual same-endpoint ages and exact protected CRT histories",banks=data)


if __name__=="__main__":
    r=run()
    if "--full" in sys.argv:print(encode(r))
    else:print(encode(dict(scope=r["scope"],full_sha256=digest(r),
                           banks=[compact(x) for x in r["banks"]])))
