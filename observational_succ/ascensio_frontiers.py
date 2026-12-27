"""Selected orbit certificates. See docs/ascensio/FRONTIERS.md for proofs."""

from fractions import Fraction as Q
from math import comb, lcm


def _inverse_costs() -> list[int]:
    """Minimum binary cost of five odd ancestors starting on a ternary unit.

    Index by the actual output residue mod 3**6. A sentinel 21 means no
    such ancestor. At each depth d the total cost, if finite, is <= 4*d.
    """
    cost = [21, 0, 0]
    for d in range(1, 6):
        previous = cost
        cost = [min([21] + [
            a + previous[((y*(1 << a)-1)//3) % len(previous)]
            for a in range(1, 4*d+1) if (y*(1 << a)-1) % 3 == 0
        ]) for y in range(3*len(previous))]
    return cost


def _histogram(p: int, low: bool, floor_bits: int) -> int:
    """Packed counts by charge in fortieths over one half-shell.

    Pack nonnegative coefficients by cost. No count exceeds 2**(p-1),
    so width p suffices, even when merging adjacent Pascal rows.
    """
    bins = 304  # ceil(40*(3/2)**5)
    mask = (1 << (p*bins)) - 1
    powers = [3**k for k in range(p+1)]
    # Index k stores the cost histogram of words with k odd positions.
    row = [0, 1]
    first = 1
    for j in range(2, p+1):
        top = ((4374 if low else 5832) << (p-j)) + 1
        while first <= j and top*powers[first] <= 1 << floor_bits:
            first += 1
        if first > j:
            return 0
        row.append(0)
        gap = p-j
        pay = gap in (0, 14, 28, 42, 56)
        for k in range(j, first-1, -1):
            if not pay:
                row[k] += row[k-1]
            elif row[k] or row[k-1]:
                # Cost for the current target and (in low slots) its predecessor.
                base = (40 << j) * (5 if not gap else 1)
                den = 80*powers[k]
                even = min(bins, base*(3 if low else 2)//den)
                odd = min(bins, base*(5 if low else 2)//den)
                row[k] = ((row[k] << (even*p)) + (row[k-1] << (odd*p))) & mask
        # Only the last forbidden weight can feed the next legal row.
        row[first-1] = 0
    return sum(row[first:])


def _rates(low: bool, scale: int, costs: list[int]) -> list[int]:
    """Residual cost by charge, scaled by 40*2**20*scale."""
    start = 2916 if low else 4374
    # Two ternary periods. Pair the largest inverse factors with smallest slots.
    weights = {}
    for i in range(1458):
        cost = costs[i % 729]
        if cost <= 20:
            weights[cost] = weights.get(cost, 0) + scale//(start+i)
    return [sum(w*max(0, (40*243 << (20-cost)) - (j << 20))
                for cost, w in weights.items()) for j in range(304)]


def _terminal_counts():
    """For 200 <= p < 900 count words not paid in full by the last shift."""
    k = next(i for i in range(1, 201) if 243*3**i > 4 << 200)
    count = sum(comb(199, i-1) for i in range(k, 201))
    yield count
    for p in range(201, 900):
        # Threshold k either stays or rises by one. Count the boundary
        # parity words that gain or lose one available extension.
        if 243*3**k <= 4 << p:
            count = 2*count - comb(p-2, k-1)
            k += 1
        else:
            count = 2*count + comb(p-2, k-2)
        yield count


def _tail() -> Q:
    """Dyadic mass above 2**900 via the SA-7 shortcut split."""
    def geo(q):
        return q**180 / (1-q)
    r = Q(1, 32)
    return 5*geo(Q(3125, 3456)) + 6*geo(Q(27, 32)) + 5*geo(r)*(180+r/(1-r))


def reciprocal_cap(floor_bits: int = 70) -> Q:
    """Upper bound on the sum of reciprocals of distinct consecutive odd states."""
    if type(floor_bits) is not int or not 70 <= floor_bits <= 100:
        raise ValueError("certificate covers integer floor exponents 70 through 100")
    scale = lcm(*range(2916, 5832))
    costs = sorted(_inverse_costs())
    rates = [_rates(low, scale, costs) for low in (False, True)]
    # Accumulate in a common integer denominator, doubling it at each depth.
    total = 0
    for p in range(floor_bits-12, 200):
        total *= 2
        field = (1 << p)-1
        for low in (False, True):
            hist = _histogram(p, low, floor_bits)
            total += sum(w*((hist >> (p*j)) & field) for j, w in enumerate(rates[low]))
    for count in _terminal_counts():
        total = 2*total + count*(rates[0][0]+rates[1][0])
    mass = Q(total, (40*scale) << (20+899))
    x = 1 << floor_bits
    correction = (1+Q(1, x))**900
    price = Q(9, 40)*correction**2
    rhs = Q(905, x) + correction*(mass+Q(243, 32)*_tail()) + price/x
    return rhs / (1-price*(2-Q(2*x, 3*x+1)))


def binary_deck_lags(bits: int) -> tuple[int, ...]:
    """First complete block, ordered by time starting at zero.

    Exact finite projection of the original recurrence. Output residues are
    displacements mod 2**bits. They do not authorize a real deck action.
    """
    from .bbp_natural_carrier import exact_forcing

    if type(bits) is not int or bits < 1:
        raise ValueError("positive integer precision required")
    modulus = 1 << bits
    residues = [0]
    for n in range(1, modulus):
        r = exact_forcing(n)
        step = r.numerator * pow(r.denominator, -1, modulus)
        residues.append((16*residues[-1] + step) % modulus)
    inverse = {u: n for n, u in enumerate(residues)}
    if len(inverse) != modulus:
        raise ArithmeticError("lost a source address")
    return tuple((inverse[(u+1) % modulus] - n) % modulus
                 for n, u in enumerate(residues))


def lag_profile(bits: int) -> dict[int, int]:
    """Map preimage count to number of attained lags with that count."""
    from collections import Counter

    if type(bits) is not int or bits < 1:
        raise ValueError("positive integer precision required")
    result = Counter()
    j = 0
    while 2*j+2 < bits:
        values = 1 << max(0, bits-2*j-5)
        result[(1 << (bits-j-1)) // values] += values
        j += 1
    result[1 << (bits-j)] += 1  # final ball around the critical address
    return dict(result)


def lag_coverage_cap(bits: int, size: int) -> int:
    """Sharp maximum over all dictionaries of up to size lag residues."""
    if type(size) is not int or size < 0:
        raise ValueError("nonnegative dictionary size required")
    total = 0
    for count, values in sorted(lag_profile(bits).items(), reverse=True):
        take = min(values, size)
        total += count*take
        size -= take
    return total


def deck_block_error(bits: int) -> Q:
    """Exact first-cover cost for the forced binary permutation of times 1..2**bits.

    Retain the complete unwrapped source before taking any projection. The
    block size grows exponentially. This is a finite test, with no assertion
    that the resulting errors tend to zero.
    """
    from .ascensio_observers import talisman_turn
    from .bbp_natural_carrier import orbit_prefix
    from .duck_bbp_fourier import circle_distance

    if type(bits) is not int or bits < 4:
        raise ValueError("the real first cover requires at least four binary bits")
    lags = binary_deck_lags(bits)
    size = len(lags)
    lifted = orbit_prefix(size+1)[1:]
    carry = tuple(talisman_turn(s.rational, 16) for s in lifted)
    # The lag table starts at time 0. The test block starts at time 1.
    return sum(circle_distance(x, carry[(i+lags[(i+1) % size]) % size])
               for i, x in enumerate(carry)) / size
