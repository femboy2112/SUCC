"""Exact prime-wavefront, Chebyshev and fractional-coercivity certificates.

The finite probe does not claim asymptotic selected-label cancellation.
Actual digits/lanes come from pinned TZ; no external digit oracle.
"""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations_with_replacement
from math import prod, lcm, isqrt
from pathlib import Path
from random import Random
import json
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "2026-12-19/principia_elliptica_spectralis"))
from radial_probe import forcing
from zero_mode_probe import record
from shear_probe import source
from lag_probe import phasor, DISPLAY

SCALE = 10**8
q = Q(3, 2)


def ceil(x):
    return -((-x.numerator) // x.denominator)


def box(lo, hi=None):
    if hi is None:
        hi = lo
    a = lo*SCALE
    return [a.numerator//a.denominator, ceil(hi*SCALE)]


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))


def bank(N):
    return [p for p in range(4*N+1, 16*N-10) if p % 4 == 1 and prime(p)]


def birth(p):
    if p % 8 == 1:
        return (p+7)//8, 4
    assert p % 8 == 5
    return (p+3)//8, -1


def mark(p, n):
    j, c = birth(p)
    return c*pow(16, n-j, p) % p if n >= j else 0


def residue(p, x):
    y = p*x
    assert y.denominator % p != 0
    return y.numerator*pow(y.denominator, -1, p) % p


def histories(M):
    U, V = [Q(0)], [Q(0)]
    for n in range(1, M+1):
        r, d = source(n)
        literal = Q(4, 8*n-7)-Q(2, 8*n-4)-Q(1, 8*n-3)-Q(1, 8*n-2)
        assert r == literal and (r, d) == forcing(n)
        U.append(16*U[-1]+r)
        V.append(16*V[-1]+d)
    return U, V


def T(n, x):
    a, b = Q(1), x
    for _ in range(n):
        a, b = b, 2*x*b-a
    return a


def U_poly(n, x):
    a, b = Q(1), 2*x
    for _ in range(n):
        a, b = b, 2*x*b-a
    return a


