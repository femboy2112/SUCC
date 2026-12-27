"""Deterministic exact finite receipts; no inference of asymptotic source cancellation."""
from fractions import Fraction as F
from itertools import product
import json
import cofactor as C

def default(x):
    if isinstance(x,F):return [x.numerator,x.denominator]
    raise TypeError(type(x))

def receipt():
    primes=(5,7,11,13,17); L,S=C.coset(primes)
    samples=[(0,(y,),b,(F(s*(-1)**sum(b)),F())) for y in range(2)
             for b in product(range(2),repeat=3) for s in (1,1,1,-1)]
    pair=[(0,(y,),b,(F((-1)**(b[0]+b[1]+y)),0)) for y in range(2) for b in product(range(2),repeat=3)]
    B=2**200; exponents={p:C.val(C.int_power_floor(p,B,1,1),p) for p in primes[:4]}
    return dict(
        orbit=[C.orbit_certificate(p,a,L,S[p]) for p in primes for a in range(1,S[p]+3)],
        stride=C.derivative_certificate(B,exponents),
        shallow=[C.shallow_certificate(p,k) for p,k in ((2,3),(3,1),(5,1),(7,1))],
        triple=C.contrast(samples,2),pair=C.contrast(pair,2),
        unbalanced=C.contrast([(0,(),(0,0,0),(F(1),F()))],2),
        actual=[C.literal_probe(B,aux,2,4) for B,aux in ((16,()),(32,(7,)),(64,(7,17)))],
        foreign=[C.periodic_restart(96,q) for q in (12,24)])
if __name__=="__main__":
    print(json.dumps(receipt(),default=default,sort_keys=True,indent=2))
