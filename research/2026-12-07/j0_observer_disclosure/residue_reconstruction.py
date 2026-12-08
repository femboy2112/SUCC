"""Exact trials for BBP divisor reconstruction and the two readings at 43."""
from fractions import Fraction
from itertools import product
from math import gcd
import json


def multiply(z, w):
    a, b = z
    c, d = w
    return a*c - b*d, a*d + b*c


def power(z, exponent, modulus=None):
    result = (1, 0)
    if exponent < 0:
        norm = z[0]**2 + z[1]**2
        inverse_norm = Fraction(1, norm) if modulus is None else pow(norm, -1, modulus)
        z = (z[0]*inverse_norm, -z[1]*inverse_norm)
        exponent = -exponent
    while exponent:
        if exponent % 2:
            result = multiply(result, z)
        z = multiply(z, z)
        if modulus:
            result = tuple(entry % modulus for entry in result)
            z = tuple(entry % modulus for entry in z)
        exponent //= 2
    return result


def trial(s, q):
    u = q - s
    norm = q*q + u*u
    return (Fraction(2*q*q-s*s, norm),
            (Fraction(q*q-u*u, norm), Fraction(-2*q*u, norm)))


def vp_rational(value, p):
    def order(x):
        count = 0
        while x % p == 0:
            count += 1
            x //= p
        return count
    return order(value.numerator) - order(value.denominator)


def gaussian_order(z, a, b):
    """Order of a rational Gaussian number at a+bi, with prime norm."""
    p = a*a+b*b
    x, y = z
    denominator = x.denominator * y.denominator
    x, y = int(x*denominator), int(y*denominator)
    count = -vp_rational(Fraction(denominator), p)
    while True:
        u, v = multiply((x, y), (a, -b))
        if u % p or v % p:
            return count
        count += 1
        x, y = u//p, v//p


def reduce_trial(s, q, modulus):
    f, c = trial(s, q)
    def reduce(x):
        return x.numerator * pow(x.denominator, -1, modulus) % modulus
    return reduce(f), tuple(reduce(x) for x in c)


def packed(f, c, m, n, modulus):
    phase = power(c, n, modulus)
    return tuple(pow(f, m, modulus)*component % modulus for component in phase)


def sign_bit(pair, p):
    opposite = tuple(-v % p for v in pair)
    return int(pair > opposite)


def primes(bound):
    found = []
    for p in range(2, bound+1):
        if all(p % q for q in found if q*q <= p):
            found.append(p)
    return found


