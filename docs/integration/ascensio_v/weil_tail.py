"""Independent rational bounds for the RM-05 source, image and Gamma tails."""
from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("Run the exact tail guards with assertions enabled")


def log_ratio_bounds(x):
    """Bound log(x) on [1,2] by a positive atanh series."""
    assert 1 <= x <= 2
    y = (x - 1) / (x + 1)
    lower = sum((2 * y**(2*j + 1) / (2*j + 1) for j in range(16)), Q(0))
    upper = lower + 2 * y**33 / (33 * (1 - y*y))
    return lower, upper


def log_bounds(x):
    x = Q(x)
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    a, b = log_ratio_bounds(x)
    c, d = log_ratio_bounds(Q(2))
    return a + k*c, b + k*d


def atan_bounds(x):
    lo = sum(((-1)**j * x**(2*j+1) / (2*j+1) for j in range(8)), Q(0))
    return lo, lo + x**17 / 17

lone, upone = atan_bounds(Q(1,5))
lotwo, uptwo = atan_bounds(Q(1,239))
pi_low, pi_high = 16*lone - 4*uptwo, 16*upone - 4*lotwo
assert pi_low * 1100 > 3455
assert pi_high < Q(22,7)
assert log_bounds(4)[1] < Q(139,100) < log_bounds(5)[0]
assert Q(3,2) < log_bounds(5)[0]
assert log_bounds(6)[0] > Q(139,100) and log_bounds(6)[1] < Q(9,5)
_, ln2_high = log_bounds(2)
ln32_low, _ = log_bounds(32)
harmonic = sum(Q(1,k) for k in range(1,33))
# H_n-log(n)-gamma >= 1/(2(n+1)) by summing the integral deficits
# log((k+1)/k)-1/(k+1) >= 1/(2(k+1)^2).
euler_upper = harmonic - ln32_low - Q(1,66)
constant_lower = -euler_upper - Q(11,7) - 3*ln2_high - log_bounds(Q(22,7))[1]
t = Q(3455)
a0 = Q(257,2)
ladder_prefix = sum(
    (2/a) * t*t/(a*a+t*t)
    for a in (Q(4*j+1,2) for j in range(64))
)
# The summand at s >= a0 is positive decreasing, so the uncomputed
# sum in step size two dominates one half of its integral to infinity.
ladder_tail_lower = log_bounds(1 + t*t/(a0*a0))[0]/2
assert Q(71,100)**2 > Q(1,2) and Q(58,100)**2 > Q(1,3)
weight_upper = ln2_high*(Q(71,100)+Q(1,2)) + log_bounds(3)[1]*Q(58,100)
positive_rail_lower = constant_lower + ladder_prefix + ladder_tail_lower - 2*weight_upper
assert positive_rail_lower > Q(334,100) > Q(13,4)
print("gamma - 2W >", Q(334,100), "exact; approximate bound", float(positive_rail_lower))

assert sum(Q(3**j, factorial(j)) for j in range(9)) > 20
assert Q(17,2)*(6-Q(139,100)) > 39
assert Q(17,2)*6 > 3 and 2*(6-Q(139,100)) > 3
image_tail = Q(139,50) / (20**13 * Q(19,20)**2)
assert image_tail < Q(1,10**16)
print("image tail below", image_tail, "exact; approximate bound", float(image_tail))

# Uniform through L=3/2. The first omitted exponent is at least
# 38+1/4, and e^(38+1/4) > (e^3)^12 * 7 * (5/4).
assert sum(Q(2**j, factorial(j)) for j in range(6)) > 7
assert Q(17,2) * (6-Q(3,2)) == 38+Q(1,4)
extended_image = 3 / (20**12 * 7 * Q(5,4) * Q(19,20)**2)
assert extended_image < Q(1,10**16)
print("image tail through full length 3/2 below", extended_image)
