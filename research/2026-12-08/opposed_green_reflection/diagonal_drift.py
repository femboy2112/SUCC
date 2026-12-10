"""Rational enclosures on the original diagonal using independent three-term fractions."""
import json
from fractions import Fraction as F
from math import gamma

from address_reciprocal import LANES, kick, readout, valuation


def convergents(count):
    paths = [(F(1), F(1) + F(15*j, 8), F(0), F(15)) for j, _ in LANES]
    values = [F(0)]
    for k in range(1, count+1):
        values.append(sum(w*h/d for (_, w), (_, d, _, h) in zip(LANES, paths))/120)
        for i, (j, _) in enumerate(LANES):
            dp, d, hp, h = paths[i]
            a = 17*k + 1 + F(15*j, 8)
            paths[i] = (d, (a*d-16*k*dp)/(k+1), h, (a*h-16*k*hp)/(k+1))
    return values


def approximate_constant():
    p = 15/16
    c = gamma(1/8)**2 * p**(7/4)/30
    d = -13*c/192 - gamma(5/8)**2*p**(3/4)/120
    return c, d


def main():
    orders = (32, 64, 128, 256, 512)
    last = max(orders) + 1
    precision = last + 10
    # For these indices 0<T_precision<1, so adding 16^-precision is a strict upper bound.
    lower = sum(kick(t)/16**t for t in range(1, precision+1))
    pos = convergents(last)
    assert all(pos[k] == readout(0,k) for k in range(1,11))
    c, d = approximate_constant()
    rows = []
    for k in range(1,last):
        impulse = 16**(k+1) * (pos[k+1]-pos[k])
        assert impulse > 0 and valuation(impulse) == 12*k - 2*k.bit_count() + 3
        if k in orders:
            scale = 16**k
            drift = scale*(lower-pos[k])
            error = F(scale,16**precision)
            a = int(10**6*drift)
            assert a == int(10**6*(drift+error))
            step = 16**(k+1)*(lower-pos[k+1])-drift
            micro_step = int(10**6*step)
            assert micro_step == int(10**6*(step+15*error)) and step>0
            rows.append({
                "order": k, "certified_floor_million_drift": a,
                "certified_floor_million_drift_step": micro_step,
                "rational_innovation_binary_depth": valuation(impulse),
                "approx_asymptotic_remainder_times_sqrt_k": round(
                    (float(drift) - c*k**0.75 + float(lower)/4 - d*k**-0.25)*k**0.5, 6),
            })
    print(json.dumps({"consecutive_valuations_checked": last-1,
                      "independent_moment_matches": 10,
                      "archimedean_checks": rows}, indent=2))


if __name__ == "__main__":
    main()
