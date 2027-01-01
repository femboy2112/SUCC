"""Exact controls for fixed-width signed tent, fractional masks and phase transport."""
from fractions import Fraction as Q
from itertools import product
import json


def distance(x):
    return min(x % 1, (-x) % 1)


def green(x):
    t = x % 1
    return t*t - t + Q(1, 6)


def tent(radix, x):
    return radix * max(0, 1 - radix * distance(x)) - 1


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


def masked(cloud, radix, weights):
    return sum(w * tent(radix, x - y) for w, (x, y) in zip(weights, product(cloud, repeat=2))) / len(cloud)**2


def transport_control():
    points = (Q(0), Q(9, 10))
    choices = (Q(0), Q(1, 2), Q(1))
    count = 0
    for radix in (2, 3, 5, 16):
        for offsets in product((Q(-1, 40), Q(1, 40)), repeat=len(points)):
            moved = tuple(x + shift for x, shift in zip(points, offsets))
            errors = tuple(distance(x) for x in offsets)
            for weights in product(choices, repeat=len(points)**2):
                rho = 1 - sum(weights) / len(points)**2
                tau = radix**2 * sum(w * (x + y) for w, (x, y) in
                                      zip(weights, product(errors, repeat=2))) / len(points)**2
                old = masked(points, radix, weights)
                new = masked(moved, radix, weights)
                full = masked(points, radix, (Q(1),) * len(weights))
                omitted = masked(points, radix, tuple(1 - w for w in weights))
                check(-rho <= omitted <= (radix - 1) * rho, "signed omitted-term bound")
                check(abs(new + omitted - full) <= tau and abs(new - old) <= tau,
                      "weighted transport bound")
                count += 1
    return count


def main():
    kernels = 0
    for b, denominator in product(range(2, 18), range(3, 38)):
        a = Q(1, b)
        for i in range(denominator):
            x = Q(i, denominator)
            check(tent(b, x) == b*b*(green(x) - (green(x+a) + green(x-a))/2),
                  "signed tent identity")
            kernels += 1
    orbit = (Q(8, 255), Q(128, 255))
    check(tuple(16*x % 1 for x in orbit) == orbit[::-1], "illegal two-cycle")
    full = masked(orbit, 16, (Q(1),) * 4)
    odd_lag = masked(orbit, 16, (Q(0), Q(1), Q(1), Q(0)))
    check((full, odd_lag) == (7, Q(-1, 2)), "wrong chronological mask witness")
    print(json.dumps({"kernel_checks": kernels, "weighted_comparisons": transport_control(),
                      "two_cycle_full": str(full), "two_cycle_odd_lag": str(odd_lag)},
                     sort_keys=True))


if __name__ == "__main__":
    main()
