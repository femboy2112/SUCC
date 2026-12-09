"""Independent exact replay of selected carries and pinned diagram boundaries.

Uses Fraction/integer arithmetic for every assertion. Complex means are optional
finite diagnostics and never certify an asymptotic claim. No pi digits or zeta
zeros enter construction. The zero-word and Hadamard controls change the
initial binary boundary while preserving all odd-prime charge classes.
"""

from collections import Counter
from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
import cmath
import json
import math
import random

BASE = 16
SHELLS = (16, 32, 64, 127, 256, 512)


def forcing(n):
    return (Fraction(60, 8*n-7)-Fraction(30, 8*n-4)
            -Fraction(15, 8*n-3)-Fraction(15, 8*n-2))


def vp(n, p):
    if n == 0:
        return math.inf
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def projected_numerator(x, p, depth):
    """The p-primary charge numerator on the common p**depth carrier."""
    m = p**depth
    y = m*x
    assert gcd(y.denominator, p) == 1
    return (y.numerator*pow(y.denominator, -1, m)) % m if m > 1 else 0


def phase(x):
    return cmath.exp(2j*math.pi*float(x % 1))


def digest_q(x):
    return sha256(f"{x.numerator}/{x.denominator}".encode()).hexdigest()


def main():
    counts = Counter()
    states = [Fraction(0)]
    scaled = [Fraction(0)]
    for n in range(1, 2*max(SHELLS)+2):
        states.append(BASE*states[-1]+forcing(n))
        scaled.append(scaled[-1]+forcing(n)/BASE**n)
        assert states[-1] == scaled[-1]*BASE**n
        counts['independent_source_recurrence_vs_sum'] += 1

    shell_reports = []
    mutations = {'dropped_integer_carry': None,
                 'dropped_diagram_boundary': None,
                 'wrong_current_orientation': None}
    for B in SHELLS:
        N = 2*B+1
        a, q = states[N].numerator, states[N].denominator
        assert q % 2 == 1
        Q = 1
        for p in (3, 5):
            Q *= p**vp(q, p)
        E = q//Q
        c = a*pow(E, -1, Q) % Q if Q > 1 else 0
        u = a*pow(Q, -1, E) % E if E > 1 else 0
        z = (a-c*E-u*Q)//q
        assert states[N] == z+Fraction(c,Q)+Fraction(u,E)
        S = BASE**B
        w = (z+c*pow(Q,-1,S)) % S
        counts['terminal_CRT_split'] += 1
        p_seq = [Fraction(c, Q)]
        f_seq = [Fraction(0)]
        z_seq = [Fraction(c, Q)]
        carries = [0]
        for t in range(1, B+1):
            d = BASE**t
            P = Fraction(c*pow(d,-1,Q) % Q,Q)
            F = Fraction(w % d,d)
            Z = (P+F) % 1
            C = (P+F).__floor__()
            assert (states[N]/d-Z-Fraction(u,E*d)) % 1 == 0
            assert F == (f_seq[-1]+(w//BASE**(t-1)) % BASE)/BASE
            aa = BASE*P-p_seq[-1]
            ff = BASE*F-f_seq[-1]
            zz = BASE*Z-z_seq[-1]
            assert all(v.denominator == 1 and 0 <= v < BASE for v in (aa,ff,zz))
            assert aa+ff+carries[-1] == zz+BASE*C
            for h in (1, 7, 16):
                assert (h*(P+F-Z)).denominator == 1
                counts['integer_harmonic_carry_invisible'] += 1
            if aa+ff != zz and mutations['dropped_integer_carry'] is None:
                mutations['dropped_integer_carry'] = {
                    'B':B,'t':t,'a':int(aa),'f':int(ff),'z':int(zz),
                    'incoming':carries[-1],'outgoing':C}
            p_seq.append(P); f_seq.append(F); z_seq.append(Z); carries.append(C)
            counts['reverse_digit_and_vertex'] += 1
            for ell in (1,2,4,8):
                if ell <= t:
                    block = (w//BASE**(t-ell)) % BASE**ell
                    trunc = Fraction(block,BASE**ell)
                    assert F-trunc == f_seq[t-ell]/BASE**ell
                    assert 0 <= F-trunc < Fraction(1,BASE**ell)
                    counts['finite_memory_error_identity'] += 1

        # A binary initial-boundary shift changes w arbitrarily and leaves
        # every odd-prime primary charge unchanged, at every clock.
        w_lock = c*pow(Q,-1,S) % S
        k = (w_lock-w) % S
        shifted_terminal = states[N]+k
        shifted_z = z+k
        seed = Fraction(k,BASE**N)
        assert shifted_terminal.denominator == q and shifted_z % S == 0
        assert (shifted_z+c*pow(Q,-1,S)) % S == w_lock
        assert shifted_terminal.numerator*pow(E,-1,Q) % Q == c
        assert shifted_terminal.numerator*pow(Q,-1,E) % E == u
        for n in (0,1,B,N-1,N):
            diff = BASE**n*seed
            assert diff.denominator & (diff.denominator-1) == 0
            for p in (3,5,7,11,17,31):
                assert diff.denominator % p != 0
                counts['binary_alias_odd_integrality'] += 1
        locked_phases=[]
        for t in range(1,B+1):
            F = Fraction(w_lock % BASE**t,BASE**t)
            Z = (p_seq[t]+F) % 1
            assert Z == Fraction(c,Q*BASE**t)
            assert 0 <= Z < Fraction(1,BASE**t)
            locked_phases.append(Z)
            counts['all_odd_charge_preserving_lock'] += 1
        H = max(1,isqrt(B))
        for row in range(B//H):
            start=row*H
            for j in range(1,H+1):
                block=(w//BASE**start) % BASE**j
                assert f_seq[start+j] == (f_seq[start]+block)/BASE**j
                counts['rectangular_exact_row_transfer'] += 1
        shell_reports.append({
            'B':B,'N':N,'primary_modulus':Q,
            'terminal_fraction_sha256':digest_q(states[N]),
            'word_sha256':sha256(str(w).encode()).hexdigest(),
            'binary_alias_seed_sha256':digest_q(seed),
            'floating_diagnostics':{
                str(h):{'actual_grouped_mean_abs':abs(sum(phase(h*t) for t in z_seq[1:])/B),
                        'binary_alias_mean_abs':abs(sum(phase(h*t) for t in locked_phases)/B)}
                for h in (1,7,16)},
            'exact_lock_mean_deviation_bound_divided_by_2pi_h':str(Fraction(1,(BASE-1)*B))})

    # A single reverse-digit recurrence can encode arbitrary sign matrices
    # at separated times; low local register count does not bound matrix rank.
    size=8
    spacing=6
    signs=[[(-1)**((i&j).bit_count()) for j in range(size)] for i in range(size)]
    for i in range(size):
        for k in range(size):
            assert sum(signs[i][j]*signs[k][j] for j in range(size)) == (size if i==k else 0)
            counts['Hadamard_full_rank_exact_gram'] += 1
    desired_word=0
    for r,sgn in enumerate(sum(signs,[]),1):
        desired_word += (0 if sgn==1 else 8)*BASE**(spacing*r-1)
    previous=Fraction(0)
    for r,sgn in enumerate(sum(signs,[]),1):
        F=Fraction(desired_word % BASE**(spacing*r),BASE**(spacing*r))
        target=Fraction(0 if sgn==1 else 1,2)
        assert F-target == previous/BASE**spacing
        assert 0 <= F-target < Fraction(1,BASE**spacing)
        previous=F
        counts['arbitrary_word_guarded_embedding'] += 1

    # Exact local-p source diagrams on a finite common conductor. Charge
    # conservation is checked by integer exponent comparison, no trig.
    rng=random.Random(20261209)
    diagram_rows=[]
    for p,N in ((3,16),(5,20),(7,20),(11,24)):
        increments=[forcing(n)/BASE**n for n in range(1,N+1)]
        depth=max(vp(v.denominator,p) for v in increments)
        modulus=p**depth
        if modulus==1:
            continue
        shifts=[projected_numerator(v,p,depth) for v in increments]
        xs=[0]
        for t,s in enumerate(shifts,1):
            xs.append((xs[-1]+s)%modulus)
            assert xs[-1] == projected_numerator(scaled[t],p,depth)
            counts['local_current_vs_full_fraction'] += 1
        for fixture in range(40):
            external=[rng.randrange(-3,4) for _ in range(N+1)]
            initial=rng.randrange(modulus)
            states_local=[(x+initial)%modulus for x in xs]
            charge=sum(external)
            lines=[sum(external[r:]) for r in range(1,N+1)]
            for r in range(N):
                future=lines[r+1] if r+1<N else 0
                assert lines[r]-future==external[r+1]
                counts['diagram_vertex_charge_balance'] += 1
            direct=sum(k*x for k,x in zip(external,states_local))%modulus
            folded=(initial*charge+sum(s*j for s,j in zip(shifts,lines)))%modulus
            assert direct==folded
            counts['pinned_diagram_contraction'] += 1
            eps=[rng.randrange(modulus) for _ in range(N+1)]
            shifts2=[(s+eps[r+1]-eps[r])%modulus for r,s in enumerate(shifts)]
            moved=((initial+eps[0])*charge+sum(s*j for s,j in zip(shifts2,lines)))%modulus
            assert moved==(direct+sum(k*a for k,a in zip(external,eps)))%modulus
            counts['local_gauge_boundary_identity'] += 1
            dropped=sum(s*j for s,j in zip(shifts,lines))%modulus
            if direct!=dropped and mutations['dropped_diagram_boundary'] is None:
                mutations['dropped_diagram_boundary']={'p':p,'depth':depth,'fixture':fixture,
                    'initial':initial,'net_external_charge':charge,
                    'pinned_exponent':direct,'boundary_deleted_exponent':dropped}
            reversed_current=(initial*charge-sum(s*j for s,j in zip(shifts,lines)))%modulus
            if direct!=reversed_current and mutations['wrong_current_orientation'] is None:
                mutations['wrong_current_orientation']={'p':p,'depth':depth,'fixture':fixture,
                    'pinned_exponent':direct,'reversed_exponent':reversed_current}
            # Haar initial averaging only depends on net external charge.
            orbit=Counter((s*charge)%modulus for s in range(modulus))
            divisor=gcd(charge,modulus)
            assert len(orbit)==modulus//divisor
            assert set(orbit.values())=={divisor}
            assert set(orbit)==set(range(0,modulus,divisor))
            counts['Haar_boundary_character_projector'] += 1
        diagram_rows.append({'p':p,'depth':depth,'modulus':modulus,'N':N,'fixtures':40})

    assert all(mutations.values())
    result={'parent_commit':'64c01df4be0608e41989d6b3e8d4a0913256282a',
            'method':'independent Fraction and integer residue/exponent replay',
            'exact_counts':dict(counts),'shells':shell_reports,'diagrams':diagram_rows,
            'mutation_receipts':mutations,
            'scope':'Finite checks; no selected asymptotic estimate or physical force law. Floating means are diagnostics. The alias changes the zero binary boundary.'}
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
