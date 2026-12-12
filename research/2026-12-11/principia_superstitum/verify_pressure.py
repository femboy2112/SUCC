from fractions import Fraction
from math import comb
import json

M=128
cap=[(3**m).bit_length()-1 for m in range(M+1)]
# Fluctuation recurrence only: no prefix dynamic programming.
def weights(s):
    q=[Fraction(1)]
    for m in range(1,M+1):
        q.append(sum((Fraction(comb(k-1,m-1),2**(s*k)) for k in range(m,cap[m]+1)),Fraction(0)))
    z=[Fraction(1)]
    for m in range(1,M+1):
        z.append(sum((q[j]*z[m-j] for j in range(1,m+1)),Fraction(0))/m)
    return z
z0=weights(0);z1=weights(1)
assert z0[21]==39993895 and z0[60]==4327322846731848749589802
assert all(v.denominator==1 for v in z0)
for m in range(1,9):
    Q=1<<(cap[m]+1)
    count=0
    for x in range(1,Q,2):
        n=x;K=0
        for j in range(1,m+1):
            n=3*n+1;a=(n&-n).bit_length()-1;n>>=a;K+=a
            if (1<<K)>3**j: break
        else: count+=1
    assert Fraction(count, Q//2)==z1[m]
print(json.dumps({'depth':M,'method':'Fraction fluctuation recurrence; separate odd-residue replay at m=1..8','counts':{str(m):str(z0[m]) for m in [21,32,60,64,128]},'haar':{str(m):str(z1[m]) for m in [8,16,32,64,128]},'assertions_passed':11},indent=2))
