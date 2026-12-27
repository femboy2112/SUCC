"""Rational enclosure of the actual four-node PAT defect in SCG-01.

Use a rectangle antiderivative with explicit log and exponential remainders.
No rising-polynomial coefficients, floating arithmetic or special functions.
"""
from fractions import Fraction as Q
from math import comb, factorial, isqrt
from typing import NamedTuple

_UNIT = 1 << 256
_TERMS = 48


def _down(q):
    return Q(q * _UNIT // 1, _UNIT)


class _Disk(NamedTuple):
    real: Q
    imag: Q
    radius: Q

    def plus(self, other):
        return _Disk(self.real + other.real, self.imag + other.imag,
                     self.radius + other.radius)

    def times(self, x, y=0):
        """Multiply by the exact complex scalar x+i*y."""
        return _Disk(x*self.real - y*self.imag, y*self.real + x*self.imag,
                     (abs(x) + abs(y))*self.radius)

    def norm(self):
        square = self.real**2 + self.imag**2
        below = Q(isqrt(square * _UNIT**2 // 1), _UNIT)
        return max(Q(0), below-self.radius), below+Q(1, _UNIT)+self.radius


def _corner(y, frequency):
    """Enclose (1+y)^(-1-i*frequency) for a nonnegative rational y."""
    if not 0 <= y <= Q(1, 8):
        raise ValueError("log expansion outside the tested domain")
    if not y or not frequency:
        return _Disk(1/(1+y), Q(0), Q(0))
    log_sum = sum((-1)**(j-1) * y**j / j for j in range(1, _TERMS+1))
    t = _down(frequency * log_sum)
    angle_error = (abs(frequency) * y**(_TERMS+1) / (_TERMS+1)
                   + abs(t - frequency*log_sum))
    # Horner evaluation of the truncated exponential at -i*t.
    re, im = Q(1), Q(0)
    for j in range(_TERMS, 0, -1):
        re, im = 1+t*im/j, -t*re/j
    error = angle_error + abs(t)**(_TERMS+1)/factorial(_TERMS+1)
    # Round each coordinate down. Round the radius up by at most one
    # unit, then include two more units for the coordinate errors.
    return _Disk(_down(re), _down(im), _down(error) + Q(3, _UNIT)).times(1/(1+y))


def _rectangles(k, g):
    for j in range(g):
        for d, w in ((3, 2), (4, 1), (5, 1)):
            yield 8*j, d, 8*k, w*16**(g-1-j)


def _moment(rectangles, mass, i):
    # Multinomial moments of independent uniforms inside each rectangle.
    total = Q(0)
    for origin, a, b, weight in rectangles:
        for p in range(i+1):
            for j in range(i-p+1):
                l = i-p-j
                term = comb(i, p)*comb(i-p, j)*origin**p*a**j*b**l
                total += weight*a*b*Q(term, (j+1)*(l+1))
    return total/mass


def rectangle_moment(k, g, order):
    """Exact native moments for the four-row estimate."""
    if (any(type(v) is not int or v <= 0 for v in (k, g))
            or type(order) is not int or not 0 <= order <= 3):
        raise ValueError("expected positive k,g and order in 0..3")
    rectangles = list(_rectangles(k, g))
    mass = sum(a*b*w for _, a, b, w in rectangles)
    return _moment(rectangles, mass, order)


def _integral(rectangles, mass, z, frequency):
    # Combine equal corners before evaluating them.
    coefficients = {}
    for u, a, b, w in rectangles:
        for loc, sign in ((u, 1), (u+a, -1), (u+b, -1), (u+a+b, 1)):
            coefficients[loc] = coefficients.get(loc, 0) + sign*w
    total = _Disk(Q(0), Q(0), Q(0))
    for loc, coeff in coefficients.items():
        if coeff:
            total = total.plus(_corner(z*loc, frequency).times(coeff))
    # (-1-i*w)(-2-i*w) = (2-w^2) + 3*i*w
    a, b = 2-frequency**2, 3*frequency
    den = (a*a + b*b) * mass * z*z
    return total.times(a/den, -b/den)


def _newton(values, nodes):
    """Return the first entry of each column of the difference table."""
    out = [values[0]]
    for d in range(1, len(nodes)):
        values = [values[j+1].plus(values[j].times(-1)).times(1/(nodes[j+d]-nodes[j]))
                  for j in range(len(values)-1)]
        out.append(values[0])
    return out


def defect_interval(k, g, scale, indices, frequencies):
    """Enclose the maximum absolute row sum of PAT-I for explicit nodes.

    This diagnostic has no power to certify a band or a schedule by itself.
    In particular the contraction gate must still be checked separately.
    """
    indices, frequencies = tuple(indices), tuple(frequencies)
    if (any(type(v) is not int or v <= 0 for v in (k, g, scale))
            or len(indices) != 4 or any(type(n) is not int or n < 0 for n in indices)
            or len(set(indices)) != 4 or len(frequencies) != 4
            or any(type(v) not in (int, Q) for v in frequencies)
            or len(set(frequencies)) != 4):
        raise ValueError("expected four distinct times and exact rational frequencies")
    z = [Q(1, 8*n+1) for n in indices]
    omega = [Q(v) for v in frequencies]
    rectangles = list(_rectangles(k, g))
    mass = sum(a*b*w for _, a, b, w in rectangles)
    rows = [_newton([_integral(rectangles, mass, t, w) for w in omega], omega)
            for t in z]
    columns = [_newton(col, z) for col in zip(*rows)]
    low = high = Q(0)
    for i in range(4):
        left = (-1)**i * factorial(i) / (_moment(rectangles, mass, i)*scale**i)
        lo = hi = Q(0)
        for j in range(4):
            entry = columns[j][i].times(left)
            for _ in range(j):
                entry = entry.times(0, -scale)
            if i == j:
                entry = entry.plus(_Disk(Q(-1), Q(0), Q(0)))
            a, b = entry.norm()
            lo += a
            hi += b
        low, high = max(low, lo), max(high, hi)
    return low, high
