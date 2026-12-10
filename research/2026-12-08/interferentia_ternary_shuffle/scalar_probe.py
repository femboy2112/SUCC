from fractions import Fraction as F
from collections import Counter
from probe import b2, frac
import json

# Replay a small exact subset of the genuine #758 convergents.
lanes=((1,4),(4,-2),(5,-1),(6,-1))
paths=[(F(1),1+F(15*j,8),F(0),F(15)) for j,w in lanes]
Y=[F(0)]
for k in range(1,42):
    Y.append(16**k*sum(w*h/d for (_,w),(_,d,_,h) in zip(lanes,paths))/120)
    paths=[(d,((17*k+1+F(15*j,8))*d-16*k*dp)/(k+1),h,((17*k+1+F(15*j,8))*h-16*k*hp)/(k+1)) for (j,w),(dp,d,hp,h) in zip(lanes,paths)]
I=[Y[k+1]-16*Y[k] for k in range(41)]
X=[15*Y[k]+I[k] for k in range(41)]
scalar=recurrence=transport=0
for k in range(40):
    assert X[k+1]-16*X[k]==I[k+1]-I[k];recurrence+=1
    assert 5*(48*Y[k]+I[k])+11*I[k]==16*X[k]
    assert 5*(48*Y[k]+3*I[k])+11*I[k]==16*X[k]+10*I[k];scalar+=2
    for r in range(1,min(4,41-k)):
        assert X[k+r]-16**r*X[k]==sum(16**(r-1-j)*(I[k+j+1]-I[k+j]) for j in range(r));transport+=1

# Independent Fourier-free periodic Bernoulli energy on two scalar laws.
def energy(a,b):
    n,m=len(a),len(b)
    return sum(b2(x-y) for x in a for y in a)/n**2+sum(b2(x-y) for x in b for y in b)/m**2-2*sum(b2(x-y) for x in a for y in b)/(n*m)
q=17
uniform=[F(k,q) for k in range(q)]
assert energy(uniform,[(x+F(10,q))%1 for x in uniform])==0
assert energy([F(0)]*q,uniform)==F(q*q-1,6*q*q)
B=17
A=[frac(16*X[k]) for k in range(B,2*B)]
C=[frac(16*X[k]+10*I[k]) for k in range(B,2*B)]
E=energy(A,C);assert E>=0
# Recompute from signed histogram, independent of three separate pair sums.
z=Counter(A);z.subtract(C)
assert E==sum(v*w*b2(x-y) for x,v in z.items() for y,w in z.items())/B**2
print(json.dumps({'scalar_path_identities':scalar,'projected_recurrences':recurrence,'multistep_transports':transport,'bernoulli_controls':3,'B':B,'signed_energy_display':float(E)},indent=2))
