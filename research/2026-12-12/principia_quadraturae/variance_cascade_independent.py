"""Independent exact binary polynomial, cycle trace and joint parity checks."""
from fractions import Fraction as Q
from math import factorial
from itertools import product
from collections import Counter
import json


def conv(a,b,k):
    return [sum((a[j]*b[i-j] for j in range(i+1)),Q()) for i in range(k+1)]


def log_series(a,k):
    # formal L'=a'/a, a(0)=1
    L=[Q(0)]
    for j in range(1,k+1):
        L.append(a[j]-sum((i*L[i]*a[j-i] for i in range(1,j)),Q())/j)
    return L


def invert(a):
    n=len(a);M=[[Q(v) for v in row]+[Q(i==j) for j in range(n)]for i,row in enumerate(a)]
    for i in range(n):
        p=next(j for j in range(i,n) if M[j][i]);M[i],M[p]=M[p],M[i]
        c=M[i][i];M[i]=[v/c for v in M[i]]
        for j in range(n):
            if i!=j:
                c=M[j][i];M[j]=[x-c*y for x,y in zip(M[j],M[i])]
    return [row[n:]for row in M]


def main():
    polys=series=traces=joint=0
    for n in range(13):
        N=2**n;K=12
        a=[Q(1)]+[Q(0)]*K;freq=Counter({0:1})
        for j in range(n):
            x=2**j
            a=conv(a,[Q((-1)**(i//2)*x**i,factorial(i)) if i%2==0 else Q(0) for i in range(K+1)],K)
            new=Counter()
            for t,w in freq.items():new[t+x]+=w;new[t-x]+=w
            freq=new
        assert freq==Counter(range(-(N-1),N,2));polys+=1
        L=log_series(a,K)
        # Independently extract log(sinc(N theta))-log(sinc(theta)).
        sinc=lambda B:[Q((-1)**(i//2)*B**i,factorial(i+1))if i%2==0 else Q(0)for i in range(K+1)]
        p=log_series(sinc(N),K);q=log_series(sinc(1),K)
        assert L==[x-y for x,y in zip(p,q)] and -2*L[2]==Q(N*N-1,3)
        series+=K+1
    for N in range(1,25):
        A=[[Q(2*(i==j)-((i-j-1)%N==0)-((i-j+1)%N==0))+Q(1,N) for j in range(N)]for i in range(N)]
        G=invert(A)
        tr=sum((G[i][i]-Q(1,N)for i in range(N)),Q())
        assert 4*tr==Q(N*N-1,3);traces+=1
    # Independent parity code derivation using formal bit signs rather than forward replay.
    for n in range(1,7):
        M=[Counter(),Counter()]
        for bits in product((-1,1),repeat=2*n):
            x=sum(bits[j]*2**j for j in range(n));y=sum(bits[j+n]*2**j for j in range(n))
            p=0 if sum(b<0 for b in bits)%2==0 else 1
            M[p][(x,y)]+=1
        for i in range(2*n+1):
            for j in range(2*n+1-i):
                v=sum(w*x**i*y**j for (x,y),w in M[0].items())-sum(w*x**i*y**j for (x,y),w in M[1].items())
                expected=2**(2*n-1)*2*factorial(n)**2*2**(n*(n-1)) if i==j==n else 0
                assert v==expected;joint+=1
    print(json.dumps(dict(polynomial_cases=polys,series_coefficients=series,green_trace_cases=traces,joint_moment_cases=joint),indent=2))

if __name__=='__main__':main()
