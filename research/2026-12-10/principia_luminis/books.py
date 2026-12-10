"""A different source route and exact causal prediction certificates."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from math import factorial
from pathlib import Path
import json

counts = Counter()


def check(key, value):
    if not value:
        raise AssertionError(key)
    counts[key] += 1


def atan_bounds(d, scale):
    """Alternating arctan, integer enclosure in units of 1/scale."""
    sign, power, i, lo, hi = 1, d, 0, 0, 0
    while True:
        v = scale//(power*(2*i+1))
        if v == 0:
            return lo+(sign < 0)*(-1), hi+(sign > 0), i
        lo += v if sign > 0 else -v-1
        hi += v+1 if sign > 0 else -v
        power *= d*d
        sign = -sign
        i += 1


def independent(limit):
    scale = 16**(limit+15)
    a, b, s = atan_bounds(5, scale)
    c, d, t = atan_bounds(239, scale)
    low, high = 15*(16*a-4*d), 15*(16*b-4*c)
    D = scale*16
    records, unproved = [], []
    M, f = 4096, 0
    for n in range(1, limit+1):
        D //= 16
        m = (low+D//2)//D
        check("Machin nearest integer agrees at both endpoints", (high+D//2)//D == m)
        if (low-m*D+D//2)*(8*n+1)*(8*n+2) <= 15*D:
            unproved.append(n)
        # Pair the two even lanes before the modular inversions.
        inc = (60*pow(8*n-7, -1, M)-15*pow(8*n-3, -1, M)
               -15*(3*n-1)*pow((2*n-1)*(4*n-1), -1, M))
        f = (16*f+inc) % M
        records.append((f, (f-m) % M))
    check("all true integers are on the safe side of the seam", not unproved)
    return records, [s, t], (high-low).bit_length()


def likelihood(values, M):
    out = Fraction(1)
    for x in values:
        out *= factorial(x)
    return out * factorial(M-1)/factorial(sum(values)+M-1)


def bits(q):
    """Adjacent integer bounds, with equality at the lower end permitted."""
    b = q.numerator.bit_length()-q.denominator.bit_length()
    if q < Fraction(2)**b:
        b -= 1
    check("exact bit interval", Fraction(2)**b <= q < Fraction(2)**(b+1))
    return [b, b+1]


def replay(records, M, lock=False):
    marg = Counter()
    total = Counter()
    cells = [Counter() for _ in range(M)]
    l0, l1, out, activate = Fraction(1), Fraction(1), [], M*M//256
    prior = Fraction(1)
    for n, (f, w) in enumerate(records, 1):
        i, j = f % M, (f if lock else w) % M
        if n == activate:
            prior = l1/l0
        l0 *= Fraction(marg[j]+1, n-1+M)
        l1 *= Fraction(cells[i][j]+1, total[i]+M)
        total[i] += 1
        marg[j] += 1
        cells[i][j] += 1
        if n in (256, 513, 1021, 4093, 8191, len(records)):
            check("blind prequential vs factorial", l0 == likelihood(marg.values(), M))
            oracle = Fraction(1)
            for row in cells:
                oracle *= likelihood(row.values(), M)
            check("clock prequential vs factorial", l1 == oracle)
            out.append(dict(n=n, all_bits=bits(l1/l0), active_bits=bits(l1/l0/prior)))
    return out


def run():
    fixture = json.loads(Path(__file__).with_name("receipt.json").read_text())
    records, terms, width = independent(12289)
    digest = sha256(json.dumps(records[:fixture["last"]]).encode()).hexdigest()
    check("Machin and split-lane digest vs rational recurrence",
          digest == fixture["digest_of_f_w_mod4096"])
    check("nonempty held out suffix", len(records) > fixture["last"])
    rows = {}
    for M in (16, 256):
        rows[str(M)] = {kind: replay(records, M, kind == "lock")
                        for kind in ["selected", "lock"]}
    return dict(scope="Log2 of likelihood ratios in half-open integer bounds, no energy inference",
                checks=counts, digest=digest, terms_5_239=terms, last=len(records),
                width_bits_at_16_to_last_plus_16=width, scores=rows)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
