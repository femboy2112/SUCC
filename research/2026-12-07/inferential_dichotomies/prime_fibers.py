"""Exact source checks and certified conditional phase energies on finite BBP shells."""
import argparse
import json
from collections import Counter, defaultdict, deque
from fractions import Fraction
from functools import cache
from math import factorial, gcd, isqrt, log2, prod

TAPS = ((1, 4), (4, -2), (5, -1), (6, -1))
SMALL = (5, 37, 73)
GRID, SCALE = 512, 1 << 20


def prime_sieve(bound):
    flags = bytearray([1]) * (bound + 1)
    flags[:2] = b"\0\0"
    for j in range(2, isqrt(bound) + 1):
        if flags[j]:
            flags[j*j::j] = bytes(1 + (bound - j*j)//j)
    return [p for p in range(2, bound + 1) if flags[p]]


def depth(n, q):
    power, exponent = 1, 0
    while power*q <= n:
        power *= q
        exponent += 1
    return exponent


def order_16(p):
    x, order = 16 % p, 1
    while x != 1:
        x = x*16 % p
        order += 1
    return order


def select_prime(B, primes):
    for p in primes:
        if 5*B <= p <= 6*B and p % 16 == 9 and gcd(p-1, 3*5*37*73) == 1:
            order = order_16(p)
            if order**3 > p:
                return p, order
    raise ValueError("shell has no admissible prime")


@cache
def character_center(k):
    # At each midpoint reduce the angle to [-pi,pi] before Taylor evaluation.
    turns = Fraction(2*k + 1, 2*GRID)
    if turns > Fraction(1, 2):
        turns -= 1
    angle = 2*Fraction(355, 113)*turns
    cos = sum((-1)**j*angle**(2*j)/factorial(2*j) for j in range(11))
    sin = sum((-1)**j*angle**(2*j+1)/factorial(2*j+1) for j in range(11))
    return round(SCALE*cos), round(SCALE*sin)


def fine_character(numerator, denominator):
    fine_grid = GRID*1024
    index = fine_grid*numerator//denominator
    cos, sin = character_center(index//1024)
    sub = 2*(index%1024) + 1 - 1024
    # Midpoint offset in radians is pi*sub/fine_grid. Use a tangent correction.
    delta = Fraction(355*sub,113*fine_grid)
    return cos-round(sin*delta), sin+round(cos*delta)


def energy_interval(cells, size):
    # Vector error < 1/25000: coarse trig and both integer roundings < 4e-6,
    # final angular bin error < pi/(512*1024), Taylor correction < (pi/512)^2/2.
    error = Fraction(1,25000)
    k = sum(Fraction(a*a+b*b, count*SCALE*SCALE) for count,a,b in cells.values())/size
    radius = error*(2+error)
    low = max(0, (k-radius)*1000000//1)
    high = min(1000000, -((-(k+radius)*1000000)//1))
    return [low, high]


def source_windows(B, high, lag, digits, envelope):
    recent = deque(maxlen=lag+1)
    u, which = 0, 0
    for n in range(1, high+1):
        force = sum(w*(envelope//(8*(n-1)+t)) for t,w in TAPS)
        u = (16*u + force) % envelope
        if n < B:
            continue
        ks = tuple(depth(8*n,q) for q in SMALL)
        assert all(k >= ell for k,ell in zip(ks,digits))
        if n > B:
            marked = ks != recent[-1][2]
            for q,k,ell in zip(SMALL,ks,digits):
                step = q**(k-ell+1)
                marked |= (8*n)//step != (8*(n-1))//step
            which += int(marked)
        recent.append((u,which,ks))
        if len(recent) == lag+1:
            yield n-lag, recent[0][0], u-recent[0][0], recent[0][1], which, ks


def run_shell(B, digits, address=9, lag=16):
    high = 2*B+lag-1
    primes = prime_sieve(8*high)
    p, order = select_prime(B, primes)
    assert gcd(order, address*prod(SMALL)) <= 2
    envelope = prod(q**depth(8*high,q) for q in primes)
    max_k = [depth(8*high,q) for q in SMALL]
    moduli = [q**ell for q,ell in zip(SMALL,digits)]
    unit_inverses = [pow(envelope//q**k, -1, mod) for q,k,mod in zip(SMALL,max_k,moduli)]
    p_inverse = pow(envelope//p, -1, p)
    first = (p+7)//8
    factors = (1, pow(16,lag,p)-1)
    cells_y, cells_x = defaultdict(lambda:[0,0,0]), defaultdict(lambda:[0,0,0])
    records, bad = {}, 0
    histograms = {k: Counter() for k in (1,2,3)}
    wrong_age = 0
    for n,u,delta,start_plateau,end_plateau,ks in source_windows(B, high, lag, digits, envelope):
        prime_digit = 4*pow(16,n-first,p) % p
        for value, factor in zip((u,delta),factors):
            assert (value*p_inverse) % p == (prime_digit*factor) % p
        wrong_age += int(prime_digit != 4*pow(16,n-first+1,p) % p)
        labels = []
        for q,mk,k,inv,mod in zip(SMALL,max_k,ks,unit_inverses,moduli):
            shift = q**(mk-k)
            assert delta % shift == 0
            labels.append((delta//shift)*inv % mod)
        if start_plateau != end_plateau:
            key = ("cut", n)
            bad += 1
        else:
            key = (start_plateau, n%address, *labels)
            if key in records:
                previous, physical_step = records[key]
                recurrence_step = n-previous
                if physical_step:
                    assert physical_step == recurrence_step
                assert gcd(recurrence_step, order) <= 2
                records[key] = (n, recurrence_step)
            else:
                records[key] = (n, 0)
        # Since p divides the envelope exactly once, subtraction here is integer exact.
        comp = (u - prime_digit*(envelope//p)) % envelope
        for length, hist in histograms.items():
            bins = 16**length
            prime_bin = bins*prime_digit//p
            comp_bin = bins*comp//envelope
            real_bin = bins*u//envelope
            carry = (real_bin-prime_bin-comp_bin)%bins
            assert carry in (0,1)
            hist[(key, prime_bin, comp_bin, real_bin)] += 1
        for cell,num,den in ((cells_y[key],comp,envelope),(cells_x[key],prime_digit,p)):
            a,b = fine_character(num,den)
            cell[0] += 1
            cell[1] += a
            cell[2] += b
    assert wrong_age == B
    balances = {}
    for length, hist in histograms.items():
        def entropy(*indices):
            projected = Counter()
            for row, count in hist.items():
                projected[tuple(row[i] for i in indices)] += count
            return sum(count/B*log2(B/count) for count in projected.values())
        # Index order: observation, prime bin, complementary bin, raw real bin.
        anchor = entropy(0,1)-entropy(0)
        shared = entropy(0,1)+entropy(0,2)-entropy(0)-entropy(0,1,2)
        returned = entropy(3)+entropy(0,2)-entropy(0,2,3)
        defect = entropy(3)-anchor+shared-returned
        assert abs(defect) <= 1+1e-9
        balances[length] = dict(prime_conditional_bits=round(anchor,6),
                                shared_bits=round(shared,6), recovered_bits=round(returned,6),
                                raw_entropy_bits=round(entropy(3),6),
                                signed_carry_difference_bits=round(defect,6))
    return dict(shell=B, prime=p, order=order, local_depths=digits, total_starts=B,
                address_step=address, plateaus=1+end_plateau, discarded_starts=bad,
                entropy_diagnostics=balances, cells=len(cells_y), multi_visit_cells=sum(v[0]>1 for v in cells_y.values()),
                diagonal_mass=str(Fraction(len(cells_y),B)),
                prime_energy_millionths=energy_interval(cells_x,B),
                complement_energy_millionths=energy_interval(cells_y,B),
                exact_primary_checks=2*B, wrong_age_rejections=wrong_age)


if __name__ == "__main__":
    fixtures = [(257,(2,1,1)), (1009,(2,1,1)), (4093,(2,1,1)),
                (4093,(3,1,1)), (8191,(2,1,1))]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--holdouts", action="store_true", help="run the two larger prespecified shell tests")
    if parser.parse_args().holdouts:
        fixtures = [(16381,(2,1,1)), (32749,(2,1,1))]
    print(json.dumps([run_shell(B,ell) for B,ell in fixtures], indent=2))
