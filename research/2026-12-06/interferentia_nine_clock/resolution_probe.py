"""Resolve the actual normalized unit predicate on exact mantissa cylinders.

All residue decisions are integer computations. Decimal masses are diagnostics;
the exact interval mass for address i is log((i+1)/i)/log(p). Uses Python 3.
"""
import argparse
import gc
import hashlib
import json
from functools import cache
from math import comb, fsum, log, log1p

TAPS = (4, 0, 0, -2, -1, -1, 0, 0)


@cache
def power_sums(count, length):
    """S[j] = sum(t**j for t in range(count)), by telescoping powers."""
    sums = []
    for j in range(length):
        lower = sum(comb(j+1, i) * sums[i] for i in range(j))
        sums.append((count**(j+1) - lower) // (j+1))
    return sums


class UnitPrefix:
    """Sums of c(a)/(a+72p*t) in powers of t or in binomial(t,j)."""
    def __init__(self, p, depth, differences):
        self.differences = differences
        self.depth = depth
        self.modulus = p**depth
        self.period = 72*p
        step = p**(depth - 1)
        # c(step*l) repeats every 72 modulo p^depth, since 16^9=1 mod p.
        taps = []
        for l in range(1, 73):
            a = step*l
            taps.append(TAPS[(a-1) % 8] * pow(16, -((a-1)//8), self.modulus))
        self.columns = []
        for a in range(1, self.period + 1):
            if a % p and taps[(a-1) % 72]:
                inv = pow(a, -1, self.modulus)
                term = taps[(a-1) % 72] * inv % self.modulus
                ratio = -self.period * inv
                col = []
                for j in range(depth):
                    term_before = term
                    if differences:
                        # Delta^(j+1)(1/a) / Delta^j(1/a), step 72p.
                        term = (-self.period * (j+1) * term *
                                pow(a+(j+1)*self.period, -1, self.modulus)) % self.modulus
                    else:
                        term = term * ratio % self.modulus
                    old = self.columns[-1][j] if self.columns else 0
                    col.append((old + term_before) % self.modulus)
                self.columns.append(col)
            else:
                self.columns.append(self.columns[-1] if self.columns else [0]*depth)

    @cache
    def get(self, upper):
        blocks, rest = divmod(upper, self.period)
        if self.differences:
            # Newton interpolation sums via the hockey-stick identity.
            weights = binomial_row(blocks, self.depth)
            full = sum(a*b for a, b in zip(self.columns[-1], weights[1:]))
            tail = sum(a*b for a, b in zip(self.columns[rest-1], weights)) if rest else 0
        else:
            powers = power_sums(blocks, self.depth)
            full = sum(a*b for a, b in zip(self.columns[-1], powers))
            tail = (sum(a * blocks**j for j, a in enumerate(self.columns[rest-1]))
                    if rest else 0)
        return (full + tail) % self.modulus


@cache
def binomial_row(n, length):
    row = [1]
    for j in range(length):
        row.append(row[-1] * (n-j) // (j+1))
    return row


def direct_prefix(p, depth, upper):
    step = p**(depth-1)
    modulus = p**depth
    return sum(TAPS[(step*l-1) % 8] * pow(16, -((step*l-1)//8), modulus)
               * pow(l, -1, modulus) for l in range(1, upper+1) if l % p) % modulus


def resolve(p, differences):
    unresolved = list(range(1, p))
    prefixes = {}
    accepted = []
    history = []
    evaluated = 0
    for depth, expected_dark in enumerate(DARK_COUNTS[p], 1):
        last_dark = unresolved
        if depth > 1:
            unresolved = [p*i+j for i in unresolved for j in range(p)]
        prefixes[depth] = UnitPrefix(p, depth, differences)
        if depth <= 3:
            for endpoint in (1, p+11, 72*p+11):
                assert prefixes[depth].get(endpoint) == direct_prefix(p, depth, endpoint)
        # Check a distant endpoint difference directly at every precision.
        base = 72*p*(p**(2*depth+3) + 1)
        for offset in (1, 4, p):
            a = base + offset
            address = p**(depth-1)*a
            expected = (TAPS[(address-1) % 8] * pow(16, -((address-1)//8), p**depth)
                        * pow(a, -1, p**depth)) if a % p else 0
            prefix = prefixes[depth]
            assert (prefix.get(a) - prefix.get(a-1) - expected) % p**depth == 0
        hit, dark = [], []
        evaluated += len(unresolved)
        for i in unresolved:
            total = sum(p**r * prefixes[depth-r].get(i // p**(depth-r-1))
                        for r in range(depth)) % p**depth
            if total == 0:
                dark.append(i)
            elif total == 4 * p**(depth-1):
                hit.append(i)
        assert len(dark) == expected_dark and len(hit) == HIT_COUNTS[p][depth-1]
        accepted.extend((depth, i) for i in hit)
        history.append(dark)
        unresolved = dark
    assert not unresolved
    # A literal state at the earliest clock in the first deepest parent.
    k = depth-1
    n = (p*last_dark[0] + 7) // 8
    assert p**k <= 8*n < p**(k+1) and (8*n)//p == last_dark[0]
    z = sum(p**r * prefixes[depth-r].get((8*n) // p**(depth-r-1))
            for r in range(depth)) % p**depth
    assert z and z % p**k == 0
    witness = dict(n=n, max_address_valuation=k, state_valuation=0,
                   state_unit=(z // p**k) * pow(16, n-1, p) % p)
    # Release large prefix tables before a second arithmetic pass.
    UnitPrefix.get.cache_clear()
    power_sums.cache_clear()
    binomial_row.cache_clear()
    return accepted, history, last_dark, evaluated, witness


DARK_COUNTS = {
    37: [3,4,3,4,3,5,13,20,18,27,18,20,22,20,18,27,27,37,28,30,22,23,
         27,30,35,45,52,61,55,53,60,43,36,33,27,26,21,15,12,17,10,6,
         6,6,8,7,10,14,14,14,13,10,12,12,5,6,1,3,1,2,0],
    73: [3,0],
}
HIT_COUNTS = {
    37: [3,0,7,4,1,0,10,12,28,17,24,14,19,31,22,13,37,10,43,21,41,20,
         17,26,31,35,50,46,73,44,54,59,46,35,14,21,22,25,11,6,27,13,
         10,10,3,8,7,6,8,16,31,10,15,16,10,6,8,0,2,0,0],
    73: [3,2],
}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true',
                        help='replay all decisions with Newton finite differences')
    parser.add_argument('--cells', action='store_true',
                        help='emit [depth,numerator] of every accepted cylinder')
    args = parser.parse_args()
    output = {}
    for prime in (73, 37):
        accepted, history, last_dark, evaluated, witness = resolve(prime, False)
        if args.verify:
            gc.collect()
            assert (accepted, history, last_dark, evaluated, witness) == resolve(prime, True)
        fingerprint = hashlib.sha256(json.dumps([accepted, history], separators=(',', ':'))
                                     .encode('ascii')).hexdigest()
        assert fingerprint == {
            37: '4a4b800b83b0f9125aa5ae7b7776e4cbb06213be7e21a67b33da34f444b232a1',
            73: 'b5c31002fe2dad54d24a1790eba86ff162789fb5ec180aef30b587632bf23194',
        }[prime]
        report = dict(first_resolved_depth=len(history), hit_cylinders=len(accepted),
                      evaluated_cylinders=evaluated, witness=witness,
                      last_unresolved=last_dark, sha256_cells_and_unresolved=fingerprint,
                      mass_float=fsum(log1p(1/i)/log(prime) for _, i in accepted))
        if args.cells:
            report['cells'] = accepted
        output[prime] = report
    output['arithmetic_passes'] = 2 if args.verify else 1
    print(json.dumps(output, separators=(',', ':')))
