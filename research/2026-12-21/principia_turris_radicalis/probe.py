"""Exact controls for the single-deck BBP solenoid; stdlib rational arithmetic."""
from __future__ import annotations

from collections import Counter
from fractions import Fraction as Q
from math import prod
import json

from observational_succ.bbp_natural_carrier import exact_forcing, orbit_prefix

B = 16


def r(n: int) -> Q:
    """The literal four signed poles; also well-defined on negative integers."""
    return Q(4,8*n-7)-Q(2,8*n-4)-Q(1,8*n-3)-Q(1,8*n-2)


def reduced(n: int) -> Q:
    return Q(120*n*n-89*n+16,(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))


def residue(x: Q, bits: int) -> int:
    mod = 1 << bits
    return x.numerator*pow(x.denominator,-1,mod)%mod


def f_residue(n: int, bits: int) -> int:
    """Steady inverse-clock residue; no finite-time approximation assumption."""
    mod = 1<<bits
    return sum(B**j * residue(reduced(n-j),bits)
               for j in range((bits+3)//4))%mod


def signed_history(lo: int, hi: int) -> dict[int,Q]:
    if lo>0 or hi<0:
        raise ValueError("include origin")
    out={0:Q()}
    for n in range(1,hi+1):
        out[n]=B*out[n-1]+r(n)
    for n in range(0,lo,-1):
        out[n-1]=(out[n]-r(n))/B
    return out


def reflected_kernel(t: Q) -> Q:
    return (-4*t**6+2*t**3+t*t+t)/(1-16*t**8)


def reflected_log_derivative(t: Q) -> Q:
    # Q2'/8Q2 - Q1'/8Q1 + 1/4Q2; derivative of the complex log
    # difference divided by a-c is exactly 1/Q2.
    q1=1-2*t*t
    q2=1-2*t+2*t*t
    return (4*t-2)/(8*q2) + (4*t)/(8*q1) + 1/(4*q2)


def character_fill(q: Q) -> dict:
    if not q or (q.denominator & (q.denominator-1)):
        raise ValueError("constant or non-b-primary character")
    u=Q(q)
    chain=[]
    while u.denominator==1:
        u/=B
    a=u
    # q/u is a positive integral b-power (including one).
    while a!=q:
        chain.append(a)
        a*=B
        if abs(a)>abs(q):
            raise ValueError("non-b-primary character")
    if u.denominator==1:
        raise ValueError("deck scalar vanishes")
    return {"u":u,"chain":tuple(chain)}


def evaluate_filling(q: Q) -> dict[Q,int]:
    # (D*-1)chi_u/(e(u)-1) = chi_u because u nonintegral.
    f=character_fill(q)
    terms=Counter({f["u"]:1})
    for x in f["chain"]:
        terms[B*x]+=1
        terms[x]-=1
    return {k:v for k,v in terms.items() if v}


def raw_y(count: int) -> list[Q]:
    """Real circle R/16Z, exact fractions; do not use binary residue as phase."""
    y=Q()
    out=[]
    for n in range(count):
        out.append(y)
        y=(B*y+r(n+1))%B
    return out


def circle_distance(x: Q, circumference: int=B) -> Q:
    z=x%circumference
    return min(z,circumference-z)


def clock_permutation(bits: int, count: int) -> list[int]:
    m=1<<bits
    if count%m:
        raise ValueError("whole source blocks required")
    values=[f_residue(n,bits) for n in range(m)]
    inverse={z:n for n,z in enumerate(values)}
    if len(inverse)!=m:
        raise ArithmeticError("local clock not bijective")
    return [n-n%m+inverse[(values[n%m]+1)%m] for n in range(count)]


def lift_receipt(count: int, depths: tuple[int,...]) -> list[dict]:
    y=raw_y(count)
    out=[]
    for k in depths:
        P=clock_permutation(k,count)
        assert len(set(P))==count
        assert all((f_residue(P[n],k)-f_residue(n,k))%(1<<k)==1
                   for n in range(count))
        error=[circle_distance(y[P[n]]-y[n]-1) for n in range(count)]
        out.append({"bits":k,"N":count,"local_increment":count,
                    "deck_exact":sum(e==0 for e in error),
                    "deck_error_at_most_1_16":sum(e<=Q(1,16) for e in error),
                    "deck_error_at_most_1_4":sum(e<=Q(1,4) for e in error),
                    "max_displacement":max(abs(P[n]-n) for n in range(count))})
    return out


def tail_interval(n: int, eps: Q) -> tuple[Q,Q]:
    """Independent literal source; monotonicity proves geometric tail error."""
    j=0
    lo=Q()
    while True:
        j+=1
        lo+=r(n+j)/B**j
        err=r(n+j+1)/(15*B**j)
        if err<eps:
            return lo,lo+err


def eps_at(n: int) -> Q:
    # Tiny empirical tolerance with positivity and monotonicity margins.
    vals=[Q(1,2**(n+20)),r(max(1,n))/1000,r(n+1)/1000,
          (r(n+1)-r(n+2))/1000]
    if n>=1:
        vals.append((r(n)-r(n+1))/1000)
    if n>=2:
        vals.append((r(n-1)-r(n))/1000)
    return min(vals)


def dyadic_near_prefix(U: Q, K: int, eps: Q) -> Q:
    l,h=tail_interval(K,eps/8)
    target=(U+(l+h)/2)/B**K
    denom=1
    while Q(B**K,denom)>=eps/8:
        denom*=2
    return Q(round(target*denom),denom)


def counterfeit(K: int, count: int, prime_bank: tuple[int,...]) -> dict:
    """Coarsely preserve finite local places, real forcing, exact prefix.
    NOT the authentic source; chosen alpha' is a dyadic rational.
    """
    if not 0<=K<count or 2 not in prime_bank:
        raise ValueError("invalid prefix or modulus bank")
    U=signed_history(0,count)
    V={n:U[n] for n in range(K+1)}
    chosen=dyadic_near_prefix(U[K],K,eps_at(K))
    # For all n>K enforce state-error valuations >= n at each bank prime.
    modulus_base=prod(prime_bank)
    forcing_equal_prefix=True
    exact_local_checks=0
    for n in range(K+1,count+1):
        eps=eps_at(n)
        lo,hi=tail_interval(n,eps/8)
        target=B**n*chosen-(lo+hi)/2
        M=modulus_base**n
        L=1+int(8/eps)
        step=Q(M,1+M*L)
        j=round((target-U[n])/step)
        V[n]=U[n]+step*j
        # Strict enclosing test independent of midpoint rounding.
        assert B**n*chosen-hi-eps<V[n]<B**n*chosen-lo+eps
        delta=V[n]-U[n]
        assert all((delta/M).denominator%p for p in prime_bank)
        assert V[n].denominator%2==1
        exact_local_checks+=len(prime_bank)
    changed=0
    previous=None
    for n in range(1,count+1):
        new=V[n]-B*V[n-1]
        diff=new-r(n)
        if n<=K:
            forcing_equal_prefix &= diff==0
        else:
            assert abs(diff)<Q(1,2**n)
            assert new>0
            changed += diff!=0
        if previous is not None:
            assert new<previous
        previous=new
    last_error=circle_distance(V[count])
    assert (B**count*chosen)%B==0
    assert last_error<Q(1,16)
    return {"prefix":K,"count":count,"prime_bank":list(prime_bank),
            "dyadic_alpha":str(chosen),"exact_prefix":forcing_equal_prefix,
            "changed_later_forcing_steps":changed,
            "local_state_checks":exact_local_checks,
            "all_forcing_positive_decreasing":True,
            "last_real_phase_within_1_16":last_error<Q(1,16)}


def receipt() -> dict:
    U=signed_history(-128,128)
    assert all(r(n)==reduced(n) for n in U)
    assert all(q==s.rational for q,s in
               zip((U[n] for n in range(129)),orbit_prefix(129)))
    apertures=(4,8,16,32,64,128,256,512)
    origin=[{"bits":k,"residue":f_residue(0,k)} for k in apertures]
    assert all(x["residue"]==0 for x in origin)
    checks=0
    for n in U:
        for k in (4,11,37,96):
            assert residue(U[n],k)==f_residue(n,k)
            checks+=1
    assert all(reflected_kernel(Q(n,d))==reflected_log_derivative(Q(n,d))
               for d in (3,5,11,17) for n in range(-2*d,2*d+1)
               if Q(n,d) not in (Q(1,2),Q(-1,2)))
    for q in [Q(i,B**j) for i in range(-128,129) if i
              for j in range(5)]:
        assert evaluate_filling(q)=={q:1}
    return {"zero_residues":origin,"literal_signed_history_checks":checks,
            "source_negative":{"U_minus_1":str(U[-1]),
                               "U_minus_128_abs_below_1_16":abs(U[-128])<Q(1,16)},
            "canonical_lifts":lift_receipt(1024,(4,6,8,10)),
            "counterfeit":counterfeit(8,48,(2,3,5,7,11)),
            "boundary":"Exact finite controls; analytic proofs in TURRIS.md; no pi normality claim."}


if __name__=="__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))
