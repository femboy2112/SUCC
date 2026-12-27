"""Exact shadow criterion for late mergers. Costs are binary divisions."""
from fractions import Fraction as F


def check_word(word):
    if not word or any(type(a) is not int or a < 1 for a in word) or word[0] < 2:
        raise ValueError("trim initial ones and supply a nonempty positive word")


def pole(word):
    """Formal image of -1 as (unreduced numerator, binary cost)."""
    check_word(word)
    z, d = -1, 0
    for a in word:
        z, d = 3*z+(1 << d), d+a
    assert z % 4 == 2
    return z, d


def longer(word):
    """Find a longer trimmed representation or exhaust the finite inverse tree."""
    z, d = pole(word)
    k, nodes = len(word), 0

    def visit(y, cost, rev):
        nonlocal nodes
        nodes += 1
        if y == -2 and len(rev) >= k:
            return (cost,)+rev[::-1]
        # Earlier cost b >=2 permits at most b-1 earlier letters.
        for b in range(max(2, k+1-len(rev)), cost):
            w, rem = divmod(y-(1 << b), 3)
            if not rem and w % 4 == 2:
                hit = visit(w, b, rev+(cost-b,))
                if hit:
                    return hit
        return None

    witness = visit(z, d, ())
    if witness:
        assert pole(witness) == (z, d) and len(witness) > k
    return nodes, witness


def lift(word, lag):
    """Compact description x=c*2^r-1. No allocation of r-bit integers."""
    check_word(word)
    if type(lag) is not int or lag < 0 or word[0] != 2:
        raise ValueError("nonnegative lag, first letter 2")
    d = sum(word)
    # Modulo 2^(d+1) this specifies exactly the d divisions and final parity.
    z = 1
    for a in word[:0:-1]:
        z = ((z << a)-1)*pow(3,-1,1 << (d+1)) % (1 << (d+1))
    # At entry -1+3^(r-1)c*2, 3x+1=2(3^r c-1).
    # Thus 3^r c = 1+2 z mod 2^d, where z is just after the 2.
    target = (1+2*z) % (1 << d)
    a_bits = max(3, d)
    if d == 2:
        target = 3  # one allowed refinement
    c = {3:1, 7:13}[target % 8]
    r, period = 1, 2
    for power in range(4, a_bits+1):
        modulus = 1 << power
        if (c*pow(3,r,modulus)-target) % modulus:
            r += period
        assert not (c*pow(3,r,modulus)-target) % modulus
        period *= 2
    for power in range(2, lag+1):
        modulus = 3**power
        r = next(r+j*period for j in range(3)
                 if not (c*pow(2,r+j*period,modulus)-2) % modulus)
        period *= 3
    threshold = 10*(d+lag+1)
    r += max(0, (threshold-r+period-1)//period)*period
    assert verify_lift(word, lag, c, r)
    return dict(c=c, r=r, period=period, lag=lag, cost=d, word=word)


def verify_lift(word, lag, c, r):
    """Verify using only the live binary aperture, even at astronomical r."""
    check_word(word)
    d = sum(word)
    if lag < 0 or c not in (1,13) or r < 10*(d+lag+1):
        return False
    if (c*pow(2,r,3**lag)-2) % 3**lag:
        return False
    x = (2*c*pow(3,r-1,1 << d)-1) % (1 << (d+1))
    for a in word:
        if (3*x+1) % (1 << (a+1)) != 1 << a:
            return False
        x = ((3*x+1) >> a) % (1 << (d-a+1))
        d -= a
    return x == 1


def protected(tail, lag, padding=None):
    """Place an arbitrary accelerated word beyond exhaustion, with a proof."""
    tail = tuple(tail)
    if any(type(a) is not int or a <= 0 for a in tail):
        raise ValueError("positive valuations")
    # L = C/3^k in the real source coordinate.
    k, cost, C = 0, 0, 0
    for a in tail:
        k, cost, C = k+1, cost+a, 3*C+(1 << cost)
    L = F(C,3**k)
    h = 6 if padding is None else padding
    if type(h) is not int or h < 6:
        raise ValueError("at least six padding ones")
    if padding is None:
        while L*F(2,3)**h > F(1,2):
            h += 1
    if L*F(2,3)**h > F(1,2):
        raise ValueError("padding insufficient")
    word = (2,)+(1,)*h+tail
    z, d = pole(word)
    assert z < 4*3**(len(word)-1)
    description = lift(word, lag)
    assert description["c"] == 13
    return dict(description, padding=h, user_tail=tail, numerator=z,
                normalized_carry=(L.numerator,L.denominator),
                consumed_by=description["r"]+2)
