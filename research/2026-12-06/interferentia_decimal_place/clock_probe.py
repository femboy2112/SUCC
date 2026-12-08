"""Literal cutoff, reversal, shell and remote-clock controls for the paired decimal clock."""
import json
from fractions import Fraction
from decimal_clock import TAPS, clock_word, dyadic, force, locate, precision, quinary, residue, shell, states


def five_depth(q):
    k = 0
    while q % 5 == 0:
        q //= 5
        k += 1
    return k


def observed_word(u, h_n, h_5n, digits):
    defect = (5*h_5n-h_n)/25
    five = 5**digits
    two = 2**digits
    # Lift from the 5-side here, unlike decimal_clock.clock_word.
    q, v = residue(defect, five), residue(u, two)
    return q + five*((v-q)*pow(five, -1, two) % two)


def increment_at(n, digits):
    """Compute a single defect increment from six literal blocks, including deep poles."""
    terms = []
    for j, weight in TAPS:
        terms.append((-weight, -n, 8*n+j))
        for h in range(5):
            terms.append((5*weight, -(5*n+h), 40*n+8*h+j))
    depth = max(five_depth(a) for _, _, a in terms)
    scale = 5**depth
    modulus = scale*25*5**digits
    value = 0
    for weight, octave, a in terms:
        v = 5**five_depth(a)
        value += weight*(scale//v)*pow(16, octave, modulus)*pow(a//v, -1, modulus)
    value %= modulus
    assert value % (scale*25) == 0
    return value//(scale*25)


def run():
    end = 621
    real = list(states(5*end))
    H = [u / 16**max(n-1, 0) for n,u in enumerate(real)]
    checks = 0
    for n in range(1, end+1):
        k = five_depth(real[n].denominator)
        assert shell(k)[0] <= n < shell(k)[1]
        for b in (2,10):
            length = precision(k, b)
            word = (residue(real[n], 2**length) if b == 2
                    else observed_word(real[n], H[n], H[5*n], length))
            assert locate(k, word, b) == n
            checks += 1
        # The causal, delayed 5-coordinate uses a stored H_m and at most four increments.
        m, r = divmod(n, 5)
        checkpoint = H[n] - sum(force(i)/16**(i-1) for i in range(5*m+1, n+1))
        delayed = 5*(5*checkpoint-H[m])/25-r
        assert residue(delayed, 625) == (5*quinary(m, 4)-r) % 625
    grid_checks = 0
    for depth in (0,1,2):
        step = 10**depth
        seen = set()
        for a in range(step):
            old = clock_word(a, depth+1)
            for j in range(10):
                n = a+j*step
                w = clock_word(n, depth+1)
                assert w == (old-j*step) % (10*step)
                seen.add(w)
                grid_checks += 1
        assert len(seen) == 10*step
    remote = []
    for n,d in ((2**80+43,8), (10**35+73,10), ((5**128-1)//8,16), (5**250,19)):
        # Independent forward-difference test, including a denominator with 128 lost digits.
        v = (quinary(n+1,d)-quinary(n,d)) % 5**d
        assert v == increment_at(n,d)
        remote.append([n.bit_length(),d,v])
    # A genuine long-horizon decode from a raw dyadic state residue and the 5-adic scale.
    n = 2**256+43
    k = 0
    while 5**(k+1) <= 8*n:
        k += 1
    a = precision(k,2)
    assert locate(k, dyadic(n,a),2) == n
    # One too few digits cannot distinguish these literal clocks even on the selected orbit.
    collisions = 0
    for k in range(1,11):
        lo,hi = shell(k)
        for b in (2,10):
            t = precision(k,b)
            j = lo+b**(t-1)
            assert lo < j < hi
            f = dyadic if b == 2 else clock_word
            assert f(lo,t-1)==f(j,t-1)
            collisions += 1
    assert clock_word(1,4)==3489
    assert (clock_word(2,2)-clock_word(1,2)) % 100 != (clock_word(3,2)-clock_word(2,2)) % 100
    at_43 = clock_word(43, 2)
    scaled_fraction = 10**20 * (real[43] % 1)
    digits = scaled_fraction.numerator // scaled_fraction.denominator
    assert (shell(3), dyadic(43, 2), quinary(43, 2), at_43, digits) == (
        (16, 79), 3, 22, 47, 62184554797087509191)
    return dict(literal_shell_decodes=checks, causal_delayed_checks=end,
                digit_lift_checks=grid_checks, one_fewer_digit_collisions=collisions,
                source_modular_increment_holdouts=remote,
                remote_binary_clock_bits=n.bit_length(), source_word_at_1_mod_10000=3489,
                clock_43=dict(word_mod_100=at_43, real_fraction_first_20=str(digits)))


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
