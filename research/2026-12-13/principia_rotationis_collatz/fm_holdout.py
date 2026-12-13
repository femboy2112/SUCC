"""Exact winding and finite bank holdouts; numerical spectral smoke checks."""
import json, math
from fractions import Fraction
import numpy as np


def odd_step(x,a=3):
    z=a*x+1
    k=(z&-z).bit_length()-1
    return z>>k,k


def walk(n,a,cap=1000):
    seen={}; states=[]; gaps=[]
    x=n
    while x not in seen and len(states)<cap:
        seen[x]=len(states);states.append(x)
        x,k=odd_step(x,a);gaps.append(k)
    return states,gaps,seen.get(x)


def test():
    prefixes=transitions=cycle_checks=harmonic_checks=distinct_checks=0
    max_parseval_error=0.0
    controls=[]
    for a in (3,5,9):
        for n in range(1,202,2):
            xs,gaps,tau=walk(n,a,cap=150)
            # Do not classify unresolved finite paths as escapes.
            assert len(xs)==len(set(xs))
            x=n; A=1; K=0; B=1; C=0
            for i,(y,k) in enumerate(zip(xs,gaps),1):
                assert x==y
                x1=(a*y+1)>>k
                assert (x1<<k)==a*y+1 and x1%2
                C=a*C+A; B*=a; A<<=k; K+=k
                assert A*x1==B*n+C and A==1<<K
                assert K<=n.bit_length()+math.ceil(math.log2(a+1))*i
                transitions+=1; x=x1
            assert sum(Fraction(1,y*y) for y in xs)<=Fraction(5,4)  # 1+integral tail bound for odd positives
            for h0 in (1,2,4,16,64):
                e=sum(min(Fraction(4),Fraction(16*h0*h0,y*y)) for y in xs)
                assert e<=16*h0
            distinct_checks+=1
            for h in (1,2,4):
                # Mantissa extraction avoids float overflow for huge unresolved prefixes.
                def logmant(y):
                    j=y.bit_length()-1
                    return math.log2(float(Fraction(y,1<<j)))
                u=np.exp(2j*np.pi*h*np.array([logmant(y) for y in xs]))
                lam=np.exp(2j*np.pi*h*math.log2(a))
                ep=np.array([math.log1p(float(Fraction(1,a*y)))/math.log(2) for y in xs])
                assert np.max(np.abs(u[1:]-lam*u[:-1]*np.exp(2j*np.pi*h*ep[:-1])),initial=0)<2e-12
                N=len(u); spec=np.abs(np.fft.fft(u))**2/N**2
                roots=np.exp(2j*np.pi*np.arange(N)/N)
                lhs=np.dot(spec,np.abs(roots-lam)**2)
                rhs=(np.sum(np.abs(u[1:]-lam*u[:-1])**2)+abs(u[0]-lam*u[-1])**2)/N
                max_parseval_error=max(max_parseval_error,abs(lhs-rhs))
                assert abs(lhs-rhs)<2e-12
                if tau is not None:
                    cyc=u[tau:]; p=len(cyc); spec=np.abs(np.fft.fft(cyc))**2/p**2
                    roots=np.exp(2j*np.pi*np.arange(p)/p)
                    rhs=np.mean(np.abs(np.exp(2j*np.pi*h*ep[tau:])-1)**2)
                    assert abs(np.dot(spec,np.abs(roots-lam)**2)-rhs)<2e-12
                    cycle_checks+=1
                harmonic_checks+=1
            prefixes+=1
            if n in (1,13,27) and a in (3,5):
                controls.append(dict(a=a,n=n,visited=len(xs),period=None if tau is None else len(xs)-tau))
    # Compile marked parity words independently of input, then select the
    # unique j-odd-event prefix ending at an odd integer. The direct odd
    # map is used ONLY in the comparison oracle.
    H=31; J=4; max_m=H.bit_length()+2*J
    bank=[(1,0,0)]; selected={}; bank_words=0
    for m in range(max_m+1):
        A=1<<m
        for B,C,j in bank:
            bank_words+=1
            if j>J:continue
            residue=(-C*pow(B,-1,A))%A if A>1 else 0
            start=residue or A
            for n in range(start,H+1,A):
                y=(B*n+C)//A
                if y%2:
                    assert (n,j) not in selected
                    selected[n,j]=(y,m)
        bank=[v for B,C,j in bank for v in ((B,C,j),(3*B,3*C+A,j+1)) if v[2]<=J]
    for n in range(1,H+1):
        k=(n&-n).bit_length()-1;y=n>>k
        for j in range(J+1):
            assert selected[n,j]==(y,k)
            y,a=odd_step(y);k+=a
    assert len(selected)==H*(J+1)
    # Explicit irrational-tone reference and periodic off-band control.
    band=[]
    a=3; h=1; lam=np.exp(2j*np.pi*math.log2(3)); theta0=np.angle(lam)
    for N in (64,256,1024,4096):
        u=lam**np.arange(N); spectrum=np.abs(np.fft.fft(u))**2/N**2
        roots=np.exp(2j*np.pi*np.arange(N)/N); delta=N**(-.25)
        out=spectrum[np.abs(roots-lam)>=delta].sum()
        assert out<=4/(N*delta**2)+1e-10
        band.append(dict(N=N,synthetic_tone_outside=float(out),bound=4/(N*delta**2)))
    print(json.dumps(dict(prefixes=prefixes,exact_transitions=transitions,distinct_checks=distinct_checks,
      harmonic_smoke_checks=harmonic_checks,cycle_smoke_checks=cycle_checks,max_parseval_error=max_parseval_error,
      controls=controls,compiled_word_entries=bank_words,compiled_odd_labels=len(selected),synthetic_band=band),indent=2))


if __name__=='__main__':test()
