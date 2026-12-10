"""Exact finite checks of the affine seed reflection and moving-tube certificates."""
import json
from fractions import Fraction as F
from functools import lru_cache
from math import comb, isqrt, lcm


@lru_cache(None)
def injection(n):
    return F(4, 8*n-7) - F(2, 8*n-4) - F(1, 8*n-3) - F(1, 8*n-2)


def floor(x):
    return x.numerator // x.denominator


def distance(x):
    return abs(x - (floor(x+F(1, 2))))


def bit_depth(x):
    return (x & -x).bit_length() - 1


def ceil_log16_ratio(a, b):
    """Least nonnegative j with b*16^j >= a."""
    j = 0
    while b < a:
        j += 1
        b *= 16
    return j


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n)+1))


def finite_tail(n, j):
    value = F(0)
    for i in range(j, 0, -1):
        value = (injection(n+i) + value) / 16
    return value


def bounded_controls():
    horizon = 56
    tail = [finite_tail(n, horizon-n) for n in range(horizon+1)]
    t0 = tail[0]
    seed = F(3, 29)
    paths = []
    for s in (seed, -2*t0-seed, -seed, -t0):
        path = [s]
        for n in range(1, horizon+1):
            path.append(16*path[-1]+injection(n))
        paths.append(path)
    base, reflected, ordinary, locked = paths
    for n in range(horizon+1):
        assert base[n]+reflected[n] == -2*tail[n]
        assert locked[n] == -tail[n]
        assert base[n]-ordinary[n] == 2*16**n*seed
        if n:
            assert (base[n]-injection(n))/16 == base[n-1]
    wrong = sum(a+b != -2*c for a,b,c in zip(base, ordinary, tail))
    signed = 0
    for n in range(horizon-3):
        l = n+3
        residual = ((base[l]-base[n])+(reflected[l]-reflected[n]))%1
        assert residual == (2*(tail[n]-tail[l]))%1
        signed += 1
    assert wrong == horizon+1
    return {"exact_terminal_clocks": horizon+1, "lag_reflection_checks": signed,
            "ordinary_sign_mismatches": wrong}


