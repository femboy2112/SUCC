# Exact rational quadratic-record regression; standard library only.
from fractions import Fraction as F

def quad_probe():
    checks=0; example={}
    for n in range(1,1025):
        x=n; M=1; A=1; B=0; record=F(0); j=0
        while j<2000:
            V=F(3*M-2*B,2*A)
            old=record
            record=max(old,V)
            width=(record**2-old**2)/n**2
            prev=old**2/n**2
            assert width>=0
            if x==1:
                assert prev<=F(9,16) and width>=F(27,16) and width>=1+prev
                assert 1/width<=F(16,27)
                if n in (1,2,3,7,27): example[n]=(j,str(width),float(1/width))
                checks+=1
                break
            assert record/n<=F(3,4)
            checks+=1
            e=x%2
            A*=3**e; B=3**e*B+e*M; M*=2
            x=(3*x+1)//2 if e else x//2; j+=1
        else: raise AssertionError("cap")
    return checks,example

if __name__ == "__main__":
    print(quad_probe())
