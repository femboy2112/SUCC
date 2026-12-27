"""Exact ghost-cycle exclusion on the authentic carried positive word source.

A closure in Z_3 is not a positive integer cycle. The historical TL masks
are simulated on declared integer operands, not external observations.
Full Gamma is a reversible change of tape; it cannot erase denominator
debt. See PRINCIPIA EXCLUSIONIS UMBRARUM for quantified statements.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import cached_property
from math import gcd, lcm

from .ascensio_observers import first_birth, gamma, masked_family, talisman_history
from .cucc import word_seed
from .marked_affine import Affine23, MarkedPath, diagonal
from .triadic_realization import cycle_candidate


def odd_modulus(m):
    if type(m) is not int or m < 1 or m % 2 == 0:
        raise ValueError("positive odd modulus required")
    return m


def valuation(n, p):
    if type(n) is not int or not n or type(p) is not int or p < 2:
        raise ValueError("nonzero integer and base >= 2 required")
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def prime_factors(n):
    """Exact trial division; no polynomial-time factorization claim."""
    if type(n) is not int or n < 1:
        raise ValueError("positive integer required")
    p = 2
    out = []
    while p*p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p = 3 if p == 2 else p+2
    if n > 1:
        out.append(n)
    return tuple(out)


@dataclass(frozen=True)
class CycleWord:
    word: tuple[int, ...]

    def __post_init__(self):
        if type(self.word) is not tuple or not self.word or any(
                type(a) is not int or a < 1 for a in self.word):
            raise ValueError("nonempty positive valuation word required")

    @cached_property
    def action(self):
        return Affine23.word(self.word)

    @cached_property
    def difference(self):
        return 2**self.action.V-3**self.action.n

    @cached_property
    def carry(self):
        return int(self.action.C)

    @cached_property
    def common_divisor(self):
        return gcd(self.difference,self.carry)

    @cached_property
    def denominator(self):
        return abs(self.difference)//self.common_divisor

    @cached_property
    def candidate(self):
        return Q(self.carry,self.difference)

    @cached_property
    def carries(self):
        """All rotated carries, computed by signed cyclic transport."""
        result = [self.carry]
        for a in self.word:
            b,r = divmod(3*result[-1]+self.difference,2**a)
            if r:
                raise ArithmeticError("rotated carry is not integral")
            result.append(b)
        if result.pop() != self.carry:
            raise ArithmeticError("carry rotation did not return")
        return tuple(result)

    @property
    def states(self):
        return tuple(Q(c,self.difference) for c in self.carries)

    @property
    def positive_integer_cycle(self):
        return cycle_candidate(self.word)[1]

    def repeat(self,k):
        if type(k) is not int or k<1:
            raise ValueError("positive repeat count required")
        return CycleWord(self.word*k)

    def primitive_word(self):
        n=len(self.word)
        return next(CycleWord(self.word[:k]) for k in range(1,n+1)
                    if n%k==0 and self.word[:k]*(n//k)==self.word)

    def obstruction_epochs(self, *, primitive=False):
        """(birth,p,depth) for precisely the denominator's prime support.
        primitive=True charges exact global gcd reduction before masks.
        """
        if type(primitive) is not bool:
            raise ValueError("boolean normalization mode required")
        result = []
        for p in prime_factors(self.denominator):
            depth = 1 if primitive else valuation(self.carry,p)+1
            result.append((first_birth(p,depth),p,depth))
        return tuple(sorted(result))

    def survives(self,modulus):
        m=odd_modulus(modulus)
        return self.carry%gcd(self.difference,m)==0

    def earliest_exclusion(self, *, primitive=False):
        events=self.obstruction_epochs(primitive=primitive)
        return events[0][0] if events else None

    def hiding_repeat(self,modulus):
        """Least positive k making the *raw* repeated-word mask soluble."""
        m=odd_modulus(modulus)
        k=1
        for p in prime_factors(self.denominator):
            k*=p**max(0,valuation(m,p)-valuation(self.carry,p))
        return k


@dataclass(frozen=True)
class LegalShadow:
    """Least positive legal seed whose end closes modulo the specified bank."""
    seed: int
    endpoint: int
    stride: int
    modulus: int

    @property
    def exact(self):
        return self.seed==self.endpoint


def least_shadow(cycle,modulus):
    m=odd_modulus(modulus)
    d,c=cycle.difference,cycle.carry
    g=gcd(d,m)
    if c%g:
        return None
    # Solve the closure congruence and intersect the full AX2 legal cylinder.
    q=m//g
    r=(c//g)*pow(d//g,-1,q)%q
    b=2**(cycle.action.V+1)
    base=word_seed(cycle.word)
    seed=base+b*((r-base)*pow(b,-1,q)%q)
    path=MarkedPath(diagonal(seed,"EXCLUSIONIS lawful shadow",0),cycle.word)
    end=int(path.replay()[-1].arch)
    if (end-seed)%m:
        raise ArithmeticError("CRT shadow failed real integer replay")
    return LegalShadow(seed,end,b*q,m)


def height_gate(cycle,modulus,height):
    """Exact existence of a legal modular shadow with seed in [1,height]."""
    if type(height) is not int or height<1:
        raise ValueError("positive integer height bound required")
    shadow=least_shadow(cycle,modulus)
    return shadow is not None and shadow.seed<=height


def arch_closure_bound(cycle,height):
    """If m exceeds this bound on |end-seed|, any legal modular
    closure with seed <= height is exact. Carries and sign are retained.
    """
    if type(height) is not int or height<1:
        raise ValueError("positive integer height bound required")
    d,c=cycle.difference,cycle.carry
    return Q(max(abs(c-d),abs(c-d*height)),2**cycle.action.V)


def cyclic_defect(word,states):
    """B_w x - 1, exact on the supplied ordered state tape."""
    cycle=CycleWord(word)
    states=tuple(states)
    if len(states)!=len(word) or any(type(x) not in (int,Q) for x in states):
        raise ValueError("exact complete cyclic state tape required")
    return tuple(2**a*states[(i+1)%len(word)]-3*states[i]-1
                 for i,a in enumerate(cycle.word))


def gamma_conjugated_defect(word,transformed,order,*,future=False):
    """G (B_w G^-1 z - 1); do not replace chronological order by a sum."""
    if type(order) is not int:
        raise ValueError("integral shape required for odd-place rigidity")
    rho=Q(1,16) if future else 16
    original=gamma(transformed,-order,rho,future=future)
    return gamma(cyclic_defect(word,original),order,rho,future=future)


def gamma_integer_carries(cycle,order,*,future=False,primitive=False):
    """Scale the entire Gamma transformed carry tape by a power of two.
    Return (scale, denominator, integer tape). No precision cost hidden:
    raw uses the unreduced D, primitive charges global gcd first.
    """
    if type(order) is not int or type(future) is not bool or type(primitive) is not bool:
        raise ValueError("integral shape and boolean modes required")
    g=cycle.common_divisor if primitive else 1
    tape=tuple(c//g for c in cycle.carries)
    rho=Q(1,16) if future else 16
    y=gamma(tape,order,rho,future=future)
    scale=lcm(*(v.denominator for v in y))
    if scale & (scale-1):
        raise ArithmeticError("non-dyadic scale in integral Gamma")
    return scale,cycle.difference//g,tuple(int(v*scale) for v in y)


def gamma_denominator(cycle,order,*,future=False):
    scale,d,c=gamma_integer_carries(cycle,order,future=future)
    denominators=tuple(Q(v,d*scale).denominator for v in c)
    return lcm(*(q//(q & -q) for q in denominators))


@dataclass(frozen=True)
class MaskReceipt:
    """Paid mathematical TL simulation on an exact marked carry tape."""
    word: tuple[int,...]
    epoch: int
    p: int
    depth: int
    order: int
    future: bool
    primitive: bool
    scale: int
    turns: tuple[Q,...]  # D followed by every scaled Gamma carry

    @classmethod
    def build(cls,cycle,epoch,p,depth,order=0,*,future=False,primitive=False):
        scale,d,tape=gamma_integer_carries(cycle,order,future=future,primitive=primitive)
        operands={ (cycle.word,"D"):d }
        operands.update({(cycle.word,"Gamma",order,future,primitive,j):c
                         for j,c in enumerate(tape)})
        family=masked_family(epoch,((p,depth),),operands)
        turns=tuple(v[0] for _,v in family.rows)
        return cls(cycle.word,epoch,p,depth,order,future,primitive,scale,turns)

    def verify(self):
        """Return whether equations D z_i = scaled carry_i are insoluble.
        Recompute paid comparisons and historical admission; this verifies
        a mathematical receipt, not an external acquisition event.
        """
        cycle=CycleWord(self.word)
        if self != self.build(cycle,self.epoch,self.p,self.depth,self.order,
                              future=self.future,primitive=self.primitive):
            raise ValueError("receipt mismatch with authentic carry/TL replay")
        m=self.p**self.depth
        coords=tuple(int(m*t) for t in self.turns)
        if any((m*t).denominator!=1 for t in self.turns):
            raise ValueError("not an exact grid turn")
        g=gcd(coords[0],m)
        return any(c%g for c in coords[1:])


def tl_shadow(cycle,epoch):
    """Full historical conductor, not just the latest raw denominator."""
    return least_shadow(cycle,talisman_history(epoch)[-1][1])


def common_unit_order(modulus,max_order=100000):
    """Order of (2,3) on the prime-to-three part of an odd bank.
    Bounded instrument; raises rather than pretending an unavailable order.
    """
    m=odd_modulus(modulus)
    while m%3==0:
        m//=3
    if type(max_order) is not int or max_order<1:
        raise ValueError("positive loop budget required")
    x=y=1%m
    for k in range(1,max_order+1):
        x,y=2*x%m,3*y%m
        if x==y==1%m:
            return k
    raise ValueError("common-order search exceeded budget")


def floor_evader(modulus,floor,max_n=10000,*,max_order=100000):
    """Exact bounded search for a primitive (1^r,2^s) high ghost.
    The existence proof is unbounded; None means budget exhausted.
    """
    m=odd_modulus(modulus)
    if type(floor) is not int or floor<1 or type(max_n) is not int or max_n<2:
        raise ValueError("positive integral floor and word-length budget required")
    l=common_unit_order(m,max_order)
    eps=Q(1,16*(floor+1))
    for n in range(1,max_n+1,l):
        p=3**n
        v=p.bit_length()
        v+=(2-v)%l
        r,s=2*n-v,v-n
        if r<1 or s<1:
            continue
        a=Q(p,2**v)
        if not 1-2*eps<a<1-eps or 2**(r+1)-1<2/eps:
            continue
        # Closed-form blocks, independent of the general carry fold.
        b=Q(3,4)**s
        x=(a+1-2*b)/(1-a)
        if not floor<x<2/eps or x.denominator==1:
            raise ArithmeticError("high ghost certificate did not separate")
        cycle=CycleWord((1,)*r+(2,)*s)
        if cycle.candidate!=x or gcd(cycle.difference,m)!=1:
            raise ArithmeticError("block and native carry disagree")
        return cycle
    return None


def carry_functional(word,rhs):
    """C_w(b)=sum 3^(n-1-i) 2^V_i b_i on a signed forcing tape.
    In R=Z[1/2], C_w mod D is the cyclic operator's cokernel map.
    """
    cycle=CycleWord(word)
    rhs=tuple(rhs)
    if len(rhs)!=len(word) or any(type(b) not in (int,Q) for b in rhs):
        raise ValueError("exact complete forcing tape required")
    c=Q(0)
    v=0
    for a,b in zip(cycle.word,rhs):
        c=3*c+2**v*b
        v+=a
    return c


def forcing_class_order(word,rhs):
    """Order of a dyadic RHS class in Z[1/2]/(D), with full signed carry."""
    cycle=CycleWord(word)
    rhs=tuple(rhs)
    if any(type(b) not in (int,Q) or (Q(b).denominator & (Q(b).denominator-1))
           for b in rhs):
        raise ValueError("dyadic RHS required")
    carry=carry_functional(word,rhs)
    return abs(cycle.difference)//gcd(cycle.difference,carry.numerator)


def solve_cyclic_rhs(word,rhs):
    """Unique rational solution; no claim of Collatz legality for general RHS."""
    cycle=CycleWord(word)
    rhs=tuple(rhs)
    x=carry_functional(word,rhs)/cycle.difference
    tape=[]
    for a,b in zip(word,rhs):
        tape.append(x)
        x=(3*x+b)/2**a
    if x!=tape[0]:
        raise ArithmeticError("cyclic forcing solution does not close")
    return tuple(tape)
