"""Exact finite controls for PERIODORUM. No digits of pi used as inputs."""
from fractions import Fraction as Q
from math import gcd, lcm, log


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def mul(x, y):
    a,b=x; c,d=y
    return a*c-b*d, a*d+b*c


def scale(x, q):
    return x[0]*q, x[1]*q


def val(p, u):
    x=Q()
    for c in reversed(p): x=x*u+c
    return x


def poly_mul(a,b):
    x=[Q()]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b): x[i+j]+=v*w
    return x


def rem(p, mod):
    a=list(p)+[Q()]*max(0,2-len(p))
    for i in range(len(a)-1,1,-1):
        t=a[i]/mod[2]
        for j in range(3): a[i-2+j]-=t*mod[j]
    return a[:2]


def reduced_parts(F):
    a,b=rem(F,[-2,0,1])
    x,e=rem(F,[2,-2,1]); d=x+e
    return 4*a,8*b,4*(e-d),4*(d+e)


def modq(x,p):
    return x.numerator*pow(x.denominator,-1,p)%p


def primes(n):
    out=[]
    for p in range(2,n+1):
        if all(p%d for d in out if d*d<=p): out.append(p)
    return out


def machin(N):
    def atan(d):
        s=sum((Q((-1)**k,(2*k+1)*d**(2*k+1)) for k in range(N)),Q())
        t=s+Q((-1)**N,(2*N+1)*d**(2*N+1))
        return min(s,t),max(s,t)
    a,b=atan(5); c,d=atan(239)
    return 16*a-4*d,16*b-4*c


def moment(p,n):
    return sum((c/Q(8*n+j+1) for j,c in enumerate(p)),Q())


def main():
    counts=dict(poles=0,gauges=0,recurrences=0,prime_marks=0,intervals=0,controls=0)
    F=[Q(4),0,0,-2,-1,-1]; D=[Q(1)]+[0]*7+[Q(-1,16)]
    for j in range(65):
        u=Q(j,64); A=u*u-2; B=(u-1)**2+1
        assert val(F,u)/val(D,u)==4*u/A-4*(u-1)/B+4/B
        counts['poles']+=1
    # Rational polynomial multiplier classification, checked by cross-products
    # at each root's quotient ring, independently of period evaluation.
    for k in range(25):
        p=[Q(((i+3)*(k+7))%19-9,i+1) for i in range(k+1)]
        A,B,C,E=reduced_parts(p)
        assert rem(poly_mul(p,[0,4]),[-2,0,1])==[B,A]
        assert rem(poly_mul(p,[8,-4]),[2,-2,1])==[E-C,C]
        counts['poles']+=2
    Fstar=[Q(-1,2),Q(1,2),Q(1,4),Q(-1,4)]
    assert reduced_parts(Fstar)==(0,0,0,4)
    counts['controls']+=1
    # Positive endpoint gauges: D/Q is polynomial with rational coefficients.
    quotient=[Q(1,2),Q(1,2),Q(1,4),0,Q(-1,8),Q(-1,8),Q(-1,16)]
    assert poly_mul(quotient,[2,-2,1])==D
    counts['gauges']+=1
    lo,hi=machin(192)
    for M in (1,2,4,8,16):
        v=[Q(1)]
        for _ in range(2*M): v=poly_mul(v,[1,-1])
        p=[4*x for x in poly_mul(quotient,v)]
        q=4*sum((Q((-1)**j,2*j+1) for j in range(M)),Q())
        blo,bhi=sorted(((-1)**M*(lo-q),(-1)**M*(hi-q)))
        assert blo>0
        counts['gauges']+=1
        for n in (1,2,4,8,16,32):
            partial=sum((moment(p,k)/16**k for k in range(n)),Q())
            beta=Q(4,8*n+1)
            for j in range(1,2*M+1): beta*=Q(j,8*n+1+j)
            assert partial<blo<=bhi<partial+beta/16**n
            counts['intervals']+=1
    N=1024; Z=(Q(1,2),Q(1,2)); B=(Q(1),Q(-1))
    pref=[(Q(),Q())]; power=(Q(1),Q()); state=(Q(),Q()); L=1
    ps=primes(N); best=0; misses=0
    for n in range(1,N+1):
        power=mul(power,Z); pref.append(add(pref[-1],scale(power,Q(1,n))))
        state=add(mul(B,state),(Q(1,n),Q()))
        L=lcm(L,n)
        assert pref[n][0]>0 and pref[n][1]>0
        assert state[0].denominator<=L and L%state[0].denominator==0
        assert L%state[1].denominator==0
        counts['recurrences']+=3
        if n%4: continue
        assert state[1].denominator%2==1
        counts['recurrences']+=1
        for p in ps:
            if p>n: break
            if p==2: continue
            power_p=p
            while power_p*p<=n: power_p*=p
            k=n//power_p
            a,b=pref[k]
            if power_p%4==3: b=-b
            factor=pow(-4,n//4,p)
            for x,y in zip(state,(a,b)):
                observed=modq(power_p*x,p)
                expected=factor*modq(y,p)%p
                assert observed==expected
                assert (x.denominator%power_p==0)==(expected!=0)
                counts['prime_marks']+=2
                if expected==0: misses+=1
        if n%8==0 and n<=512:
            estimate=4*state[1]/16**(n//8)
            err=Q(12,16**(n//8)*(n+1))
            assert estimate-err<lo<=hi<estimate+err
            counts['intervals']+=1
        if n in (64,128,256,512,1024):
            print('clock',n,'imag denominator bits',state[1].denominator.bit_length(),
                  'lcm bits',L.bit_length(),'missing log',format(log(L//state[1].denominator),'.6f'))
    # Saturated denominator alone is not normality: exact rational completion.
    L=1; prev=Q()
    for n in range(1,65):
        L=lcm(L,n); u=Q(16**n,2)-Q(1,L); r=u-16*prev
        assert r>0 and u.denominator==L
        assert u+Q(1,L)==Q(16**n,2)
        prev=u; counts['controls']+=3
    print('prime-mark zero events (both coordinates, not a failure):',misses)
    print('PASS grouped exact checks',counts,'total',sum(counts.values()))
    print('Only displayed missing-log diagnostics use floats.')


if __name__=='__main__': main()