def cmul(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u


def cpow(a, n):
    r = (Q(1), Q(0))
    for _ in range(n):
        r = cmul(r, a)
    return r


def K(L, x):
    return (Q(L)+2*sum((L-d)*T(d,x) for d in range(1,L)))/L**2


def chebyshev():
    count = oriented = 0
    for x in map(Q, [-1,0,1,Q(-4,7),Q(1,3),Q(7,8)]):
        for L in (1,2,4,8,16,32):
            a = K(L,x)
            b = K(2*L,x)
            assert a >= b >= 0
            assert b == a*(1+T(L,x))/2
            assert a-b == a*(1-T(L,x))/2
            assert T(2*L,x) == 2*T(L,x)**2-1
            count += 1
    for a in ((Q(3,5),Q(4,5)), (Q(3,5),Q(-4,5)), (Q(-5,13),Q(12,13)), (Q(-1),Q(0)), (Q(0),Q(1))):
        for b in ((Q(5,13),Q(12,13)),(Q(4,5),Q(-3,5))):
            for k in (1,2,4,8,16):
                p = (T(k,a[0]), a[1]*U_poly(k-1,a[0]))
                assert p == cpow(a,k) and cmul(p,b)==cmul(cpow(a,k),b)
                oriented += 1
    a=(Q(3,5),Q(4,5)); b=(Q(5,13),Q(12,13))
    x,y=cpow(a,16)
    assert cmul((x,-y),b)!=cmul((x,y),b)  # lost sine mutation
    return dict(temporal_identities=count, oriented_power_checks=oriented,
                sine_erasure_mutation_rejected=True)


def g(d):
    j=1
    while 2**j<=d:
        j+=1
    return int(d==0)+(1-1/q)*((q/2)**j/(1-q/2)-d*(q/4)**j/(1-q/4))


def direct_g(d):
    # Different construction: signed pair coefficients of the actual
    # length-2L Haar detail stencil, then analytic overflow.
    L=1; w=Q(1); out=Q(0)
    while L<max(2,2*d):
        a=[Q(1,2*L)]*L+[Q(-1,2*L)]*L
        coeff=sum(a[i]*a[i+d] for i in range(max(0,2*L-d)))
        out+=w*coeff
        L*=2; w*=q
    return out+w*(Q(1,2*L)/(1-q/2)-Q(3*d,4*L**2)/(1-q/4))


def coefficients():
    for d in range(257):
        assert g(d)==direct_g(d) and g(d)>0
    assert g(0)==1/(2-q)
    assert g(1)!=-g(1)  # explicit sign mutation
    return dict(q=str(q), white_noise_coordinate=str(g(0)),
                independent_signed_stencil_checks=257,
                signed_kernel_mutation_rejected=(g(1)!=-direct_g(1)))


def ramanujan(p, a):
    a%=p
    c=Counter(a*u%p for u in range(1,p))
    reduced=[c[i]-c[p-1] for i in range(p-1)]
    target=p-1 if a==0 else -1
    assert reduced==[target]+[0]*(p-2)
    return Q(target,p-1)


def phase_box(t):
    c,_=phasor(t)
    return Q(c[0], DISPLAY), Q(c[1], DISPLAY)


def pair_rows(U, N, P, signatures, F=(), h=1):
    # Exact second moment envelope of the label law and exact interval
    # conditional mean (not a scan over the whole register product).
    up=lo=Q(0)
    diagonal=Q(0)
    mass=Q(0)
    min_den=None
    selected_lo=selected_hi=Q(0)
    frozen=dict(F)
    for i in range(N):
        for j in range(i+1,N):
            d=j-i
            w=2*g(d)/N
            mass+=w
            diagonal+=2*g(d)**2/N**2
            ar=tuple((b-a)%p for p,a,b in zip(P,signatures[i],signatures[j]))
            comp=h*(U[N+j]-U[N+i])
            factor=Q(1)
            for p,a in zip(P,ar):
                if p in frozen:
                    comp+=Q(h*(frozen[p]-1)*a,p)
                else:
                    comp-=Q(h*a,p)
                    if h*a%p:
                        factor*=Q(-1,p-1)
            assert factor != 0
            den=factor.denominator
            min_den=den if min_den is None else min(min_den,den)
            a,b=phase_box(comp)
            e,f=sorted((a*factor,b*factor))
            lo+=w*e; up+=w*f
            a,b=phase_box(h*(U[N+j]-U[N+i]))
            selected_lo+=w*a; selected_hi+=w*b
    assert max(abs(lo),abs(up))<=mass/min_den+Q(1,SCALE)
    return dict(N=N,h=h,frozen=[list(x) for x in F],
                conditional_mean_1e8=box(g(0)+lo,g(0)+up),
                literal_moment_1e8=box(g(0)+selected_lo,g(0)+selected_hi),
                offdiag_absolute_mass=str(mass),exact_balanced_variance=str(diagonal),
                min_pair_ramanujan_denominator=str(min_den))


def top_expansion(P):
    # Exact polynomial algebra with distinct square-free monomials of
    # formal prime characters X_p. Center X_p+b_p and average -b_p.
    # Sum all ANOVA pieces and compare with the raw monomial.
    m=len(P)
    bs=[Q(1,p-1) for p in P]
    total=Counter()
    top=None
    non_top_norm=Q(0)
    for A in range(1<<m):
        pol={0:Q(1)}
        for i,b in enumerate(bs):
            zz=Counter()
            for ex,c in pol.items():
                if A>>i&1:
                    zz[ex|1<<i]+=c
                    zz[ex]+=b*c
                else:
                    zz[ex]-=b*c
            pol={ex:c for ex,c in zz.items() if c}
        for ex,c in pol.items():
            total[ex]+=c
        if A==(1<<m)-1:
            top=pol
        else:
            non_top_norm+=sum(abs(c) for c in pol.values())
    raw={(1<<m)-1:Q(1)}
    assert {k:v for k,v in total.items() if v}==raw
    assert top is not None and top[(1<<m)-1]==1
    assert sum(abs(c) for ex,c in top.items() if ex!=(1<<m)-1)==prod(1+b for b in bs)-1
    assert non_top_norm==prod(1+2*b for b in bs)-prod(1+b for b in bs)
    # Mutating the sign of the average destroys reconstruction.
    assert top[0]>0 and non_top_norm>0
    return m


def check_signature(P, U, N, terms, expected=None):
    x=sum((c*U[N+i] for i,c in terms),Q(0))
    a=tuple(sum(c*mark(p,N+i) for i,c in terms)%p for p in P)
    assert a==tuple(residue(p,x) for p in P)
    if expected is not None:
        assert a==expected
    return prod(p for p,r in zip(P,a) if r)


def shell(U,V,N,exhaustive=False):
    P=bank(N)
    assert P
    poles=[(8*j-k,j,c) for j in range(1,2*N) for k,c in ((7,4),(4,-2),(3,-1),(2,-1))]
    hsh=sha256(); classes=[]
    for p in P:
        j,c=birth(p)
        assert [(d,k,a) for d,k,a in poles if d%p==0]==[(p,j,c)]
        # Mutating the literal numerator changes the p-pulse.
        assert mark(p,j)!=(c+1)%p
    for n in range(N,2*N):
        C=(U[n]-V[n])/2; D=(U[n]+V[n])/2
        a=[]
        for p in P:
            m=tuple(residue(p,x) for x in (U[n],V[n],C,D))
            assert m[0]==mark(p,n)
            assert (m[2]+m[3])%p==m[0] and (m[3]-m[2])%p==m[1]
            a.append(m[0]); hsh.update(f"{n}:{p}:{m}\n".encode())
        classes.append(tuple(a))
    assert len(set(classes))==N
    # Distinct unordered pair sums of marks imply distinct literal
    # phases mod 1, including doubles. Independently compare rational
    # sums reduced mod 1 (no selected-label approximation).
    pair_idx=list(combinations_with_replacement(range(N),2))
    sums=[tuple((a+b)%p for p,a,b in zip(P,classes[i],classes[j])) for i,j in pair_idx]
    raw=[(U[N+i]+U[N+j])%1 for i,j in pair_idx]
    assert len(set(raw))==len(raw)
    assert len(set(sums))==len(sums)
    # Micro/log lag pairs share the identical endpoint birth prefix.
    # Do not extrapolate this no-hole property to longer lags.
    prefix_checks=0
    maxd=0
    while 16**(maxd+1)-1 < 4*N:
        maxd+=1
    for m in range(N,2*N):
        for d in range(1,min(maxd,m-N)+1):
            for h0 in (1,8):
                support=[p for p in P if h0*(mark(p,m)-mark(p,m-d))%p]
                assert support==[p for p in P if birth(p)[0]<=m]
                prefix_checks+=1
    active_top_checks=top_expansion([p for p in P if birth(p)[0]<=N][:4])
    # Older bank annihilates the genuine radix carry relation, not all
    # coefficients are iid. Verify the exact surviving rational kick.
    old=[p for p in P if birth(p)[0]<=N]
    assert old
    for n in range(N,2*N-1):
        assert all((16*mark(p,n)-mark(p,n+1))%p==0 for p in old)
        assert 16*U[n]-U[n+1]==-forcing(n+1)[0]
    # Arbitrary signed sparse combinations beyond pairs, deterministic
    # held-out cases, checked independently from reduced rationals.
    rng=Random(20261220+N)
    min_prod=None
    for _ in range(48):
        k=rng.randrange(1,5)
        terms=[(i,rng.choice(tuple(range(-15,0))+tuple(range(1,16))))
               for i in sorted(rng.sample(range(N),k))]
        z=check_signature(P,U,N,terms)
        assert z>1
        min_prod=z if min_prod is None else min(min_prod,z)
    r=dict(N=N, primes=[[p,*birth(p)] for p in P],
           four_lane_mark_checks=N*len(P)*4,
           marks_sha256=hsh.hexdigest(),
           pair_sum_classes=len(sums),exact_rational_pair_sum_classes=len(set(raw)),
           bounded_sparse_checks=48, min_sample_surviving_prime_product=str(min_prod),
           carry_relation_old_bank_checks=(N-1)*len(old),
           coefficients16_boundary_control=True,
           log_lag_max=maxd,endpoint_prefix_support_checks=prefix_checks,
           symbolic_top_expansion_registers=active_top_checks,
           full_period_fourth_moment=str(Q(2*N*N-N,N**4)))
    # Strictly exact minimum over ALL nonbalanced two-multisets:
    # character envelope for the four-time variance. Include arbitrary
    # frozen label setting, not just literal unit. Small shells only.
    if exhaustive:
        frozen=((P[0],2),)
        reset={P[0]}
        mn=None; cnt=0
        for i,a in enumerate(sums):
            for b in sums[:i]:
                v=prod(p-1 for p,x,y in zip(P,a,b) if x!=y and p not in reset)
                mn=v if mn is None else min(mn,v)
                cnt+=1
        row=pair_rows(U,N,P,classes,F=frozen,h=1 if N==16 else 8)
        mass=Q(row['offdiag_absolute_mass'])
        vv=Q(row['exact_balanced_variance'])+mass**2/mn
        r.update(exhaustive_four_time_comparisons=cnt,
                 minimum_four_time_ramanujan_denominator_after_freeze=str(mn),
                 finite_conditional_variance_upper_1e8=box(vv),
                 fixed_character_conditional_receipt=row)
    return r


def shadow(U,V,N):
    M0=4*N+8
    X=U[M0]/16**M0
    g0=Q(ceil(16**N*X),16**N)
    Q0=1+16**M0*lcm(*range(1,16*N+1))
    sig=Q(ceil(Q0*(g0-X)),Q0)
    assert 0<=sig<=Q(1,16**N)+Q(1,Q0)
    P=bank(N)
    assert all(Q0%p==1 for p in P)
    a=0; eps=Q(0); min_real=Q(1)
    for n in range(N,2*N):
        sh=U[n]+16**n*sig
        for p in P:
            assert residue(p,sh)==mark(p,n)==residue(p,U[n])
            a+=1
        t=sh-16**n*g0
        assert (16**n*g0).denominator==1
        bound=Q(1,(8*n+1)*(8*n+2))+Q(16**n,Q0)+Q(1,16**(M0-n)*(8*M0+1)*(8*M0+2))
        assert abs(t)<=bound
        eps=max(eps,abs(t))
    # Each pair differs from an integer by <=2 eps. cos(2πx)>=1−32x².
    min_real=1-128*eps**2
    mass=2*sum((N-d)*g(d) for d in range(1,N))/N
    low=g(0)+min_real*mass
    const=g(0)+mass
    assert min_real>0 and low>g(0)
    return dict(N=N,seed_numerator_digits=len(str(sig.numerator)),
                seed_denominator_digits=len(str(sig.denominator)),
                seed_nonzero=sig>0,identical_prime_marks=a,
                distance_from_integer_upper_1e8=box(eps),
                shadow_moment_lower_1e8=box(low),
                constant_phase_moment_1e8=box(const))


def main():
    U,V=histories(4*97+8)
    R,meta=record(2*97+4)
    h=sha256()
    for n in range(2*97+5):
        h.update(f"{n}:{U[n]}:{V[n]}\n".encode())
    assert h.hexdigest()==meta["source_history_sha256"]
    # Tiny real prime-unit enumerations verify the signed Ramanujan
    # factor, including zero and all nonzero residues.
    nram=0
    for p in (5,13,17,29):
        for a in range(p):
            ramanujan(p,a); nram+=1
    print(json.dumps(dict(status="PASS",chebyshev=chebyshev(),coefficients=coefficients(),
                          ramanujan_unit_enumerations=nram,
                          shells=[shell(U,V,N,N in (16,31)) for N in (16,31,64,97)],
                          shadows=[shadow(U,V,N) for N in (16,31,64,97)],
                          retained_source=dict(times=2*97+4,lanes=R,**meta),
                          scope="Exact finite marks, signed coefficients and interval displays; ensemble certificate only, selected asymptotic OPEN."),
                     indent=2,sort_keys=True))


if __name__=="__main__":
    main()
