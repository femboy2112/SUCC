"""Exact finite apertures of the marked J*0 Laurent/logarithmic chart.

Coefficient lists are in ascending degree, with degree zero explicit.
Coordinates use Q and the oriented variable x=i*t (apply orientation
separately); no floats or fitted coefficients. A finite aperture never
asserts equality of complete germs or source journals.
"""
from dataclasses import dataclass
from fractions import Fraction as Q


def convolution(a, b, degree):
    return tuple(sum((a[k]*b[n-k] for k in range(n+1)
                      if k < len(a) and n-k < len(b)), Q(0))
                 for n in range(degree+1))


def series_factor(address, weight, degree):
    """(1-address*x)^(-weight), exact binomial recurrence."""
    a, c = Q(address), Q(weight)
    b = [Q(1)]
    for n in range(degree):
        b.append(b[-1] * (c+n)*a/(n+1))
    return tuple(b)


def companion(atoms, degree):
    """Every ordered atom (mark,address,weight) remains in caller's ledger."""
    u = (Q(1),)+(Q(0),)*degree
    for _, a, c in atoms:
        u = convolution(u, series_factor(a,c,degree), degree)
    return u


def native_emission(atoms, degree):
    """ES-02 signed sum of Cayley - I, not logarithm of a Cayley product."""
    return (Q(0),)+tuple(2*sum((Q(c)*Q(a)**d for _,a,c in atoms), Q(0))
                         for d in range(1,degree+1))


def euler_from_unit(u):
    """Coefficients of x*u'/u using triangular product division."""
    if not u or u[0] != 1:
        raise ValueError("normalized unit must have constant 1")
    u = tuple(map(Q,u))
    e = [Q(0)]
    for d in range(1,len(u)):
        e.append(d*u[d]-sum((u[k]*e[d-k] for k in range(1,d)), Q(0)))
    return tuple(e)


def unit_from_euler(e):
    """Unique normalized solution x*u'=u*e; keep all d<=aperture."""
    if not e or e[0] != 0:
        raise ValueError("positive Euler series must have constant 0")
    e = tuple(map(Q,e))
    u = [Q(1)]
    for d in range(1,len(e)):
        u.append(sum((u[k]*e[d-k] for k in range(d)), Q(0))/d)
    return tuple(u)


def log_from_unit(u):
    e = euler_from_unit(u)
    return (Q(0),)+tuple(e[d]/d for d in range(1,len(e)))


def unit_from_log(j):
    if not j or j[0] != 0:
        raise ValueError("normalized logarithm must have constant 0")
    return unit_from_euler(tuple(d*Q(c) for d,c in enumerate(j)))


def paper_to_native(j):
    if not j or j[0] != 0:
        raise ValueError("normalized logarithm must have constant 0")
    return tuple(2*d*Q(c) for d,c in enumerate(j))


def native_to_paper(h):
    if not h or h[0] != 0:
        raise ValueError("retained emission must have constant 0")
    return (Q(0),)+tuple(Q(h[d])/(2*d) for d in range(1,len(h)))


def reflect(s):
    return tuple((-1)**d*c for d,c in enumerate(s))


def parity_split(s):
    return (tuple(c if d%2 == 0 else Q(0) for d,c in enumerate(s)),
            tuple(c if d%2 else Q(0) for d,c in enumerate(s)))


@dataclass(frozen=True)
class LaurentJet:
    """Nonzero meromorphic FORM with finite normalized coefficient aperture.
    Leading scalar and valuation are separate. Marks/anchors are passed
    verbatim, not inferred from the series. Tuples avoid mutable carry.
    """
    order: int
    leading: Q
    unit: tuple
    marks: tuple = ()
    anchor: tuple = ()

    def __post_init__(self):
        if not isinstance(self.order,int) or self.leading == 0:
            raise ValueError("integer order and nonzero leading scalar required")
        if not self.unit or self.unit[0] != 1:
            raise ValueError("unit must have constant 1")

    def to_native(self):
        return NativeJet(self.order,self.leading,
                         paper_to_native(log_from_unit(self.unit)),
                         self.marks,self.anchor)

    def to_paper(self):
        return PaperJet(self.order,self.leading,log_from_unit(self.unit),
                        self.marks,self.anchor)

    def reflected(self):
        return LaurentJet(self.order,self.leading*((-1)**(self.order%2)),
                          reflect(self.unit),self.marks,self.anchor)


