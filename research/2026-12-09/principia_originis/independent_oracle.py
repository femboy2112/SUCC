from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm, isqrt, comb
import json


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))


def forcing(n):
    return Q(60,8*n-7)-Q(30,8*n-4)-Q(15,8*n-3)-Q(15,8*n-2)


def residue(x,p):
    assert x.denominator % p != 0
    return x.numerator*pow(x.denominator,-1,p)%p


def main():
    counts=dict(source=0, birth=0, retarded=0, unit=0, binary=0,
                prebirth=0, full_partitions=0, thermal_histograms=0,
                causal_conditioning=0)
    Bset=(8,16,32,64,127,256)
    state=[Q(0)]; den=[1]; inputs=[Q(0)]
    for n in range(1,2*max(Bset)+2):
        g=forcing(n)
        inputs.append(g)
        state.append(16*state[-1]+g)
        den.append(lcm(den[-1],g.denominator))
        counts['source']+=1
    for B in Bset:
        N=2*B+1; R=state[N]; q=R.denominator
        bank=[]
        for p in range(max(6,B+1),8*B+1):
            if not prime(p) or p*p<=8*N or q%p or q%(p*p)==0:
                continue
            births=[n for n in range(1,B+1) if inputs[n].denominator%p==0]
            if not births:
                continue
            j=births[0]
            assert den[j-1]%p and den[j]%p==0
            counts['birth']+=1
            ret=sum((residue(p*inputs[n],p)*pow(16,-n,p)
                     for n in range(j,N+1) if inputs[n].denominator%p==0),0)%p
            assert residue(p*R,p)*pow(16,-N,p)%p==ret and ret!=0
            f=(-ret)%p; counts['retarded']+=1
            bank.append((p,f,j))
        for p,f,j in bank[:2]+bank[-2:]:
            for k in sorted({0,1,p-1,f,(f+1)%p}):
                alt=R+16**N*Q(k,p)
                assert (alt.denominator==q)==(k!=f)
                counts['unit']+=1
                prior=state[j-1]+16**(j-1)*Q(k,p)
                assert (prior.denominator%p==0)==(k!=0)
                counts['prebirth']+=1
                for n in (B,N):
                    delta=16**n*Q(k,p)
                    assert den[n]%p==0
                    assert int(den[n]*delta)%16**n==0
                    counts['binary']+=1
            for t in (Q(1,3),Q(1,7),Q(1)):
                for h in (0,1,2,p):
                    hist=[Q(0)]*p
                    for k in range(p):
                        if k!=f:
                            hist[h*k%p]+=t if k else 1
                    assert sum(hist)==1+(p-2)*t
                    if h%p:
                        # Exact signed coefficient array: t times all roots,
                        # plus (1-t) at 0, minus t at forbidden charge.
                        expected=[t]*p
                        expected[0]+=1-t
                        expected[h*f%p]-=t
                        assert hist==expected
                    else:
                        assert hist[0]==sum(hist)
                    counts['thermal_histograms']+=1
                # Conditioning the causal prior on a terminal unit is the
                # exact allowed thermal measure; excluded mass <=1/p.
                assert t/(1+(p-1)*t)<=Q(1,p)
                counts['causal_conditioning']+=1
        if B<=32 and len(bank)>=2:
            small=bank[:2]
            allowed=[[k for k in range(p) if k!=f] for p,f,j in small]
            hist=[0]*3
            for ks in product(*allowed):
                hist[sum(k!=0 for k in ks)]+=1
            d,e=(z[0]-2 for z in small)
            assert hist==[1,d+e,d*e]
            counts['full_partitions']+=1
    return counts


if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True))
