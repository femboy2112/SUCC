from fractions import Fraction as F
from itertools import combinations
from math import comb, gcd, prod
import json

D = (0, 3, 4, 5)
W = (4, -2, -1, -1)
W3 = (F(23, 6), F(-1, 3), F(-7, 2), 0)

def R(a, w=W):
    return sum((F(c, a+d) for c,d in zip(w,D)), F(0))

def C(a,j,w):
    return sum(((-1)**k * comb(j,k)*R(a+8*k,w) for k in range(j+1)),F(0))

def main():
    primes = [p for p in range(2,100) if all(p%d for d in range(2,int(p**.5)+1))]
    closures = {str(k): {"positive": [], "negative": []} for k in range(1,5)}
    inventories = 0
    for k in range(1,5):
        for s in combinations(primes,k):
            P=prod(s); deficit=1-sum(F(1,p) for p in s)
            assert deficit.denominator==P
            inventories += 1
            if abs(deficit.numerator)==1:
                closures[str(k)]["positive" if deficit>0 else "negative"].append(P)
    for v in closures.values():
        for l in v.values(): l.sort()
    assert closures=={'1':{'positive':[2],'negative':[]},'2':{'positive':[6],'negative':[]},'3':{'positive':[42],'negative':[30]},'4':{'positive':[1806],'negative':[858,1722]}}
    moments = [sum(c*d**k for c,d in zip(W,D)) for k in range(4)]
    moments3 = [sum(c*d**k for c,d in zip(W3,D)) for k in range(4)]
    assert moments == [0,-15,-59,-243] and moments3 == [0,-15,-59,-233]
    mass_checks=0
    for a in range(1,65):
        assert R(a)-R(a,W3)==F(10,prod(a+d for d in D))
        for j in range(7):
            delta=C(a,j,W)-C(a,j,W3)
            assert delta==sum(((-1)**k*comb(j,k)*F(10,prod(a+8*k+d for d in D)) for k in range(j+1)),F(0))
            assert 0<delta<C(a,j,W)
            mass_checks+=1
    # Reconstruct all four residues from a first complex reading and alternating mode.
    assert (W[0]-W[2], W[1]-W[3],sum((-1)**i*w for i,w in enumerate(W)))==(5,-1,6)
    mod12=[0]*12
    for t in range(3):
        for j,w in zip((1,4,5,6),W): mod12[(8*t+j)%12]+=w
    assert mod12==[-2,3,-1,0]*3
    def advance(u,start,end):
        for n in range(start,end):u=16*u+R(8*n-7)
        return u
    blocks=0
    for n in range(1,33):
        direct=advance(F(0),n,n+12)
        for size in (3,4):
            u=F(0)
            for t in range(n,n+12,size):u=advance(u,t,t+size)
            assert u==direct
            blocks+=1
    print(json.dumps(dict(inventories=inventories,closures=closures,source_moments=moments,mutant_moments=[int(x) for x in moments3],mass_checks=mass_checks,mod12_weight=mod12,block_checks=blocks),sort_keys=True))

if __name__=='__main__':main()
