"""Exact finite CUCC fault guards and protected Collatz chronology gates.

A code certifies a declared candidate interval and fault budget, not external
source identity. No random-orbit, asymptotic normality or physical claim.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
from math import gcd, prod


def _int(x, name):
    if type(x) is not int:
        raise ValueError(f'{name}: exact integer required')
    return x


@dataclass(frozen=True)
class Repair:
    coordinate: int
    mismatches: tuple[int, ...]
    erasures: tuple[int, ...]
    gap_lower: int | None


@dataclass(frozen=True)
class ResidueGuard:
    lower: int
    width: int
    moduli: tuple[int, ...]

    def __post_init__(self):
        _int(self.lower, 'lower')
        if _int(self.width, 'width') < 1 or type(self.moduli) is not tuple or not self.moduli:
            raise ValueError('nonempty finite interval and modulus tuple required')
        if any(_int(m, 'modulus') < 2 for m in self.moduli):
            raise ValueError('moduli must exceed one')
        if any(gcd(a,b)!=1 for a,b in combinations(self.moduli,2)):
            raise ValueError('pairwise coprime moduli required')

    def code(self, x):
        if not self.lower <= _int(x, 'coordinate') < self.lower+self.width:
            raise ValueError('coordinate outside interval')
        return tuple(x % m for m in self.moduli)

    def distance(self):
        """Exact minimum Hamming distance; None for a singleton interval."""
        if self.width == 1:
            return None
        p, agree = 1, 0
        for m in sorted(self.moduli):
            p *= m
            if p >= self.width:
                break
            agree += 1
        return len(self.moduli)-agree

    def guaranteed(self, faults, erasures):
        k = len(self.moduli)
        if not 0 <= _int(faults, 'faults') <= k or not 0 <= _int(erasures, 'erasures') <= k:
            raise ValueError('fault and erasure budgets outside bank count')
        if self.width == 1:
            return True
        r = k-2*faults-erasures
        return r > 0 and prod(sorted(self.moduli)[:r]) >= self.width

    def _received(self, reports):
        reports = tuple(reports)
        if len(reports)!=len(self.moduli):
            raise ValueError('one report or erasure per bank required')
        for y,m in zip(reports,self.moduli):
            if y is not None and not 0 <= _int(y, 'report') < m:
                raise ValueError('report must be a canonical residue or None')
        return reports

    def energy(self, x, reports):
        return sum(y is not None and z!=y for z,y in zip(self.code(x),self._received(reports)))

    def repair(self, reports, faults):
        """Certified CRT subset decoding; never silently choose an ambiguous source.

        Complexity is combinatorial in banks, not interval width. The declared
        true coordinate must be in the interval and faults must respect budget.
        """
        reports = self._received(reports)
        present = tuple(i for i,y in enumerate(reports) if y is not None)
        missing = tuple(i for i,y in enumerate(reports) if y is None)
        if not self.guaranteed(faults,len(missing)):
            raise ValueError('no worst-case correction guarantee at this aperture')
        if self.width == 1:
            candidates = {self.lower} if self.energy(self.lower,reports)<=faults else set()
        else:
            candidates = set()
            for inds in combinations(present,len(present)-faults):
                z, M = 0, 1
                for i in inds:
                    p = self.moduli[i]
                    z += M*((reports[i]-z)*pow(M,-1,p) % p)
                    M *= p
                x = self.lower+(z-self.lower)%M
                if x < self.lower+self.width and self.energy(x,reports)<=faults:
                    candidates.add(x)
        if len(candidates)!=1:
            raise ValueError('reports violate interval/fault contract')
        x = candidates.pop()
        errors = tuple(i for i in present if x%self.moduli[i]!=reports[i])
        d = self.distance()
        return Repair(x,errors,missing,None if d is None else d-2*faults-len(missing))


def pullback_residue(y, modulus, multiplier, offset):
    """Transport an affine report to a common clock; None is an erasure."""
    m = _int(modulus,'modulus')
    a, c = _int(multiplier,'multiplier'), _int(offset,'offset')
    if m < 2 or gcd(a,m)!=1:
        raise ValueError('unit multiplier on declared modulus required')
    if y is None:
        return None
    if not 0 <= _int(y,'report') < m:
        raise ValueError('canonical residue required')
    return (y-c)*pow(a,-1,m)%m


@dataclass(frozen=True)
class Gate:
    index: int  # zero-based first letter of the movable final pair
    binary_depth: int
    ternary_depth: int


def protected_gates(word):
    """End-aligned disjoint four-letter blocks of an exact deficient word."""
    w = tuple(word)
    K = [0]
    for j,a in enumerate(w,1):
        if _int(a,'valuation') < 1:
            raise ValueError('positive valuation required')
        K.append(K[-1]+a)
        if 2**K[-1] >= 3**j:
            raise ValueError('word is outside strict coefficient survivor language')
    return tuple(Gate(j+2,K[j+2]+1,len(w)-j-4)
                 for j in range(len(w)%4,len(w),4)
                 if w[j:j+2]==(1,1) and sum(w[j+2:j+4])==3)


def gate_skeleton(word):
    w = list(word)
    for g in protected_gates(w):
        w[g.index:g.index+2] = (0,0)
    return tuple(w)


def swap_gates(word, indices):
    w = list(word)
    indices = tuple(indices)
    allowed = {g.index for g in protected_gates(w)}
    if len(set(indices))!=len(indices) or any(type(i) is not int or i not in allowed for i in indices):
        raise ValueError('only distinct protected gate indices may be swapped')
    for i in indices:
        w[i],w[i+1] = w[i+1],w[i]
    return tuple(w)


def visible_gates(word, binary_depth, ternary_depth):
    if min(_int(binary_depth,'binary depth'),_int(ternary_depth,'ternary depth')) < 0:
        raise ValueError('nonnegative apertures required')
    gs = protected_gates(word)
    return (frozenset(g.index for g in gs if g.binary_depth<binary_depth),
            frozenset(g.index for g in gs if g.ternary_depth<ternary_depth))


def window_entropy_cap(word, width):
    """Upper bound in bits on gate entropy for a width-W actual integer box."""
    if _int(width,'width') < 1:
        raise ValueError('positive interval width required')
    return sum(g.binary_depth < (width-1).bit_length() for g in protected_gates(word))
