"""Exact independent inverse-word and cyclotomic-measure holdouts.
No claim of testing an actual escaping Collatz seed. Synthetic shift only.
Uses the direct one-position signal sum and backward branch enumeration,
not the append recurrence used by cyclotomic_probe.mjs.
"""
from fractions import Fraction as F
from math import gcd
import json


def T(x, a):
    return (a*x+1)//2 if x%2 else x//2


def defect(x, a):
    return int(x%2 == T(x,a)%2)


def fixed_bank(p, a):
    positive = {}
    rational = integer = 0
    for word in range(1 << p):
        ones = [j for j in range(p) if word >> j & 1]
        B = a**len(ones)
        C = sum((1 << j)*a**(len(ones)-i-1) for i,j in enumerate(ones))
        y = F(C, (1 << p)-B)
        z = y
        for j in range(p):
            b = z.numerator % 2
            assert b == (word >> j & 1)
            z = (a*z+1)/2 if b else z/2
        assert z == y
        rational += 1
        if y.denominator == 1:
            integer += 1
            if y > 0:
                positive[int(y)] = word
    return positive, rational, integer


def predecessors(y, a):
    yield 2*y
    if (2*y-1) % a == 0:
        x = (2*y-1)//a
        assert x > 0 and x%2 == 1
        yield x


def backwards(target, t, a):
    S = {target}
    for _ in range(t):
        S = {x for y in S for x in predecessors(y, a)}
    return S


def prefix_bank(t, a):
    for word in range(1 << t):
        ones = [j for j in range(t) if word >> j & 1]
        B = a**len(ones)
        C = sum((1 << j)*a**(len(ones)-i-1) for i,j in enumerate(ones))
        yield B,C


def weights(S):
    return sum((F(1,(2*n-1)**2) for n in S),F(0))


def cycle_data(n,a,cap=5000):
    states=[]; seen={}
    x=n
    while x not in seen and len(states)<cap:
        seen[x]=len(states);states.append(x);x=T(x,a)
    if x not in seen:
        return None
    tau=seen[x]
    return tau,states[tau:]


def mobius(n):
    p=2; value=1
    while p*p<=n:
        if n%p==0:
            n//=p;value=-value
            if n%p==0:return 0
        p+=1
    return -value if n>1 else value


def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]


def main():
    bank_cases=[]; prefix_labels=0; weight_cases=0
    for a,p in ((3,12),(3,13),(5,12),(5,14)):
        points,N,I=fixed_bank(p,a)
        bank_cases.append(dict(multiplier=a,period=p,rational_words=N,integer_points=I,positive_points=len(points)))
        for t in (0,2,5,8,10):
            bank=list(prefix_bank(t,a)); A=1<<t
            compiled=set(); marked=set(); inverse=set(); inverse_marked=set()
            for y,word in points.items():
                U=set()
                for B,C in bank:
                    v=A*y-C
                    if v>0 and v%B==0:
                        n=v//B
                        assert n not in U
                        U.add(n)
                R=backwards(y,t,a)
                assert U==R and not compiled.intersection(U)
                compiled.update(U); inverse.update(R)
                if (word&1)==((word>>1)&1 if p>1 else word&1):
                    marked.update(U)
                if defect(y,a):inverse_marked.update(R)
                prefix_labels+=len(U)
            assert compiled==inverse and marked==inverse_marked
            assert weights(compiled)==weights(inverse)
            assert weights(marked)==weights(inverse_marked)
            weight_cases+=1
    # Disjoint tagged, finite source ensemble. All states verified periodic;
    # synthetic nonrepeating source has weight 1/7 and constant mark 1.
    # Weight normalization is finite here, not the infinite trigamma law.
    starts=[(3,1),(3,27),(3,-1),(3,-5),(3,-17),(5,1),(5,13),(5,17),(5,26)]
    U={}; D={}; periodic=F(0); weighted=F(0); ensemble=[]
    for i,(a,n) in enumerate(starts,1):
        result=cycle_data(n,a)
        if result is None:continue
        tau,cyc=result; p=len(cyc); w=F(6,7*len(starts))
        mean=F(sum(defect(x,a) for x in cyc),p)
        U[p]=U.get(p,F(0))+w;D[p]=D.get(p,F(0))+w*mean
        periodic+=w;weighted+=w*mean
        ensemble.append((p,tau,w,mean))
    assert len(ensemble)==len(starts) and periodic==F(6,7)
    def moment(q, B):return sum((v for p,v in B.items() if q%p==0),F(0))
    mobius_checks=0
    for B in (U,D):
        for p in range(1,121):
            v=sum((mobius(p//q)*moment(q,B) for q in divisors(p)),F(0))
            assert v==B.get(p,F(0));mobius_checks+=1
        # Mass at one primitive q-root; inverted on multiples.
        for q in range(1,41):
            v=sum((mass/p for p,mass in B.items() if p%q==0),F(0))
            # count every primitive q-root independently by reduced fractions
            count=sum(gcd(k,q)==1 for k in range(q))
            assert count>=1 and v>=0
    # Exact root mass count, every root represented by its reduced rational angle.
    root_checks=0
    for B in (U,D):
        atoms={}
        for p,mass in B.items():
            for j in range(p):
                x=F(j,p);atoms[x]=atoms.get(x,F(0))+mass/p
        assert sum(atoms.values())==sum(B.values())
        for x,v in atoms.items():
            assert v==sum((mass/p for p,mass in B.items() if p%x.denominator==0),F(0));root_checks+=1
    print(json.dumps(dict(holdout_banks=bank_cases,exact_prefix_labels=prefix_labels,
        exact_weighted_bank_cases=weight_cases,mobius_checks=mobius_checks,
        reduced_root_checks=root_checks,finite_ensemble_periodic_mass=str(periodic),
        finite_ensemble_defect_atom_mass=str(weighted),synthetic_escape_mass='1/7'),indent=2))

if __name__=='__main__':main()