@dataclass(frozen=True)
class PaperJet:
    order: int
    leading: Q
    log: tuple
    marks: tuple = ()
    anchor: tuple = ()

    def to_laurent(self):
        return LaurentJet(self.order,self.leading,unit_from_log(self.log),
                          self.marks,self.anchor)

    def to_native(self):
        return NativeJet(self.order,self.leading,paper_to_native(self.log),
                         self.marks,self.anchor)


@dataclass(frozen=True)
class NativeJet:
    order: int
    leading: Q
    emission: tuple
    marks: tuple = ()
    anchor: tuple = ()

    def to_paper(self):
        return PaperJet(self.order,self.leading,native_to_paper(self.emission),
                        self.marks,self.anchor)

    def to_laurent(self):
        return self.to_paper().to_laurent()


def reciprocal_unit(u):
    """Multiplicative inverse of a unit with explicit constant 1."""
    if not u or u[0] != 1:
        raise ValueError("normalized unit must have constant 1")
    out = [Q(1)]
    for d in range(1,len(u)):
        out.append(-sum((Q(u[k])*out[d-k] for k in range(1,d+1)),Q(0)))
    return tuple(out)


def unit_power(u, exponent):
    """Integer exponent, independently of the logarithmic recurrence."""
    if not isinstance(exponent,int):
        raise ValueError("integer exponent required")
    if exponent < 0:
        u = reciprocal_unit(u)
        exponent = -exponent
    N = len(u)-1
    answer = (Q(1),)+(Q(0),)*N
    while exponent:
        if exponent%2:
            answer = convolution(answer,u,N)
        u = convolution(u,u,N)
        exponent //= 2
    return answer


def exp_linear(a, degree):
    a = Q(a)
    out = [Q(1)]
    for d in range(1,degree+1):
        out.append(out[-1]*a/d)
    return tuple(out)


def euler_factor_chart(atoms, ell, degree, anchor=()):
    """Finite aperture of product (1-lambda*exp(-ell*t))**(-c).

    At lambda=1, take the exact leading t*ell before inversion.
    ell models log(q) as a declared nonzero coefficient, not a rational
    approximation to a prime logarithm. The full ordered marks survive.
    """
    ell = Q(ell)
    if not ell:
        raise ValueError("nonzero log-scale required")
    marks = tuple(atoms)
    r,a = 0,Q(1)
    u = (Q(1),)+(Q(0),)*degree
    exp = exp_linear(-ell,degree+1)
    for _,lam,c in marks:
        lam = Q(lam)
        if not isinstance(c,int):
            raise ValueError("integer factor multiplicity required")
        den = (1-lam,)+tuple(-lam*x for x in exp[1:])
        if lam == 1:
            r -= c
            a *= ell**(-c)
            v = tuple(t/ell for t in den[1:])
        else:
            a *= (1-lam)**(-c)
            v = tuple(t/(1-lam) for t in den[:degree+1])
        u = convolution(u,unit_power(v,-c),degree)
    return LaurentJet(r,a,u,marks,anchor)


def compensated_crossing(atoms, ell, degree):
    """Independent signed trace series 2*(t*F(t)-r).

    F = -ell * sum c*lambda*exp(-ell*t)/(1-lambda*exp(-ell*t)).
    A direct Laurent cancellation keeps the exceptional residue r.
    """
    ell = Q(ell)
    if not ell:
        raise ValueError("nonzero log-scale required")
    r = 0
    ef = [Q(0)]*(degree+1)
    exp = exp_linear(-ell,degree+1)
    for _,lam,c in atoms:
        lam = Q(lam)
        A = tuple(lam*x for x in exp)
        den = (1-A[0],)+tuple(-x for x in A[1:])
        if lam == 1:
            r -= c
            v = tuple(x/ell for x in den[1:])
            term = convolution(A,reciprocal_unit(v),degree)
            factor = -c
        else:
            v = tuple(x/(1-lam) for x in den[:degree+1])
            ratio = convolution(A,reciprocal_unit(v),degree)
            term = (Q(0),)+ratio[:degree]
            factor = -ell*c/(1-lam)
        ef = [x+factor*y for x,y in zip(ef,term)]
    ef[0] -= r
    if ef[0]:
        raise ArithmeticError("valuation compensation failed")
    return tuple(2*x for x in ef)
