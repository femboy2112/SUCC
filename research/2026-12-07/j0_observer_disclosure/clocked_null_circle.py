"""Single-run timed differences and dyadic enclosures from real BBP pulses."""
from fractions import Fraction
from math import isqrt
import json


def numerator(k):
    return 960 * k * k + 1208 * k + 376


def read_raw(k, J, previous_gate):
    addresses = [8*k+j for j in (1, 4, 5, 6)]
    product = 1
    for address in addresses:
        product *= address
    row = sum(Fraction(c, a) for c, a in zip((4, -2, -1, -1), addresses))
    edited = row * (1-Fraction(product, 16**(10*J)))
    correction = row-edited
    n = k+8*J-5
    assert n >= previous_gate+10*J
    raw = 16**(n-k)*correction
    arbitrary_twin = Fraction(37, 73)
    readings = [(arbitrary_twin+(16**j)*raw) % 1 for j in (1, 2, 3)]
    A, C = (readings[1]-readings[0]) % 1, (readings[2]-readings[0]) % 1
    assert C == 17*A % 1
    assert A == Fraction(15*numerator(k), 65536*16**(2*J)) % 1
    return A


def replay_gate_bank(J, gates, payload):
    # Register in units of 16^(-10J), with exact radix jumps between selected output clocks.
    modulus = 16**(10*J)
    state = 0
    previous = gates[0]
    pairs = []
    for k in gates:
        state = (pow(16, k-previous, modulus)*state + payload(k)) % modulus
        n = k+8*J-5
        at_n = (pow(16, n-k, modulus)*state) % modulus
        # The common twin is irrelevant; vary it by clock to ensure signed cancellation.
        twin = (k*73+37) % modulus
        y1, y2, y3 = [(twin+pow(16, lag, modulus)*at_n) % modulus for lag in (1, 2, 3)]
        pairs.append(((y2-y1) % modulus, (y3-y1) % modulus))
        previous = k
    return pairs, modulus


def measure(J):
    B = 16**J
    schedule = isqrt(J-1)+1
    D = schedule*((12*J+schedule-1)//schedule)
    denominator = 65536*B*B
    first = ((2*B+D-1)//D)*D
    gates = range(first, 4*B+1, D)
    values = [15*numerator(k) for k in gates]
    assert values[0] < denominator and values[-1] > 2*denominator
    nodes = [0]+[v-denominator for v in values if denominator < v < 2*denominator]+[denominator]
    max_gap = max(b-a for a, b in zip(nodes, nodes[1:]))
    assert max_gap*B <= 2*D*denominator
    for k in (gates[1], gates[len(gates)//2], gates[-1]):
        read_raw(k, J, k-D)

    # All node widths have common denominator. Round ordinate heights outward to 1/Q.
    Q = 10**8
    lower = upper = 0
    for a, b in zip(nodes, nodes[1:]):
        num = 4*denominator**2*Q
        lower += (b-a)*(num//(denominator**2+b*b))
        upper += (b-a)*(-(-num//(denominator**2+a*a)))
    bot, top = Fraction(lower, Q*denominator), Fraction(upper, Q*denominator)
    height = 10**30
    angular_min = angular_max = 0
    for a, b in zip(nodes, nodes[1:]):
        h_num, h_den = (b-a)*denominator, denominator**2+a*b
        low_num = 4*height*(3*h_num*h_den**2-h_num**3)
        low_den = 3*h_den**3
        angular_min += low_num//low_den
        angular_max += -(-low_num//low_den) - (-(4*height*h_num**5)//(5*h_den**5))
    angle_low, angle_high = Fraction(angular_min, height), Fraction(angular_max, height)
    assert angle_high-angle_low <= Fraction(4, 5)*Fraction(max_gap, denominator)**4 + Fraction(3*len(nodes), height)
    assert top-bot <= Fraction(4*D, B)+Fraction(2, Q)
    # Independent rational Machin/arctangent certificate, strictly tighter than the measured bounds.
    def atan_interval(q):
        sums = [sum(Fraction((-1)**r, (2*r+1)*q**(2*r+1)) for r in range(n)) for n in (20, 21)]
        return min(sums), max(sums)
    lo5, hi5 = atan_interval(5)
    lo239, hi239 = atan_interval(239)
    assert bot < angle_low < 16*lo5-4*hi239 <= 16*hi5-4*lo239 < angle_high < top
    measured, modulus = replay_gate_bank(J, gates, numerator)
    for (a, c), v in zip(measured, values):
        assert a * denominator == (v % denominator) * modulus
        assert c == 17*a % modulus
    frozen, _ = replay_gate_bank(J, gates, lambda k: numerator(first))
    assert len(set(measured)) > 1 and len(set(frozen)) == 1
    return dict(shell=J, spacing=D, fired=len(values), calibrated_intervals=len(nodes)-1,
                projected_null_at_every_gate=all((17*a-c) % modulus == 0 for a, c in measured),
                max_gap_millionths_ceiling=-(-10**6*max_gap//denominator),
                pi_lower_millionths=bot*10**6//1, pi_upper_millionths=-((-top)*10**6//1),
                cayley_lower_in_1e18=angle_low*10**18//1,
                cayley_upper_in_1e18=-((-angle_high)*10**18//1), frozen_distinct_pairs=1)


if __name__ == '__main__':
    print(json.dumps([measure(j) for j in (4, 5)], indent=2))
