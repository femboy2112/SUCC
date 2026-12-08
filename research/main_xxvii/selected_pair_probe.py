"""Exact calibration for docs/principia/SELECTED_PAIR_ESTIMATE.md; run with Python 3."""

from fractions import Fraction as F
from math import isqrt, lcm


def force(n):
    return F(4, 8*n-7) - F(2, 8*n-4) - F(1, 8*n-3) - F(1, 8*n-2)


def circle_distance(value):
    residue = value % 1
    return min(residue, 1 - residue)


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def floor_log16_ratio(numerator, denominator):
    exponent = 0
    while 16 * denominator <= numerator:
        denominator *= 16
        exponent += 1
    return exponent


def replay(last):
    raw = [F(0)]
    history = [1]
    forces = [F(0)]
    for n in range(1, last + 1):
        forces.append(force(n))
        raw.append((16 * raw[-1] + forces[n]) % 1)
        history.append(lcm(history[-1], 3, 2*n - 1))
    return raw, history, forces


def cofactor(x, denominator):
    return F((x * denominator).__floor__(), denominator)


def shell(B, raw, history, forces):
    W = B.bit_length()
    assert history[B] >= max(1024, 4*W) * B**3
    assert W <= B
    D = history[2*B-1]
    phase, block = {}, {}
    birth = 0
    neighbors = 0
    while (neighbors+1)**5 <= B:
        neighbors += 1
    for n in range(B, 2*B):
        if n > B and prime(2*n-1):
            birth += 1
        block[n] = birth
        phase[n] = int(D * cofactor(raw[n], history[n]))
    far = core = annulus = curve = all_core = all_outer = 0
    center_weights = dict.fromkeys(phase, 0)
    far_lag_sum = far_defect_numerator = 0
    for h in range(1, B):
        delta = F(h, B**3)
        spacing = floor_log16_ratio(B**3, h)
        radius = W * delta
        lo, hi = delta / (2*W), (W+1)*delta
        window = 1 + floor_log16_ratio(hi.denominator, 2*hi.numerator)
        visits = 1 + floor_log16_ratio(hi.numerator * lo.denominator,
                                       hi.denominator * lo.numerator)
        last_core = None
        outer_starts = []
        for n in range(B, 2*B-h):
            m = n+h
            gap = (phase[m]-phase[n]) % D
            r = min(gap, D-gap)
            selected = block[m] - block[n] > neighbors
            far += selected
            if selected:
                center_weights[n] += 1
                center_weights[m] -= 1
                far_lag_sum += h
                far_defect_numerator += min(16*D, 256*r)
            if 1024 * r * B**3 <= D*h:
                assert last_core is None or n - last_core > spacing
                last_core = n
                all_core += 1
                core += selected
            if r * B**3 > D*W*h:
                continue
            center = (forces[n+1] - forces[m+1]) / 15
            assert F(1, 256) * delta <= center <= delta / 4
            if circle_distance(F(gap, D) - center) <= delta / W:
                curve += selected
            else:
                outer_starts.append(n)
                annulus += selected
        all_outer += len(outer_starts)
        # Every interval of 'window' consecutive clocks contains at most 'visits'
        # exceptions, even when the first hit is away from the interval endpoint.
        for i in range(len(outer_starts) - visits):
            assert outer_starts[i+visits] - outer_starts[i] >= window
    # Group g by its two endpoints. Double the one-orientation sums.
    center_sum = 2 * sum(w * forces[n+1] for n, w in center_weights.items()) / 15
    assert sum(center_weights.values()) == 0
    grid_error = F(2*far, history[B])
    curvature_error = F(2*far_lag_sum, 10*B**4)
    locked_lower = 256 * (center_sum - curvature_error - grid_error)
    locked_upper = 256 * (center_sum + grid_error)
    actual_defect = F(2*far_defect_numerator, D)
    assert 0 < locked_lower < locked_upper < actual_defect
    print(f"B={B} unordered_far={far} far_core={core} far_outer={annulus} "
          f"far_curve={curve} all_core={all_core} all_outer={all_outer}")
    print(f"B={B} actual_defect_floor={actual_defect.__floor__()} "
          f"locked_defect_millionths=[{(10**6*locked_lower).__floor__()},"
          f"{(10**6*locked_upper).__ceil__()}]")


def adversarial_controls(B, raw, history, forces):
    n, h = B + 1, B // 3
    m = n+h
    delta = F(h, B**3)
    W = B.bit_length()
    spacing = floor_log16_ratio(B**3, h)

    # The shift in the seed gives a chosen signed RAW gap at this one pair.
    # Project both clocks subsequently from their shifted raw states.
    def shifted_gaps(target):
        seed_shift = (target - (raw[m]-raw[n])) / (16**m - 16**n)
        for s in range(spacing+1):
            left = (raw[n+s] + 16**(n+s)*seed_shift) % 1
            right = (raw[m+s] + 16**(m+s)*seed_shift) % 1
            yield cofactor(right, history[m+s]) - cofactor(left, history[n+s])

    core, *successors = shifted_gaps(F(0))
    assert circle_distance(core) <= delta/1024
    assert successors and all(circle_distance(v) > delta/1024 for v in successors)
    outer = next(shifted_gaps(W*delta/2))
    center = (forces[n+1] - forces[m+1]) / 15
    assert circle_distance(outer) <= W*delta
    assert circle_distance(outer-center) > delta/W

    # A rational enclosure of the true tail gap validates the locked-seed
    # control. The unused positive tail is bounded by the whole earlier tail.
    length = 12
    lower = sum((forces[n+j]-forces[m+j]) / 16**j for j in range(1, length+1))
    upper = lower + forces[n+length+1] / (15 * 16**length)
    assert center - delta/(10*B) <= lower <= upper <= center + delta/(10*B)
    quantization = F(1, history[B])
    assert lower - quantization > delta / 1024
    assert center - delta/W <= lower - quantization
    assert upper + quantization <= center + delta/W
    assert upper + quantization <= W*delta
    print(f"B={B} engineered_core_hits=1 excluded_successors={len(successors)} "
          "engineered_outer_hits=1 locked_curve_certificates=1")


def main():
    shells = (83, 137, 211)
    raw, history, forces = replay(2*max(shells))
    for B in shells:
        shell(B, raw, history, forces)
        adversarial_controls(B, raw, history, forces)


if __name__ == "__main__":
    main()
