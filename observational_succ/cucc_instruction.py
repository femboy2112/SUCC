"""Declared prime-dilation instruction algebra and exact finite Green receipts.

An opt-in mathematical model, not a physical apparatus or a Collatz/BBP proof.
None denotes an annihilated basis ket, never the arithmetic integer zero.
"""
from __future__ import annotations
from collections import defaultdict
from fractions import Fraction as Q

PRIMES = (2, 3, 5)


def _natural(n, minimum=0):
    if type(n) is not int or n < minimum:
        raise ValueError('exact natural integer required')
    return n


_ADJOINT = {'up': 'down', 'down': 'up', 'zero': 'zero',
            'succ': 'pred', 'pred': 'succ', 'nonvac': 'nonvac'}


def _checked_word(word):
    """Validate the entire program, including arrows after a killed state."""
    result = []
    for op, p in word:
        if op not in _ADJOINT:
            raise ValueError('unknown arrow')
        if type(p) is not int or p not in (PRIMES if op in ('up', 'down', 'zero') else (0,)):
            raise ValueError('expected a declared prime or the integer zero marker')
        result.append((op, p))
    return tuple(result)


def _apply(n, word):
    _natural(n, 1)
    for op, p in word:
        if op == 'up':
            n *= p
        elif op == 'down':
            if n % p:
                return None
            n //= p
        elif op == 'zero':
            if n % p == 0:
                return None
        elif op == 'succ':
            n += 1
        elif n == 1:  # pred and nonvac both kill the origin
            return None
        elif op == 'pred':
            n -= 1
    return n


def basis_word(n, word):
    """Apply a finite chronological word in native partial basis arrows."""
    return _apply(n, _checked_word(word))


def inverse_word(word):
    return tuple((_ADJOINT[op], p) for op, p in reversed(_checked_word(word)))


def compile_program(program):
    """Compile finite control into 5-valuation matrix units.

    INC: ('inc',p,target); DECJZ: ('dec',p,zero,positive); HALT: ('halt',).
    HALT is absorbing. Each returned word has a distinct journal mark.
    """
    program = tuple(program)
    if not program:
        raise ValueError('nonempty program required')
    branches = []
    for i,ins in enumerate(program):
        prefix = (('down',5),)*i + (('zero',5),)
        def emit(body, j):
            if _natural(j) >= len(program):
                raise ValueError('undeclared target')
            branches.append(prefix+body+(('up',5),)*j)
        if ins == ('halt',):
            emit((),i)
        elif len(ins)==3 and ins[0]=='inc' and type(ins[1]) is int and ins[1] in (2,3):
            emit((('up',ins[1]),),ins[2])
        elif len(ins)==4 and ins[0]=='dec' and type(ins[1]) is int and ins[1] in (2,3):
            emit((('zero',ins[1]),),ins[2])
            emit((('down',ins[1]),),ins[3])
        else:
            raise ValueError('invalid instruction')
    return tuple(branches)


def compile_dyadic(program):
    """Compile control into n=2**bits*q+i using only S,V2,V3 and guards."""
    program = tuple(program)
    checked = compile_program(program)  # validates syntax; not used as execution
    bits = max(1, (len(program)-1).bit_length())
    branches = []
    for i,ins in enumerate(program):
        prefix = (('pred',0),)*i + (('down',2),)*bits
        def emit(body,j):
            branches.append(prefix+body+(('up',2),)*bits+(('succ',0),)*j)
        if ins == ('halt',):
            emit((),i)
        elif ins[0]=='inc':
            emit((('up',ins[1]),),ins[2])
        else:
            emit((('zero',ins[1]),),ins[2])
            emit((('down',ins[1]),),ins[3])
    assert len(checked)==len(branches)
    return bits,tuple(branches)


def marked_step(n, branches):
    hits = [(j,y) for j,w in enumerate(branches) if (y:=basis_word(n,w)) is not None]
    if len(hits)!=1:
        raise ValueError('expected exactly one admitted branch')
    return hits[0]


def marked_inverse(mark, y, branches):
    if _natural(mark) >= len(branches):
        raise ValueError('unknown branch mark')
    w = _checked_word(branches[mark])
    x = basis_word(y,inverse_word(w))
    if x is None or basis_word(x,w)!=y:
        raise ValueError('endpoint outside marked image')
    return x


def collatz_branches(killed=False):
    """Shortened positive Collatz map; killed form excludes the input/output 1."""
    gate = (('nonvac',0),) if killed else ()
    return (gate+(('down',2),)+gate,
            gate+(('zero',2),('up',3),('succ',0),('down',2))+gate)


def pushforward(law, branches):
    """Exact signed coefficient pushforward on a disjoint-domain branch family."""
    # Replay exactly the same finite arrows at every atom, even for iterators.
    branches = tuple(_checked_word(w) for w in branches)
    out = defaultdict(Q)
    for x,p in law.items():
        if type(p) not in (int,Q):
            raise ValueError('exact coefficient required')
        hits = [y for w in branches if (y:=_apply(x,w)) is not None]
        if len(hits)>1:
            raise ValueError('overlapping domains')
        if hits:
            out[hits[0]] += p
    return {x:p for x,p in out.items() if p}


def _bern(x):
    x %= 1
    return x*x-x+Q(1,6)


def _law(law):
    if any(type(x) not in (int,Q) or type(p) not in (int,Q) or p<0 or not 0<=x<1
           for x,p in law.items()):
        raise ValueError('exact nonnegative circle measure required')
    return tuple((Q(x),Q(p)) for x,p in law.items() if p)


def green(law, b=None):
    """Full or primitive Fourier energy divided by 2*pi^2; exact Bernoulli form."""
    rows = _law(law)
    if b is not None:
        _natural(b,2)
    return sum((p*q*(_bern(x-y) if b is None else _bern(x-y)-_bern(b*(x-y))/b**2)
                for x,p in rows for y,q in rows),Q())


def radix_abel(b,M,x,r):
    """Exact Abel measure for a finite grid orbit, including a transient."""
    _natural(b,2); _natural(M,2); _natural(x)
    if x>=M or type(r) is not Q or not 0<r<1:
        raise ValueError('canonical grid start and rational 0<r<1 required')
    dates, orbit = {}, []
    while x not in dates:
        dates[x] = len(orbit); orbit.append(x); x = b*x%M
    start, length = dates[x], len(orbit)-dates[x]
    return {Q(v,M):(1-r)*r**i/(1-r**length if i>=start else 1)
            for i,v in enumerate(orbit)}
