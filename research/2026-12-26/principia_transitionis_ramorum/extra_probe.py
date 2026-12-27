"""Independent cheap controls for switching, exact sieve and rank counterexamples."""
from fractions import Fraction as F
from math import gcd
import json
from branch_probe import branch, cc, block_word

def direct(y):
    x=3*y+1;a=0
    while x%2==0:x//=2;a+=1
    return x,a

def run():
    counts={"switch":0,"r1":0,"adjacent":0,"ternary":0,"first_sieve":0,"second_sieve":0,"shared_prime":0,"branch_density_30":""}
    for x in range(1,20000,2):
        y,a=direct(x);_,a2=direct(y);Q=F(2**a,4)
        V=lambda v,ad,q: q*(F(7,8)*(v+1) if ad==1 else v-1)
        assert V(y,a2,Q)<=F(7,8)*V(x,a,1)
        counts["switch"]+=1
        r,b,t,y,H,U,P,C,D=branch(x)
        assert (y>x)==(D<0)
        if y==x:assert x==1
        Fsrc=2*H-U-P
        if x>1:
            G=gcd(x-1,y-1);J=gcd(x-1,Fsrc)
            odd=lambda n:n//2**cc.valuation(n)
            assert odd(G)==odd(J);counts["shared_prime"]+=1
        if x>1 and r==1:
            assert y<x;counts["r1"]+=1
        if r>=2 and t>=2:
            small=2**(r-1)*b-1
            assert direct(branch(small)[3])[0]==y and small<x
            counts["adjacent"]+=1
        if b%3==0:
            small=2**(r+1)*(b//3)-1
            assert branch(small)[3]==y and small<x;counts["ternary"]+=1
        if r>=2 and t==1 and b%3:
            counts["first_sieve"]+=1
            s,c,u,z,*_=branch(y)
            removed=False
            if r==2 and s==1 or r==3 and s==1 and u>=2:
                assert z<x;removed=True
            elif r in (2,3) and s>=2 and u>=2:
                small=(y-1)//2
                assert small<x and direct(branch(small)[3])[0]==z
                removed=True
            if not removed:counts["second_sieve"]+=1
    for j in range(1,61):
        w=(1,1,2)*j
        x,m=cc.cylinder(w);x=x or m
        for k in range(j):
            y=branch(x)[3];assert y>x;x=y
    counts["ascending_block_words"]=60
    D=sum((F(1,2**((3**r).bit_length()-1)) for r in range(1,31)),F())
    counts["branch_density_30"]=str(D)
    counts["density_tail_bound"]=str(F(1,3**30))
    return counts
if __name__=='__main__':print(json.dumps(run(),indent=2))
