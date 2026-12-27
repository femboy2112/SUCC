"""Exact finite checks of realization, marked quotient and native BBP transport."""
from fractions import Fraction
from itertools import product
import json
import random

from observational_succ.duck_bbp import lifted_orbit, tail_interval


def digit(n, a):
    return (n >> a) & 1


def ell(n):
    return max(0, n.bit_length()-1)


def addressed(n, halts_by):
    a = ell(n)
    return a if halts_by(a) else n


def local_fiber(a, halts_by):
    # Complete finite candidate bound from RDD-05, not a cutoff heuristic.
    candidates = {a, *range(2**a, 2**(a+1))}
    if a == 0:
        candidates.add(0)
    return tuple(n for n in sorted(candidates) if addressed(n, halts_by) == a)


def profile(a, halts_by):
    f = local_fiber(a, halts_by)
    values = sorted({digit(n, a) for n in f})
    return (int(1 not in values), int(0 in values)), f


def formula(a, T):
    return int(T is None or a < T), int(T is None or a < 2**T)


def pair(T):
    if T is None:
        return {"halt": None, "status": "virtual", "both": "-1"}
    D = 2**T-1
    S = 2**(2**T)-1
    c = D
    bounded = lambda a: T <= a
    if addressed(D, bounded) != c or addressed(S, bounded) != c:
        raise AssertionError("address mismatch")
    if (digit(D,c), digit(S,c)) != (0,1):
        raise AssertionError("orientation mismatch")
    return {"halt": T, "minus": D, "plus_bit_length": S.bit_length(),
            "common_address": c, "values": [0,1],
            "plus_low16": S % 2**16}


def ordinal_prefix(digits, base=2):
    r = 0
    result = [0]
    for a, v in enumerate(digits):
        if not 0 <= v < base:
            raise ValueError("digit outside base")
        r += v*base**a
        result.append(r)
    return result


def marked(n, k, H):
    return n % 2**k, n if n <= H else None


def restrict(mark, k, H):
    r, n = mark
    return r % 2**k, n if n is not None and n <= H else None


def successor(mark, k, H):
    r, n = mark
    return (r+1) % 2**k, n+1 if n is not None and n+1 <= H else None


def exact_candidates(r, k, H):
    return tuple(range(r, H+1, 2**k))


def marked_reports(k, H):
    # All isolated actual marks up to H, and full escaped residues.
    return {(n % 2**k,n) for n in range(H+1)} | {(r,None) for r in range(2**k)}


def periodic_value(mask, k, n):
    return bool((mask >> (n % 2**k)) & 1)


def predicate(rep, k, n):
    mask, patch = rep
    return periodic_value(mask,k,n) ^ (n in patch)


def boolean_combine(left, right, k, op):
    """Canonical periodic part plus exactly the changed finite bits."""
    m, p = left
    l, q = right
    mask = sum(int(op(periodic_value(m,k,a), periodic_value(l,k,a))) << a
               for a in range(2**k))
    patch = frozenset(x for x in p|q
                      if op(predicate(left,k,x), predicate(right,k,x))
                      != periodic_value(mask,k,x))
    return mask, patch


def literal_force(n):
    return (Fraction(4,8*n-7)-Fraction(2,8*n-4)
            -Fraction(1,8*n-3)-Fraction(1,8*n-2))


def polynomial_force(n):
    return Fraction(120*n*n-89*n+16,(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))


def mod_q(x, k):
    q = 2**k
    if x.denominator % 2 == 0:
        raise ValueError("not 2-adically integral")
    return (x.numerator * pow(x.denominator,-1,q)) % q


