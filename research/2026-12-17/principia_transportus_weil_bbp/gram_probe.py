"""Optional separate mpmath numerical check of determinant and Galois means."""
from itertools import product
from fractions import Fraction as F
from math import lcm
import json
import mpmath as mp

from certificate import tape, fresh, birth, poles

def phase(t):
    x=t%1
    return mp.exp(2j*mp.pi*x.numerator/x.denominator)

def gram(B,r,h=1,k=0,mutant=False):
    P,Q=tape(2*B-1),tape(2*B-1,"Q")
    if mutant:
        # Arbitrary wholly locked calibration (not the physical tape).
        z=[mp.mpc(1) for _ in range(B)]
    else:
        z=[phase(h*P[n]+k*Q[n]) for n in range(B,2*B)]
    # Compute, literally, the finite pair Gram operator before the determinant.
    j=mp.diag([u*mp.conj(v) for u in z for v in z])
    a=mp.eye(B*B)-r*j
    g=a.H*a
    # Diagonal determinant evaluated without logarithmic power series.
    determinant=mp.fprod(g[i,i] for i in range(B*B))
    left=-mp.log(mp.re(determinant))/(2*B*B)
    H=240
    right=mp.fsum(r**ell/ell*abs(mp.fsum(u**ell for u in z)/B)**2
                  for ell in range(1,H+1))
    trunc=r**(H+1)/((H+1)*(1-r))
    assert abs(left-right)<trunc+mp.mpf("1e-36")
    if mutant:
        assert abs(left+mp.log(1-r))<mp.mpf("1e-36")
    return {"B":B,"h":h,"k":k,"locked_control":mutant,
            "energy":mp.nstr(left,14),"residual":mp.nstr(abs(left-right),6)}

def crt_conditional(B,mixed):
    P,Q=tape(2*B-1),tape(2*B-1,"Q")
    ps=fresh(B,mixed)
    charts=("P","Q") if mixed else ("P",)
    L=lcm(*(d for n in range(1,2*B) for ch in charts for _,d in poles(n,ch)))
    pprod=1
    for p in ps: pprod*=p
    rest=L//pprod
    known={p:2 for p in ps}
    rows=[]
    for t in sorted(set(map(birth,ps))):
        new=[p for p in ps if birth(p)==t]
        end=min((birth(p) for p in ps if birth(p)>t),default=2*B)
        def crt(res):
            coords=[(1,rest)]+[(res[p],p) for p in ps]
            return sum(a*(L//m)*pow(L//m,-1,m) for a,m in coords if m>1)%L
        def block(a):
            return mp.fsum(phase(a*(P[n]-Q[n] if mixed else P[n])) for n in range(t,end))
        actual=[]
        for vals in product(*(range(1,p) for p in new)):
            a=crt(known|dict(zip(new,vals)))
            actual.append(block(a))
        lhs=mp.fsum(actual)/len(actual)
        # Zero at all the new coordinates deletes exactly their phase powers.
        # This reference CRT integer need not be a unit; it isolates the old
        # and complementary factors, and is not treated as a Galois image.
        zero=crt(known|dict.fromkeys(new,0))
        rhs=block(zero)
        for p in new: rhs*=-mp.mpf(1)/(p-1)
        residual=abs(lhs-rhs)
        assert residual<mp.mpf("1e-36")
        rows.append({"mixed":mixed,"B":B,"birth":t,"new":new,
                     "enumerated":len(actual),"residual":mp.nstr(residual,6)})
    return rows

if __name__=="__main__":
    mp.mp.dps=45
    rows=[gram(7,mp.mpf(1)/2),gram(9,mp.mpf(1)/2,1,-1),
          gram(9,mp.mpf(1)/2,2,-1),gram(7,mp.mpf(1)/2,mutant=True)]
    print(json.dumps({"status":"numerical only, exact proof in manuscript",
                      "gram":rows,
                      "conditional_means":crt_conditional(3,False)+crt_conditional(2,True)},indent=2))