def digit_and_signature_controls():
    def cut(x, n):
        tail = finite_tail(n, 15)
        upper = tail + F(1, 15*16**15)
        seam = floor(x + tail)
        digit = floor(16*(x+tail-seam))
        assert floor(x+upper) == seam
        assert floor(16*(x+upper-seam)) == digit
        return seam, digit

    # The second rational seed deliberately exercises a carry across zero.
    source_digits = []
    seam_effects = []
    for seed in (F(0), F(9, 11)):
        x = seed
        seam, digit = cut(x, 0)
        past = 0
        wrong = 0
        for n in range(1, 97):
            update = 16*x + injection(n)
            carry = floor(update)
            x = update % 1
            next_seam, next_digit = cut(x, n)
            assert digit == carry + next_seam - 16*seam
            wrong += digit != carry
            recorded = 16*past + digit
            assert (recorded % 16, recorded // 16) == (digit, past)
            if seed == 0:
                source_digits.append(digit)
            past, seam, digit = recorded, next_seam, next_digit
        seam_effects.append(wrong)
    assert seam_effects[1] > 0
    # Periodize a measured finite word solely as a finite two-sided control.
    def left(word):
        return word[1:] + word[:1]
    def right(word):
        return word[-1:] + word[:-1]
    def reverse(word):
        return word[::-1]
    def complement(word):
        return [15-a for a in word]
    word = source_digits[:17]
    for _ in range(len(word)):
        assert reverse(left(word)) == right(reverse(word))
        assert complement(left(word)) == left(complement(word))
        assert reverse(left(word)) != left(reverse(word))
        word = left(word)

    # Compare exact rational even differences of the two forced trajectories.
    states = [F(0)]
    for n in range(1, 56):
        states.append(16*states[-1]+injection(n))
    shifted = [x+16**n*F(2**13, 7) for n,x in enumerate(states)]
    buckets = [0, 0, 0]
    for n in range(5):
        for m in range(1, 16):
            terms = [(-1)**(m-i)*comb(m,i) for i in range(m+1)]
            raw = sum(c*states[n+2*i] for i,c in enumerate(terms))
            changed = sum(c*shifted[n+2*i] for i,c in enumerate(terms))
            sm = 3*m-1-m.bit_count()
            C = 4*n+13
            assert raw.denominator % 2 and bit_depth(raw.numerator) == sm
            assert changed-raw == 16**n * 255**m * F(2**13, 7)
            if sm < C:
                assert bit_depth(changed.numerator) == sm
                buckets[0] += 1
            elif sm == C:
                assert not changed or bit_depth(changed.numerator) > C
                buckets[1] += 1
            else:
                assert bit_depth(changed.numerator) == C
                buckets[2] += 1
    assert all(buckets)
    return {"certified_source_digits":len(source_digits),
            "past_branch_recoveries":192, "carry_seam_changes":seam_effects,
            "two_sided_word_rotations":len(word), "state_signature_below_equal_above":buckets}


def shell(B):
    W = B.bit_length()
    tau_d = B**3 * W
    H = [1]
    state = [F(0)]
    for n in range(1, 2*B):
        H.append(lcm(H[-1], 3, 2*n-1))
        state.append((16*state[-1]+injection(n))%1)
    M = H[B]
    assert M % 15 == 0
    J = ceil_log16_ratio(2*M, 1)
    t = finite_tail(B, J)
    grid_shift = floor(-M*(state[B]+t)+F(1,2))
    depth = 43
    A = (1 << depth) * ((grid_shift * pow(pow(16,B,M)*(1<<depth),-1,M)) % M)
    assert A and bit_depth(A) >= depth and (pow(16,B,M)*A-grid_shift) % M == 0
    effective = (A*pow(16,B,M)) % M
    assert distance(state[B]+t+F(effective,M)) <= F(1,2*M)
    malformed = (-A*pow(16,B,M)) % M
    assert distance(state[B]+t+F(malformed,M)) > F(1,M)
    # Only the phase modulo H_B is required after the entering clock.
    raw_nums, shadow_nums = [], []
    previous_raw = previous_shadow = None
    for n in range(B,2*B):
        modulus = H[n]
        phase = state[n]
        other = (phase+F(effective,M))%1
        k = floor(modulus*phase)
        kk = floor(modulus*other)
        assert phase-F(k,modulus) == other-F(kk,modulus)
        assert (kk-k-(modulus//M)*effective) % modulus == 0
        if previous_raw is not None:
            scale = 16*(modulus//H[n-1])
            assert (kk-scale*previous_shadow) % modulus == (k-scale*previous_raw) % modulus
        previous_raw, previous_shadow = k, kk
        raw_nums.append(k)
        shadow_nums.append(kk)
        effective = (16*effective) % M
    # Compute the far mask and sums in one exact integer denominator.
    common = H[-1]
    def all_stats(nums):
        v = [k*(common//H[n]) for n,k in enumerate(nums,B)]
        block = [0]
        for n in range(B+1,2*B):
            block.append(block[-1]+int(prime(2*n-1)))
        K = 1
        while (K+1)**5 <= B:
            K += 1
        signed = count = tracked = possible = 0
        tau = F(1,tau_d)
        for i in range(B):
            for j in range(i+1,B):
                delta = (v[j]-v[i]) % common
                gap = min(delta,common-delta)
                if j <= L:
                    possible += 1
                    g = (injection(B+i+1)-injection(B+j+1))/15
                    tracked += int(distance(F(delta,common)-g) <= (j-i)*tau)
                if block[j]-block[i] > K:
                    count += 2
                    signed += 2*(max(16*common-256*gap,0)-common)
        return tracked, possible, count, F(signed,common*B**2)
    L = 0
    while (16**(L+1))*64*tau_d <= M:
        L += 1
    assert L+1 < B
    auth, possible, total_far, energy = all_stats(raw_nums)
    shadow, _, _, shadow_energy = all_stats(shadow_nums)
    assert shadow == possible == (L+1)*L//2
    Lstar = 1 + ceil_log16_ratio(M,tau_d)
    assert Lstar-L <= 4
    a = state[B]-F(raw_nums[0],M)
    center = floor(-M*(a+t)+F(1,2))
    assert F(1,10*B**4)+F(1,M) <= F(1,2*tau_d)
    assert distance(M*(a+t)) <= F(1,2)
    def gate(k):
        return (k-center) % (M//15) == 0
    # Independently inspect exactly the 15 congruence survivors plus shifted
    # adversarial neighbours. Verify each actual first-Lstar run pays the gate.
    candidates = [(center+j*(M//15)+d)%M for j in range(15) for d in (-1,0,1)]
    attempts = actual_runs = 0
    for k0 in candidates+[raw_nums[0],shadow_nums[0]]:
        shift = (k0-raw_nums[0]) % M
        tracking = True
        prev = None
        for u in range(Lstar+1):
            hh = H[B+u]
            v = F(floor(hh*((state[B+u]+F(shift,M))%1)),hh)
            if prev is not None:
                g = (injection(B+u)-injection(B+u+1))/15
                if distance(v-prev-g) > F(1,tau_d):
                    tracking = False
                    break
            prev = v
            shift = 16*shift % M
        assert not tracking or (gate(k0) and distance(M*(a+t)) <= F(1,6))
        actual_runs += int(tracking)
        attempts += 1
    assert sum(gate(k) for k in candidates) == 15
    return {"B":B,"precision_extra_bits":depth,"H_bits":M.bit_length(),
            "controlled_ticks":L+1, "tube_pairs_unordered":shadow,
            "genuine_hits_on_these_pairs":auth, "far_pairs_ordered":total_far,
            "genuine_far_signed_floor_milli":floor(1000*energy),
            "shadow_far_signed_floor_milli":floor(1000*shadow_energy),
            "gate_horizon":Lstar,"gate_checks":attempts,"gate_actual_runs":actual_runs,
            "genuine_entering_numerator_passes_gate":gate(raw_nums[0]),
            "phase_fraction_excludes_all_candidates":distance(M*(a+t))>F(1,6),
            "true_unnormalized_deficit_ge_B_over_four":15*total_far-energy*B**2 >= F(B,4)}


if __name__ == "__main__":
    positive = shell(86)
    assert positive["gate_actual_runs"] >= 15
    print(json.dumps({"reflection": bounded_controls(),
                      "digit_and_signature_controls": digit_and_signature_controls(),
                      "shells": [shell(B) for B in (48,96,192,384)],
                      "gate_positive_control_found_by_scan": positive}, indent=2))