def F_mod(n, k, *, literal=True):
    if k == 0:
        return 0
    fn = literal_force if literal else polynomial_force
    return sum(16**j * mod_q(fn(n-j), k)
               for j in range((k+3)//4)) % 2**k


def inverse_lift(y, k):
    r = 0
    out = [r]
    for j in range(1,k+1):
        roots = [n for n in (r,r+2**(j-1)) if F_mod(n,j)==y%2**j]
        if len(roots) != 1:
            raise AssertionError(("inverse isometry",y,j,roots))
        r = roots[0]
        out.append(r)
    return out


def rational_realization(y):
    if y < 0:
        return None
    n, u = 0, Fraction()
    while u < y:
        n += 1
        u = 16*u+literal_force(n)
    return n if u == y else None


def run():
    # Full fibers independently enumerated in a larger finite window.
    profiles = 0
    raw_profiles=[]
    for T in (*range(10), None):
        halts = lambda a: T is not None and T<=a
        for a in range(9):
            d, fiber = profile(a,halts)
            full = tuple(n for n in range(2**(a+1)+22) if addressed(n,halts)==a)
            if full!=fiber or d!=formula(a,T):
                raise AssertionError(("fiber/profile",T,a,d,fiber))
            profiles += 1
            raw_profiles.append({"halt":T,"address":a,"values":d,"fiber":fiber})
    halt_pairs = [pair(T) for T in (*range(9),12,None)]
    # Hostile omitted identity candidate after bounded halting has begun.
    h = lambda a: a>=2
    values, fiber = profile(3,h)
    mutated_plus = int(any(digit(n,3)==0 for n in fiber if n!=3))
    if values[1]!=1 or mutated_plus!=0:
        raise AssertionError("identity-fiber mutation not discriminating")

    ordinals = {}
    for base in (2,3,16):
        r=ordinal_prefix([base-1]*12,base)
        if r!=[base**k-1 for k in range(13)]:
            raise AssertionError("all-ones prefix")
        ordinals[str(base)]=r
    plateau = ordinal_prefix([1]+[0]*24+[1])
    if plateau[-2]!=1 or plateau[-1]!=1+2**25:
        raise AssertionError("plateau")
    for b in range(2,6):
        for H in (0,1,10,17):
            k=0
            while b**k<=H: k+=1
            for residue in range(b**k):
                if sum(n%b**k==residue for n in range(H+1))>1:
                    raise AssertionError("support uniqueness")
    # Finite Cantor product interleaving and explicit inverse.
    for x in product((0,1),repeat=3):
        for y in product((0,1),repeat=3):
            z=tuple(v for pair_ in zip(x,y) for v in pair_)
            if (z[::2],z[1::2]) != (x,y):
                raise AssertionError("interleaving")
    # Binary endpoint seam: .100.. and .011.. both approach exactly 1/2.
    seam=[str(Fraction(1,2)-sum((Fraction(1,2**i) for i in range(2,k+1)),Fraction()))
          for k in range(2,8)]

    bonds=0
    for k in range(1,5):
        for H in (0,1,3,8):
            full=marked_reports(k,H)
            if {a for a,_ in full}!=set(range(2**k)):
                raise AssertionError("support")
            image={successor(z,k,H) for z in full}
            if image != full-{(0,0)}:
                raise AssertionError("rooted origin seam")
            for k2 in range(k+1):
                for H2 in range(H+1):
                    if {restrict(z,k2,H2) for z in full}!=marked_reports(k2,H2):
                        raise AssertionError("bond not surjective")
                    for z in full:
                        if restrict(successor(z,k,H),k2,H2)!=successor(restrict(z,k2,H2),k2,H2):
                            raise AssertionError("successor naturality")
                        if restrict(restrict(z,k2,H2),0,0)!=restrict(z,0,0):
                            raise AssertionError("bond composition")
                        bonds+=1
            for r in range(2**k):
                # Escaping lift always possible, independent of whether least representative is actual.
                high=r+2**k*(H+1)
                if marked(high,k,H)!=(r,None):
                    raise AssertionError("escaping lift")
    # Periodic part plus finite modifications, exact quotient homomorphism.
    k=2
    patches=[frozenset(n for n in range(3) if (p>>n)&1) for p in range(8)]
    reps=[(m,p) for m in range(2**(2**k)) for p in patches]
    signatures={tuple(predicate(r,k,n) for n in range(12)) for r in reps}
    if len(signatures)!=len(reps):
        raise AssertionError("finite periodic/patch uniqueness")
    boolean_cases=0
    for a in reps:
        for b in reps:
            for op in (lambda x,y:x and y,lambda x,y:x or y,lambda x,y:x^y):
                c=boolean_combine(a,b,k,op)
                if any(predicate(c,k,n)!=op(predicate(a,k,n),predicate(b,k,n)) for n in range(12)):
                    raise AssertionError("Boolean combination")
                if any(periodic_value(c[0],k,n)!=op(periodic_value(a[0],k,n),periodic_value(b[0],k,n)) for n in range(4)):
                    raise AssertionError("periodic quotient")
                boolean_cases+=1
    # Local minimum sections split each projection but need not commute.
    section_defects=[]
    for k in range(8):
        r0=2**k-1
        r1=2**(k+1)-1
        if r1%2**k!=r0 or r1-r0!=2**k:
            raise AssertionError("minimum section defect")
        section_defects.append([k,r0,r1,r1-r0])
    support_counts=[]
    for k,L in ((1,3),(2,5),(4,7),(6,3)):
        q=2**k
        pairs={(F_mod(n,k),n//q) for n in range(L*q)}
        if pairs!={(y,j) for y in range(q) for j in range(L)}:
            raise AssertionError("native support factorization")
        support_counts.append({"k":k,"L":L,"joint_count":len(pairs),
                               "report_count":q,"fiber_count":L})
    # Native BBP independent exact forward, backward formula and full permutations.
    residue_cases=0
    for k in range(1,9):
        q=2**k
        u=0
        observed=[]
        for n in range(q):
            if F_mod(n,k)!=u or F_mod(n,k,literal=False)!=u:
                raise AssertionError(("native forward/backward",n,k))
            observed.append(u)
            u=(16*u+mod_q(polynomial_force(n+1),k))%q
            residue_cases+=1
        if len(set(observed))!=q:
            raise AssertionError("permutation")
        if F_mod(-1,k)!=mod_q(Fraction(-1,21),k):
            raise AssertionError("negative neighbor")
    rng=random.Random(20261224)
    holdout=0
    for k in (9,16,24,41,64):
        for _ in range(12):
            n=rng.randrange(2**k)
            y=F_mod(n,k)
            if y!=F_mod(n,k,literal=False) or inverse_lift(y,k)[-1]!=n:
                raise AssertionError(("lift",n,k))
            holdout+=1
    special={}
    for name,y in (("ordinal_minus1",Fraction(-1,21)),("state_minus1",Fraction(-1)),("origin",Fraction(0))):
        trace=inverse_lift(mod_q(y,32),32)
        if name=="ordinal_minus1" and trace!=[2**k-1 for k in range(33)]:
            raise AssertionError("native -1 ordinal")
        if name=="origin" and any(trace):
            raise AssertionError("origin")
        special[name]=trace
    if F_mod(1,6)==1 or F_mod(-1,3)==(-1)%8:
        raise AssertionError("arithmetic/ordinal coordinate mutation not separated")
    marks=[]
    for n in range(1,18):
        u=lifted_orbit(n)
        if rational_realization(u)!=n or u<Fraction(47,15)*16**(n-1):
            raise AssertionError("proper real mark")
        if rational_realization((u+lifted_orbit(n+1))/2) is not None:
            raise AssertionError("false rational realization")
        if F_mod(n,18)!=mod_q(u,18):
            raise AssertionError("exact rational source mark")
        poles=(Fraction(4,8*n-7),Fraction(-2,8*n-4),
               Fraction(-1,8*n-3),Fraction(-1,8*n-2))
        if sum(poles)!=literal_force(n):
            raise AssertionError("signed lanes")
        low,high=tail_interval(n,3)
        marks.append({"n":n,"U":str(u),"floor":str(u.numerator//u.denominator),
                      "denominator":str(u.denominator),"remainder":str(u.numerator%u.denominator),
                      "signed_poles":[str(z) for z in poles],
                      "future_tail_interval_3":[str(low),str(high)]})
    if rational_realization(Fraction(-1,21)) is not None:
        raise AssertionError("virtual rational")
    # Halting diagonals in actual arithmetic coordinates, only finite prefixes.
    transported=[]
    for T in (0,1,3,5,12,None):
        minus=[]
        plus=[]
        for k in (1,4,8,16,24):
            for arr,L in ((minus,T),(plus,None if T is None else 2**T)):
                a=2**(k if L is None else min(k,L))-1
                y=F_mod(a,k)
                if inverse_lift(y,k)[-1]!=a:
                    raise AssertionError("transported diagonal")
                arr.append([k,a,y])
        transported.append({"halt":T,"minus":minus,"plus":plus})
    return {"profile_cases":profiles,"raw_profiles":raw_profiles,"halt_pairs":halt_pairs,
            "identity_mutation":{"address":3,"fiber":fiber,"actual_plus":1,"mutated_plus":0},
            "ordinal_prefixes":ordinals,"plateau":plateau,"binary_endpoint_errors":seam,
            "marked_bond_checks":bonds,"boolean_combinations":boolean_cases,
            "native_residue_checks":residue_cases,"native_holdouts":holdout,
            "minimum_section_defects":section_defects,"native_support_counts":support_counts,
            "native_special_lifts":special,"exact_real_marks":marks,
            "coordinate_mutations":{"F1_mod64":F_mod(1,6),"ordinal1":1,
                                    "Fminus1_mod8":F_mod(-1,3),"arithmetic_minus1_mod8":7},
            "transported_diagonals":transported,
            "scope":"finite exact checks; infinitary and halting statements proved in manuscript"}


if __name__ == "__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
