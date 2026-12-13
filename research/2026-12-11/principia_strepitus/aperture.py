"""ST23-24 in finite Fourier support on unit circles. P measured in 2*pi."""
from fractions import Fraction as Q
from itertools import product
import json


def test(amps, k, joint, boost):
    def V(x):
        a, b = x
        return (a-k if joint else a, b+k)

    def P(x):
        a, b = x
        return Q(b-a, 2)+boost if joint else Q(b)+boost

    def wrong(x):
        a, b = x
        return Q(b+a, 2) if joint else Q(a)

    norm = sum(w*w for w in amps.values())
    a = Q(sum(w*amps.get(V(x), 0) for x, w in amps.items()), norm)
    m = sum(w*w*P(x) for x, w in amps.items())/norm
    var = sum(w*w*(P(x)-m)**2 for x, w in amps.items())/norm
    comm = sum((P(V(x))-P(x))*w*amps.get(V(x), 0) for x, w in amps.items())/norm
    bad = sum((wrong(V(x))-wrong(x))*w*amps.get(V(x), 0) for x, w in amps.items())/norm
    assert comm == k*a and bad == 0
    assert (k*a)**2 <= 4*var*(1-a*a)
    return a, var


def run():
    count = faults = 0
    for joint in (False, True):
        for k in (1, -2, 16, 16**10):
            for z in product(range(-2, 3), repeat=3):
                if not any(z):
                    continue
                A = {(-i*k if joint else 0, i*k): z[i] for i in range(3)}
                val = test(A, k, joint, 0)
                assert val == test(A, k, joint, 1729)
                count += 1
                faults += int(val[0] != 0)
    assert 0 < faults < count
    return dict(fourier_packets=count, wrong_commutator_detected=faults,
                null_contrasts=count-faults, mean_shifts=count)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
