"""Exact checks at the reflected grade and on the original four-lane innovations."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "opposed_green_reflection"))
from address_reciprocal import kick, valuation
from diagonal_drift import convergents


def quarter_grid(weights):
    # A quarter-grid Fourier magnitude is rational at every integer frequency.
    a, b, c, d = weights
    magnitudes = [sum(weights)**2, (a-c)**2+(b-d)**2, (a+c-b-d)**2,
                  (a-c)**2+(b-d)**2]
    assert sum(magnitudes)/4 == sum(w*w for w in weights)
    bernoulli = sum(u*v*(F(1,6)-F((j-i)%4,4)*(1-F((j-i)%4,4)))
                    for i,u in enumerate(weights) for j,v in enumerate(weights))
    count = 512
    partial = sum(magnitudes[h%4]/(h*h) for h in range(1,count+1))
    tail = max(magnitudes)/count
    pi_lo, pi_hi = F(333,106), F(355,113)
    assert partial <= pi_lo**2*bernoulli <= pi_hi**2*bernoulli <= partial+tail
    return {"energy_over_pi_squared": str(bernoulli),
            "pole_residue": str(sum(magnitudes)/4)}


def dilation_and_changed_source():
    clocks = (1,2,4,8)
    last = 81*max(clocks)+1
    values = convergents(last)
    innovations = {k: 16**(k+1)*(values[k+1]-values[k])
                   for d in (1,16,81) for k in (d*j for j in clocks)}
    rows = []
    for k in clocks:
        for d, multiplier in ((16,8),(81,27)):
            delta = innovations[d*k]-multiplier*innovations[k]
            predicted = valuation(innovations[k])+valuation(multiplier)
            assert valuation(delta) == predicted
            rows.append([k,d,int(delta*10**6),predicted])

    # Substitute odd denominators while retaining the original low binary bits.
    # Exact lower endpoint for alpha = pi/16, error < 16**(-depth).
    last_fixture = 12
    depth = 4*(last_fixture+1)
    lower = sum(kick(t)/16**t for t in range(1,depth+1))
    height = 6
    fake, observed = {}, {}
    for k in range(1,last_fixture+2):
        scale = 16**k
        observed[k] = scale*values[k]
        drift_lo = scale*(lower-values[k])
        unit = 2**(height*k)
        odd = 2**((height+8)*k)+1
        correction = round((-drift_lo-observed[k])*odd/unit)*F(unit,odd)
        fake[k] = observed[k]+correction
        assert not correction or valuation(correction) >= height*k
        assert abs(fake[k]+drift_lo)+F(scale,16**depth) < F(1,2**(8*k))
    for k in range(1,last_fixture+1):
        change = (fake[k+1]-16*fake[k])-(observed[k+1]-16*observed[k])
        assert abs(change) < F(17,2**(8*k))
    return {"fields": ["order","dilation","floor_million_real_difference","binary_depth"],
            "rows": rows, "changed_source_exact_innovation_controls": last_fixture}


def main():
    fixtures = {"single": (1,0,0,0), "uniform": (1,1,1,1),
                "signed": (2,-3,1,0), "one_pair": (1,0,-1,0)}
    outputs = {}
    for name, entries in fixtures.items():
        divisor = sum(entries) or 1
        outputs[name] = quarter_grid([F(x,divisor) for x in entries])
    assert outputs["single"]["energy_over_pi_squared"] == "1/6"
    assert outputs["uniform"]["energy_over_pi_squared"] == "1/96"
    assert sorted((3*a%4,3*b%4) for a in range(4) for b in range(4)) == [
        (a,b) for a in range(4) for b in range(4)]
    print(json.dumps({"signed_reflected_grids":outputs, "source":dilation_and_changed_source()},
                     indent=2))


if __name__ == "__main__":
    main()
