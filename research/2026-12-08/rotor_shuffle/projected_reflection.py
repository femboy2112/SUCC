"""Finite Ramanujan/Hurwitz reflection checked on actual selected rational scalar paths."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, lcm, prod
from pathlib import Path
import json
import sys

if len(sys.argv) > 1:
    parent = Path(sys.argv[1]) / 'research/2026-12-08/opposed_green_reflection'
else:
    parent = Path(__file__).resolve().parent.parent / 'opposed_green_reflection'
sys.path.insert(0, str(parent))
from diagonal_drift import convergents


def kernel(x):
    x %= 1
    return x*x - x + F(1,6)


def divisors_mobius(primes):
    result = [(1,1)]
    for p in primes:
        result += [(d*p,-mu) for d,mu in result]
    return result


def ordinary_and_dual(primes):
    q = prod(primes)
    divs = divisors_mobius(primes)
    phi = prod(p-1 for p in primes)
    raw = -F((-1)**len(primes)*phi,12)
    dual = -F(prod(p*p-1 for p in primes),12)
    positive_over_pi2 = F(1,6)*prod(1-F(1,p*p) for p in primes)
    assert positive_over_pi2 == -2*dual/(q*q)
    if q <= 2310:
        # Evaluate both analytic continuations using the L Hurwitz polynomials.
        literal_raw = sum(kernel(F(k,q)) for k in range(1,q+1) if gcd(k,q)==1)
        literal_dual = F(0)
        for k in range(1,q+1):
            ramanujan = sum((q//d)*mu for d,mu in divs if k%(q//d)==0)
            literal_dual += ramanujan*kernel(F(k,q))
        assert -(q*literal_raw)/2 == raw
        assert -(q*literal_dual)/2 == dual
    return {"Q":q,"raw_continued":str(raw),"dual_continued":str(dual),
            "forward_trace_over_pi_squared":str(positive_over_pi2)}


def normalized_pair(charge, h, primes):
    divs = divisors_mobius(primes)
    q = lcm(prod(primes), *(x.denominator for x in charge))
    gaps = Counter()
    for x,w in charge.items():
        for y,v in charge.items():
            gaps[int(q*h*(x-y))%q] += w*v
    forward = F(0)
    reflected = F(0)
    for d,mu in divs:
        period = q//d
        for gap,weight in gaps.items():
            forward += F(mu,d*d)*weight*kernel(F(d*gap,q))
            # Unnormalized finite Fourier transform at all of its congruence lifts.
            first = (-gap)%period
            lifted = sum(kernel(F(first+j*period,q)) for j in range(d))
            reflected += F(mu,d)*weight*lifted
    assert forward == reflected and forward >= 0
    return q,forward


def main():
    bank = [2,3,5,7,11,13,17]
    calibration = [ordinary_and_dual(bank[:i]) for i in range(len(bank)+1)]
    assert calibration[2]['Q']==6 and calibration[2]['dual_continued']=='-2'
    assert all(F(v['raw_continued'])*F(w['raw_continued'])<0
               for v,w in zip(calibration,calibration[1:]))
    # Signed odd-harmonic control: h=1 and a projector containing 2.
    control = {F(0):F(1),F(1,2):F(-1)}
    for i in range(1,4):
        _,trace = normalized_pair(control,1,bank[:i])
        assert trace == 4*F(calibration[i]['forward_trace_over_pi_squared'])

    # Literal four-lane Y,I rational states of #758 -> the two paths of #761.
    approximants = convergents(12)
    y = [16**k*u for k,u in enumerate(approximants)]
    rows = []
    checks = 0
    rectangles = 0
    for size in (1,2,3,5):
        charge = Counter()
        for k in range(size,2*size):
            innovation = y[k+1]-16*y[k]
            x = 15*y[k]+innovation
            charge[(16*x)%1] += F(1,size)
            charge[(16*x+10*innovation)%1] -= F(1,size)
        assert sum(charge.values()) == 0
        for h in (1,2,5):
            last = None
            for count in range(4):
                q,energy = normalized_pair(charge,h,bank[:count])
                assert last is None or energy <= last
                last = energy
                checks += 1
            if h==1:
                rows.append({"B":size, "period_bits_at_Q30":q.bit_length(),
                             "floor_billion_trace_over_pi_squared":int(10**9*last)})
        green = {h: normalized_pair(charge,h,[])[1]
                 for h in (1,2,3,4,6,9,12,18,36)}
        for A,C in ((1,1),(2,1),(1,2),(2,2)):
            retained = sum(normalized_pair(charge,2**a*3**b,[2,3])[1]*F(1,4**a*9**b)
                           for a in range(A) for b in range(C))
            remainder = (green[2**A]/4**A + green[3**C]/9**C
                         - green[2**A*3**C]/(4**A*9**C))
            assert retained+remainder == green[1]
            assert 0 <= remainder <= (F(1,4**A)+F(1,9**C))/2
            rectangles += 1
    # Omitting either power of the finite period changes a nonzero projected trace.
    assert calibration[2]['dual_continued'] != '0'
    wrong = -2*F(calibration[2]['dual_continued'])/6
    assert wrong != F(calibration[2]['forward_trace_over_pi_squared'])
    print(json.dumps({"exhaustion":calibration, "selected_paired_checks":checks,
                      "signed_control_cutoffs":3, "exact_2_3_reconstructions":rectangles, "selected_shells":rows},indent=2))


if __name__=='__main__':
    main()
