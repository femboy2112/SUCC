"""Exact negative periodic-point partition coefficient and finite residue certificate."""
from fractions import Fraction as F
from math import comb, log, exp, sqrt, pi
import json


def neg_count(L):
    # Exact boundary 3**k > 2**L: no floating log comparison.
    k=0; power=1; limit=2**L
    while power<=limit:
        power*=3; k+=1
    v=comb(L,k); n=v
    for j in range(k,L):
        v=v*(L-j)//(j+1); n+=v
    return k,n


def partial_exp_minus(x,n):
    term=F(1); s=term
    for j in range(1,n+1):
        term=-term*x/j; s+=term
    return s


def enclosure(x,y,places=14):
    D=10**places
    return [str(F((D*x.numerator)//x.denominator,D)),str(F(-((-D*y.numerator)//y.denominator),D))]


def main():
    M=512
    A=F(0); r=F(97,100)
    for L in range(1,M+1):
        k,N=neg_count(L)
        assert F(N,2**L)<=r**L
        A+=F(N,L*2**L)
    tail=r**(M+1)/((M+1)*(1-r))
    # Odd and even Taylor polynomials bracket exp(-x) for every x>=0.
    lo=partial_exp_minus(A+tail,35)/2
    hi=partial_exp_minus(A,36)/2
    assert 0<lo<=hi<F(1,2)
    alpha=log(2)/log(3); H=-alpha*log(alpha)-(1-alpha)*log(1-alpha)
    q=(1-alpha)/alpha
    c=1/((1-q)*sqrt(2*pi*alpha*(1-alpha)))
    rows=[]
    for L in (16,64,256,1024,4096,16384):
        k,N=neg_count(L)
        normalized=exp(log(N)-L*H+log(L)/2)
        predicted=c*q**(k-alpha*L)
        rows.append(dict(L=L,first_negative_weight=k,normalized_count=normalized,predicted_prefactor=predicted,ratio=normalized/predicted))
    print(json.dumps(dict(exact_counts=M,log_partition_interval=enclosure(A,A+tail),
                         positive_rational_partition_residue_interval=enclosure(lo,hi),
                         tail_upper=enclosure(F(0),tail)[1],
                         negative_radius=exp(-H),cusp_coefficient=sqrt(2)/(sqrt(alpha*(1-alpha))*log(1/q)),
                         asymptotic_smoke=rows),indent=2))


if __name__=='__main__': main()
