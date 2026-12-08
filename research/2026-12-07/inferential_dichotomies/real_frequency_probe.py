"""Exact BBP frequency-comb, complete grids, and denominator controls."""
import json
from collections import Counter
from fractions import Fraction
from math import comb, gcd, lcm, prod


def depth(address, p):
    k = 0
    while address >= p:
        address //= p
        k += 1
    return k


def coprime_part(integer, primes):
    for p in primes:
        while integer % p == 0:
            integer //= p
    return integer


def forcing(n):
    return sum(Fraction(w, 8*n-8+t) for t, w in ((1,4),(4,-2),(5,-1),(6,-1)))


def shell(B, lag, places, literal=False, stride=9):
    end = 2*B+lag
    E = 1
    for n in range(1,end+1):
        E = lcm(E,8*n-7,8*n-3,4*n-1,2*n-1)
    K = {p:depth(8*end,p) for p in places}
    E = lcm(E,*(p**k for p,k in K.items()))
    Q = prod(p**ell for p,ell in places.items())
    H = E//Q
    assert E == Q*H
    residues = [0]
    exact = [Fraction()] if literal else None
    for n in range(1,end+1):
        # The two even lanes contribute half the sum of two odd divisors.
        twice_even = E//(2*n-1) + E//(4*n-1)
        assert twice_even % 2 == 0
        injection = 4*(E//(8*n-7)) - E//(8*n-3) - twice_even//2
        residues.append((16*residues[-1]+injection) % E)
        if exact is not None:
            exact.append(16*exact[-1]+forcing(n))
            assert residues[-1] == (E*exact[-1]) % E
    values = [(residues[n+lag]-residues[n]) % E for n in range(B,2*B)]
    inverses = {p:pow(E//p**K[p],-1,p**ell) for p,ell in places.items()}
    identity_checks = 0
    for i,z in enumerate(values):
        total = Fraction()
        for p,ell in places.items():
            pk = depth(8*(B+i+lag),p)
            # v_p(z/E)>=-pk. Scale by its available depth, then reduce locally.
            modulus = p**ell
            scale = p**(K[p]-pk)
            assert z%scale==0
            local = ((z//scale)*inverses[p])%modulus
            unit = H//p**(K[p]-ell)
            assert gcd(unit,p)==1
            total += Fraction(unit*p**(K[p]-pk)*local,modulus)
        assert total%1 == Fraction(z%Q,Q)
        if exact is not None:
            assert total%1 == (H*(exact[B+i+lag]-exact[B+i]))%1
        identity_checks += 1
    # On residue-class time steps that actually rotate, verify literal cycle
    # orthogonality by exact grid counts. This also covers clipped pieces.
    cycles, nontrivial, clipped, largest = 0,0,0,0
    weights = [z%Q for z in values]
    for a in range(stride):
        series = weights[a::stride]
        start = 0
        factor = pow(16,stride,Q)
        for stop in range(1,len(series)+1):
            if stop < len(series) and series[stop] == factor*series[stop-1]%Q:
                continue
            seed = series[start]
            point = seed*factor%Q
            period = 1
            while point != seed:
                point = point*factor%Q
                period += 1
            blocks,rest = divmod(stop-start,period)
            clipped += rest
            # A full multiplicative orbit is a translate of an additive grid
            # for the primes 5,37,73 when stride is divisible by nine.
            for k in range(blocks):
                offset = start+k*period
                seen = Counter(series[offset:offset+period])
                canonical = {(seed+j*(Q//period))%Q for j in range(period)}
                assert set(seen)==canonical and all(c==1 for c in seen.values())
                cycles += 1
                nontrivial += int(period>1)
                largest = max(largest,period)
            start=stop
    assert all(Fraction(z%Q,E)*H == Fraction(z%Q,Q) for z in values)
    # Full raw phases versus changed-path rival: same H-frequency exactly.
    assert any(Fraction(z,E) != Fraction(z%Q,E) for z in values)
    witness = None
    if literal:
        phase = lambda n: exact[n+lag]-exact[n]
        for t in (1,2,5):
            n=2*B-1-t
            old, new = phase(n),phase(n+t)
            I = new-16**t*old
            last = 8*(n+t+lag)
            w = 8*(t+lag)
            cert = lcm(*range(1,w+1))*comb(last,w)
            assert cert % I.denominator==0
            co = coprime_part(old.denominator,places)
            lower = co//gcd(co,16**t-1)
            lower_divisor = lower//gcd(lower,I.denominator)
            for j in (-97,0,1,29):
                q=coprime_part((new-(1+j*H)*old).denominator,places)
                assert q % lower_divisor==0
                assert q == coprime_part((new-old).denominator,places)
                assert E % q == 0
            # t=0 is excluded by the sublinear-shift theorem.
            assert coprime_part((H*old).denominator,places)==1
            if t==5:
                witness = dict(clock=n,lag=t,retained_cofactor_bits=q.bit_length(),
                               guaranteed_divisor_bits=lower_divisor.bit_length())
    return dict(B=B,lag=lag,depths=places,identity_checks=identity_checks,
                complete_grid_cycles=cycles,nontrivial_cycles=nontrivial,
                clipped_starts=clipped,longest_complete_cycle=largest,
                frequency_bits=H.bit_length(),short_shift=witness)


def run():
    rows = [shell(B,d,{5:2,37:1,73:1},True) for B,d in ((42,1),(73,3),(149,16))]
    # All three sectors enter the scalar. At this accessible precision
    # the five-adic factor furnishes nontrivial full cycles.
    large = shell(4096,1,{5:3,37:1,73:1})
    assert large['longest_complete_cycle']>=5 and large['nontrivial_cycles']>15
    rows.append(large)
    return dict(shells=rows, same_grid_opposite_fixed_character_control=True)


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