def run():
    taps = (4, -2, -1, -1)
    addresses = (1, 4, 5, 6)
    source_checks = prime_cases = split_checks = 0
    prime_list = primes(101)
    for q in range(2, 26):
        for s in range(1, q):
            if gcd(s,q) != 1:
                continue
            t = Fraction(s, q)
            u = q-s
            f, c = trial(s,q)
            assert multiply(c, (c[0], -c[1])) == (1, 0)
            assert f == (2-t*t)/((t-1)**2+1)
            raw = 16*sum(w*t**(j-1) for w,j in zip(taps,addresses))/(16-t**8)
            radial = -2*t/(2-t*t) - 2*(t-1)/((t-1)**2+1)
            omega = 2/((t-1)**2+1)
            assert raw == 2*radial + 2*omega
            assert raw != 2*radial - 2*omega
            source_checks += 1
            N = q*q+u*u
            M = 2*q*q-s*s
            assert gcd(M,N) == gcd(2,N)
            for p in prime_list:
                if p == 2:
                    assert vp_rational(f,2) == 0
                else:
                    if N % p == 0:
                        assert p%8 in (1,5) and M % p != 0
                    if M % p == 0:
                        assert p%8 in (1,7) and N % p != 0
                prime_cases += 1

    examples = []
    for s,q,prime in ((1,2,(2,-1)), (5,6,(6,-1)),
                      (5,7,(7,-2)), (5,8,(8,-3))):
        f,c = trial(s,q)
        for m,n in product(range(-4,5), repeat=2):
            phase = power(c,n)
            observed = tuple(f**m * entry for entry in phase)
            a,b = prime
            plus, minus = gaussian_order(observed,a,b), gaussian_order(observed,a,-b)
            assert (plus,minus) == (-m+n,-m-n)
            split_checks += 1
        examples.append({"t":str(Fraction(s,q)), "F":str(f),
                         "split_prime":prime[0]**2+prime[1]**2})
    assert vp_rational(trial(5,7)[0],73) == 1

    p = 43
    read0 = reduce_trial(5,6,p)
    read1 = reduce_trial(5,7,p)
    counts = {}
    marks = {}
    for m,n in product(range(42),range(44)):
        first = packed(*read0,m,n,p)
        bit = sign_bit(packed(*read1,m,n,p),p)
        counts[first] = counts.get(first,0)+1
        assert (first,bit) not in marks
        marks[first,bit] = (m,n)
        alias = (m+21)%42,(n+22)%44
        assert packed(*read0,*alias,p) == first
        assert sign_bit(packed(*read1,*alias,p),p) == 1-bit
    assert len(counts)==924 and set(counts.values())=={2}
    lifts = []
    for r in range(1,8):
        modulus = p**r
        L,K = 42*p**(r-1),44*p**(r-1)
        f,c = reduce_trial(5,6,modulus)
        assert pow(f,L,modulus)==1 and power(c,K,modulus)==(1,0)
        for ell in (2,3,7) + ((43,) if r>1 else ()):
            assert pow(f,L//ell,modulus) != 1
        for ell in (2,11) + ((43,) if r>1 else ()):
            assert power(c,K//ell,modulus) != (1,0)
        assert packed(f,c,L//2,K//2,modulus)==(1,0)
        assert packed(*read1,L//2,K//2,p)==(p-1,0)
        lifts.append({"precision":r,"radial_order":L,"angular_order":K})
    f,c=reduce_trial(5,6,p*p)
    assert (pow(f,42,p*p),power(c,44,p*p)) == (818,(1,43))
    assert power(trial(0,1)[1],1) == power(trial(0,1)[1],5)
    assert power(trial(1,2)[1],1) != power(trial(1,2)[1],5)
    dyadic_counts = []
    for r in range(2,9):
        modulus, period = 2**r, 2**(r-2)
        f,c = reduce_trial(1,3,modulus)
        outputs = set()
        for m,n in product(range(period), repeat=2):
            h = packed(f,c,m,n,modulus)
            assert h[0] % 4 == 1 and h[1] % 4 == 0 and h not in outputs
            outputs.add(h)
            if r > 2:
                half = period//2
                correction = packed(f,c,-(m%half),-(n%half),modulus)
                radial, angular = multiply(h,correction)
                bit_pair = ((radial-1)//(modulus//2) % 2,
                            angular//(modulus//2) % 2)
                assert bit_pair == (m//half,n//half)
        dyadic_counts.append(len(outputs))
        assert len(outputs) == period**2
    f,c = reduce_trial(1,3,2**10)
    forward = packed(f,c,3,7,2**10)
    reverse = packed(f,c,3,-7,2**10)
    assert forward[0] == reverse[0] and forward[1] != reverse[1]
    for r in range(2,8):
        fd, cd = reduce_trial(1,3,10**r)
        fb, cb = reduce_trial(1,3,2**r)
        for m,n in product((-11,1,6),(-9,2,4)):
            decimal = packed(fd,cd,m,n,10**r)
            assert tuple(a % 2**r for a in decimal) == packed(fb,cb,m,n,2**r)
    return {"source_identities_and_wrong_orientation_controls":source_checks,
            "rational_trial_prime_cases":prime_cases,
            "gaussian_split_decodings":split_checks,"rational_examples":examples,
            "mod43_base_exponent_classes":len(marks),"one_port_classes":len(counts),
            "norm_one_lift_at_43_squared":[1,43],"verified_orders":lifts,
            "dyadic_two_component_counts_r2_to_r8":dyadic_counts,
            "decimal_to_dyadic_coordinate_checks":54}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
