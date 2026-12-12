"""Exact finite checks for IMPULSUS VACUI; stdlib only, no pi digits input."""
from fractions import Fraction as Q
from math import log

CHANNELS = (0,)*4 + (1,)*4 + (2,)*4 + (3,)*2 + (4,)


def threshold(k, j):
    return Q(1, (8*k+j+1)*(8*k+j+2))


def forcing(k):
    return Q(4,8*k+1)-Q(2,8*k+4)-Q(1,8*k+5)-Q(1,8*k+6)


def intervals(K):
    return sorted((Q(m,16**(k+1)), Q(m,16**(k+1))+threshold(k,j)/16**(k+1))
                  for k in range(K) for m,j in enumerate(CHANNELS,1))


def length(A):
    return sum((b-a for a,b in A), Q())


def shift(A,t):
    out=[]
    for a,b in A:
        u=(a+t)%1; v=u+b-a
        if v<=1:
            out.append((u,v))
        else:
            out.extend(((u,Q(1)),(Q(0),v-1)))
    return sorted(out)


def overlap(A,B):
    i=j=0; s=Q()
    while i<len(A) and j<len(B):
        a,b=A[i]; c,d=B[j]
        s+=max(Q(),min(b,d)-max(a,c))
        if b<=d: i+=1
        if d<=b: j+=1
    return s


def response(A,t):
    return 2*(length(A)-overlap(A,shift(A,t)))


def cutoff(t):
    k=0
    while threshold(k,4)/16**(k+1)>=t:
        k+=1
    return k


def tail(K):
    return Q(1,16**K*(8*K+1)*(8*K+2))


def kernel(s):
    return Q(15,16)*(1-s*s)**2 if abs(s)<1 else Q()


def primitive(s):
    s=max(Q(-1),min(Q(1),s))
    return Q(1,2)+Q(15,16)*(s-Q(2,3)*s**3+s**5/5)


def smooth(A,x,e,mass):
    mix=e*e
    p=mix*mass; d=Q()
    for a,b in A:
        for k in (-1,0,1):
            u=(x-a-k)/e; v=(x-b-k)/e
            p+=(1-mix)*(primitive(u)-primitive(v))
            d+=(1-mix)*(kernel(u)-kernel(v))/e
    return p,d


def integral_smooth(A,e,mass):
    cuts=sorted({Q(0),Q(1)}|{(v+s*e)%1 for ab in A for v in ab for s in (-1,1)})
    result=Q(); checks=0
    for a,b in zip(cuts,cuts[1:]):
        values=[]
        for j in range(5):
            p,d=smooth(A,a+(b-a)*j/4,e,mass)
            assert 0<p<1
            assert d*d <= Q(10,e*e)*p*(1-p)
            values.append(p); checks+=2
        # Boole integrates each polynomial piece (degree at most five) exactly.
        result+=(b-a)*sum(w*v for w,v in zip((7,32,12,32,7),values))/90
    return result, checks


def main():
    checks={'source':0,'response':0,'determinant':0,'smooth':0,'controls':0}
    for k in range(128):
        assert sum(threshold(k,j) for j in CHANNELS)==forcing(k)
        checks['source']+=1
    print('depth | K(t) | D_trunc(t)/t | certified tail / t')
    for n in (4,8,12,16,24,32,48,64,96,128,192,256):
        t=Q(1,16**n); K=cutoff(t)
        A=intervals(K); B=intervals(K+3)
        assert K>=1
        assert all(b-a>=t for a,b in A)
        assert all(c-b>=t for (_,b),(c,_) in zip(A,A[1:]))
        assert A[0][0]+1-A[-1][1]>=t
        assert response(A,t)==30*K*t
        d=response(B,t)
        assert abs(d-30*K*t)<=2*tail(K)
        assert tail(K)<33*t
        checks['response']+=7
        # Direct endpoint computation has rigorous error <= 2*tail(K+3).
        print(n,K,format(float(d/t),'.8f'),format(float(2*tail(K+3)/t),'.3g'))
    for n in range(1,65):
        A=intervals(n)
        mass=length(A)
        assert mass==sum((forcing(k)/16**(k+1) for k in range(n)),Q())
        for h in (1,2,3,5,16,17,-1):
            m=h*16**n
            assert all((m*a).denominator==1 for a,b in A)
            # Character determinant is the sum of its arguments mod 1.
            angles=sum(((m*(b-a))%1 for a,b in A),Q())%1
            assert angles==(m*mass)%1
            assert abs(m)*tail(n)==Q(abs(h),(8*n+1)*(8*n+2))
            checks['determinant']+=3
        checks['source']+=1
    # Rational polynomial kernel; its Fisher integrand is 15*s^2.
    assert primitive(Q(-1))==0 and primitive(Q(1))==1
    assert Q(15)*Q(2,3)==10
    checks['smooth']+=2
    A=intervals(1); mass=length(A)
    for e in (Q(1,8),Q(1,32),Q(1,128)):
        observed,c=integral_smooth(A,e,mass)
        assert observed==mass
        checks['smooth']+=c+1
    # Null and mutation: point-free constant density and wrong branch threshold.
    assert response([(Q(0),Q(1))],Q(1,16))==0
    assert response([(Q(1,4),Q(1,2))],Q(1,32))==Q(1,16)
    altered=list(CHANNELS); altered[0]=4
    assert sum(threshold(0,j) for j in altered)!=forcing(0)
    checks['controls']+=3
    print('PASS exact grouped checks',checks,'total',sum(checks.values()))
    print('No floating value participates in an assertion.')


if __name__=='__main__':
    main()
