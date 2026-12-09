"""Independent reduced-Fraction check of the authentic 5-primary depth law."""
from fractions import Fraction
import json


def v(n,p):
    n=abs(n); a=0
    assert n
    while n%p==0:
        n//=p; a+=1
    return a


def main():
    U=Fraction(0); depth=charge=0; bands={}
    for N in range(1,1025):
        U=16*U+Fraction(4,8*N-7)-Fraction(2,8*N-4)-Fraction(1,8*N-3)-Fraction(1,8*N-2)
        A=0
        while 5**(A+1)<=8*N:A+=1
        K=(8*N)//5**A
        assert v(U.numerator,5)-v(U.denominator,5)==-A
        R=15*U
        e=v(R.denominator,5)
        assert e==A-1
        depth+=1
        if e:
            c=(R.numerator*pow(R.denominator//5**e,-1,5))%5
            assert c==(3 if K==4 else 2)
            charge+=1
            bands[(A%2,K)]=bands.get((A%2,K),0)+1
    return dict(depth=depth,charge=charge,bands={str(k):x for k,x in bands.items()})


if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True))
