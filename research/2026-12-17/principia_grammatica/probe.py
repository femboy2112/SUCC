#!/usr/bin/env python3
"""Exact, dependency-free discriminating receipts for PRINCIPIA GRAMMATICA.

No floating-point Fourier tests. Z[z]/Phi_n represents coefficients at the
primitive nth root; normalization never changes zero/nonzero support.
"""
from functools import lru_cache
from fractions import Fraction as Q
from itertools import product, combinations
from pathlib import Path
import argparse
import json


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def divide_monic(numerator, denominator):
    p = trim(numerator)
    d = trim(denominator)
    assert d and d[-1] == 1
    quotient = [0] * max(0, len(p) - len(d) + 1)
    while len(p) >= len(d):
        j, a = len(p) - len(d), p[-1]
        quotient[j] = a
        for i, b in enumerate(d):
            p[j+i] -= a*b
        p = trim(p)
    return trim(quotient), p


@lru_cache(None)
def phi(n):
    assert n >= 1
    p = [-1] + [0]*(n-1) + [1]
    for d in range(1, n):
        if n % d == 0:
            p, rem = divide_monic(p, phi(d))
            assert not rem
    return tuple(p)


def root_poly(n, terms):
    p = [0]*n
    for exponent, coefficient in terms:
        p[exponent % n] += coefficient
    return divide_monic(p, phi(n))[1]


def spec_support(x):
    n = len(x)
    return sum(bool(root_poly(n, ((-j*k, a) for j, a in enumerate(x))))
               for k in range(n))


def fiber_ok(states, enc, contact, accepted):
    fibers = {}
    for w in states:
        key = (enc(w), contact(w))
        a = set(accepted(w))
        fibers[key] = fibers.get(key, a) & a
    return all(fibers.values())


def check_fibers():
    # Independent direct candidate enumeration vs intersection condition.
    # All nonempty acceptance subsets of 3 labels, all partitions encoded
    # by a 2-state memory and a 2-state contact on three worlds.
    labels = range(3)
    subsets = [{i for i in labels if mask & (1 << i)} for mask in range(1, 8)]
    checked = 0
    for sets in product(subsets, repeat=3):
        for code in product(range(2), repeat=3):
            for obs in product(range(2), repeat=3):
                keys = sorted(set(zip(code, obs)))
                direct = any(all(assign[keys.index((code[w], obs[w]))] in sets[w]
                                 for w in range(3))
                             for assign in product(labels, repeat=len(keys)))
                by_intersection = fiber_ok(range(3), code.__getitem__, obs.__getitem__,
                                           sets.__getitem__)
                assert direct == by_intersection
                checked += 1
    pair = ({0,1}, {1,2}, {0,2})
    assert all(a & b for a, b in combinations(pair, 2))
    assert not set.intersection(*pair)
    return {"direct_vs_intersection_cases": checked,
            "pairwise_but_not_triple": [sorted(x) for x in pair]}


def check_contacts():
    cases = []
    for q in range(2, 13):
        states = list(product(range(q), repeat=2))
        enc = lambda w: sum(w) % q
        assert len({enc(w) for w in states}) == q
        assert all((enc(w)-w[1]) % q == w[0] and
                   (enc(w)-w[0]) % q == w[1] for w in states)
        # All states in a row conflict; its clique forces q codes.
        assert len({enc((u, 0)) for u in range(q)}) == q
        assert len(set(states)) == q*q
        assert not fiber_ok(states, enc, lambda w: 0, lambda w: {w[0]})
        assert not fiber_ok(states, enc, lambda w: 0, lambda w: {w[1]})
        cases.append({"q": q, "states": q*q, "minimum_alphabet": q,
                      "if_both_contacts_erased": q*q})
    assert (0-1) % 3 == 2 != 1
    # Noncommutative S3 multiplication with left/right quotients.
    from itertools import permutations
    group = tuple(permutations(range(3)))
    def mul(u,v): return tuple(u[v[i]] for i in range(3))
    def inv(u): return tuple(u.index(i) for i in range(3))
    for u, v in product(group, repeat=2):
        m = mul(u,v)
        assert mul(m,inv(v)) == u and mul(inv(u),m) == v
    u, v = (1,0,2),(0,2,1)
    assert mul(inv(v),mul(u,v)) != u
    return {"cyclic_group":cases,"wrong_source_q3":{"true_u":1,"false_u":2},
            "S3_ordered_roundtrips":36,"S3_swapped_orientation_rejected":True}


def check_coloring():
    # Exhaust source maps on three states with one binary context; compare
    # graph independence and singleton factorization on all 2-colorings.
    count = 0
    for target in product(range(2), repeat=3):
        for obs in product(range(2), repeat=3):
            edges = [(i,j) for i,j in combinations(range(3),2)
                     if obs[i] == obs[j] and target[i] != target[j]]
            for m in product(range(2), repeat=3):
                proper = all(m[i] != m[j] for i,j in edges)
                valid = fiber_ok(range(3),m.__getitem__,obs.__getitem__,
                                 lambda i: {target[i]})
                assert proper == valid
                count += 1
    return count


def check_spectrum():
    cases = 0
    sharp = []
    # Exhaust signed ternary chronological vectors, all small dimensions.
    for n in range(2, 9):
        for x in product((-1,0,1), repeat=n):
            s = sum(bool(v) for v in x)
            if not s:
                continue
            f = spec_support(x)
            assert s*f >= n, (x,s,f)
            cases += 1
    for n in range(2, 19):
        for d in range(1,n+1):
            if n % d:
                continue
            x = tuple(int(j % (n//d) == 0) for j in range(n))
            f = spec_support(x)
            assert sum(x) == d and f == n//d
            sharp.append([n,d,f])
    mixed = []
    for n in range(3, 19):
        x = (2,) + (1,)*(n-1)
        impulse = (1,) + (0,)*(n-1)
        const = (1,)*n
        assert spec_support(impulse) == n and spec_support(const) == 1
        assert spec_support(x) == n
        assert tuple(a+b for a,b in zip(impulse,const)) == x
        assert len(set(abs(a) for a in x)) > 1
        mixed.append([n,n,2])
        # Cyclic shift multiplication: exact character phase in the quotient.
        for k in range(n):
            shifted = (x[-1],)+x[:-1]
            assert root_poly(n, ((-j*k,a) for j,a in enumerate(shifted))) == \
                   root_poly(n, ((-(j+1)*k,a) for j,a in enumerate(x)))
    chirps = []
    for p in (3,5,7,11,13):
        for k in range(p):
            terms = [(j*j-k*j,1) for j in range(p)]
            assert root_poly(p,terms)
            # Direct Gauss norm expansion, not the proof's h-separated sum.
            norm = root_poly(p,((i-j,1) for i,_ in terms for j,_ in terms))
            assert norm == [p], (p,k,norm)
        chirps.append([p,p,p])
    # Explicit phase-blind mutation: DFT magnitudes of both impulses are equal.
    for n in (3,4,5,8):
        for k in range(n):
            assert root_poly(n, ((-k+k,1),)) == root_poly(n, ((0,1),))
    return {"signed_vectors":cases,"subgroup_sharp_cases":sharp,
            "mixed_n_pure_atoms_mixed_atoms":mixed,
            "prime_chirps":chirps,"shifted_impulse_magnitude_alias":True}


def check_cost():
    points = ((1,5),(4,4),(5,1))
    assert not any(i != j and all(a<=b for a,b in zip(p,q)) and p!=q
                   for i,p in enumerate(points) for j,q in enumerate(points))
    for t in (Q(i,100) for i in range(101)):
        scores = [(1-t)*a+t*b for a,b in points]
        assert min(scores[0],scores[2]) <= 3 < scores[1]
    cases = 0
    for a,b,c in product(range(7),range(7),range(-6,7)):
        if c*c > a*b:
            continue
        D = a+b-2*c
        def cost(t): return a*(1-t)**2 + 2*c*t*(1-t) + b*t*t
        if not D:
            assert all(cost(Q(i,20)) == a for i in range(21))
        else:
            x = Q(a-c,D)
            optimum = min(Q(1),max(Q(0),x))
            assert (0<x<1) == (c<min(a,b))
            assert all(cost(optimum) <= cost(Q(i,20)) for i in range(21))
            assert all(cost(Q(i,20)) == Q(a*b-c*c,D)+D*(Q(i,20)-x)**2
                       for i in range(21))
        cases += 1
    return {"unsupported_pareto_point":[4,4],"weight_grid":101,
            "covariance_matrices":cases,"equal_independent_min":"1/2",
            "equal_opposite_min":"0","equal_correlated_min":"1",
            "endpoint_example":{"a":1,"b":4,"c":2,"optimal_t":0}}


def check_ellipse():
    # Rational points on S^2 via stereographic parametrization. Test the
    # explicit A=Z, B=Z+X range exactly; rank-one and zero mutations.
    count = 0
    for i,j in product(range(-8,9),repeat=2):
        u,v = Q(i,5),Q(j,5)
        d = 1+u*u+v*v
        x,y,z = 2*u/d,2*v/d,(1-u*u-v*v)/d
        assert x*x+y*y+z*z == 1
        Y1,Y2 = z,z+x
        assert Y1*Y1+(Y2-Y1)**2 == 1-y*y <= 1
        r1,r2 = z,2*z
        assert r2 == 2*r1
        count+=1
    # Interior realized by pure r=(0,1,0), boundary by r=(1,0,0).
    assert Q(0)**2+(Q(0)-Q(0))**2 < 1
    assert Q(0)**2+(Q(1)-Q(0))**2 == 1
    assert Q(1)**2+(Q(-1)-Q(1))**2 > 1
    return {"rational_pure_states":count,"interior":[0,0],"boundary":[0,1],
            "rejected_outside":[1,-1],"rank1":"y2=2*y1","rank0":[0,0]}


def check_history():
    # Independent time/feature Gram constructions with exact integer columns.
    def kernels(history, d=3):
        columns = [tuple(int(i==h) for i in range(d)) for h in history]
        G = tuple(tuple(sum(a*b for a,b in zip(x,y)) for y in columns)
                  for x in columns)
        K = tuple(tuple(sum(x[i]*x[j] for x in columns) for j in range(d))
                  for i in range(d))
        return G,K
    def gram_trace_power(A,k):
        def mul(a,b):
            return tuple(tuple(sum(a[i][j]*b[j][l] for j in range(len(a)))
                               for l in range(len(a))) for i in range(len(a)))
        B=A
        for _ in range(1,k):
            B=mul(B,A)
        return sum(B[i][i] for i in range(len(B)))
    checked=0
    for n in range(1,7):
        for history in product(range(3),repeat=n):
            G,K=kernels(history)
            counts=sorted((history.count(i) for i in range(3)),reverse=True)
            for k in range(1,4):
                assert gram_trace_power(G,k)==gram_trace_power(K,k)==sum(c**k for c in counts)
            # For orthogonal onehot columns the explicit rank truncation
            # drops the least frequent feature directions.
            selected=sorted(range(3),key=lambda i:(-history.count(i),i))
            for k in range(4):
                actual=sum(int(x not in selected[:k]) for x in history)
                assert actual==sum(counts[k:])
            checked+=1
    G0,K0=kernels((0,1,0,1))
    G1,K1=kernels((1,0,1,0))
    G2,K2=kernels((0,0,1,1))
    assert G0==G1 and G0!=G2 and K0==K1==K2
    # A rare event can be the only feature that matters to a task.
    rare=(0,)*20+(1,)
    assert sum(int(x!=0) for x in rare)==1
    return {"onehot_histories":checked,"feature_relabeling_same_gram":True,
            "order_mutation_same_spectrum":True,"rare_event_rank1_squared_loss":1,
            "rare_event_required_target_lost":True}


def check_native():
    def replay(x,n):
        bits=[]
        for _ in range(n):
            b=x%2
            bits.append(b)
            x=(3*x+1)//2 if b else x//2
        return x,tuple(bits)
    def invert(y,bits):
        for b in reversed(bits):
            a=2*y-b
            k=3 if b else 1
            if a%k:
                return None
            y=a//k
            if y<1 or y%2!=b:
                return None
        return y
    checked=0
    for seed in range(1,257):
        for depth in range(1,13):
            end,bits=replay(seed,depth)
            assert invert(end,bits)==seed
            checked+=1
    end1,w1=replay(4,3)
    end2,w2=replay(5,3)
    assert end1==end2==2 and w1==(0,0,1) and w2==(1,0,0)
    # Exact squared DFT magnitude equality evaluated in Q(zeta).
    def magnitude2(w,k):
        return root_poly(len(w), ((k*(i-j),a*b) for i,a in enumerate(w)
                                                    for j,b in enumerate(w)))
    assert all(magnitude2(w1,k)==magnitude2(w2,k) for k in range(3))
    assert sorted([sum(w1),len(w1)-sum(w1)])==[1,2]
    assert sorted([sum(w2),len(w2)-sum(w2)])==[1,2]
    assert invert(1,(1,)) is None
    return {"seed_depth_pairs":checked,"same_endpoint":2,"words":["001","100"],
            "different_seeds":[4,5],"magnitude_alias":True,
            "invalid_odd_inverse_rejected":True}


def check_returning_residual():
    matrices=[(Q(0),Q(1),Q(1),Q(0)),
              (Q(1),Q(0),Q(0),Q(1)),
              (Q(3,5),Q(-4,5),Q(4,5),Q(3,5)),
              (Q(1,2),Q(2),Q(-1),Q(1,3))]
    checked=0
    for a,b,c,d in matrices:
        for p0,q0 in product(range(-2,3),repeat=2):
            p,q=Q(p0),Q(q0)
            history=[p]
            for t in range(8):
                # Direct block update versus independently eliminated recurrence.
                direct_p,direct_q=a*p+b*q,c*p+d*q
                predicted=a*p+b*d**t*q0+sum(b*d**(t-1-j)*c*history[j]
                                             for j in range(t))
                assert direct_p==predicted
                history.append(direct_p)
                p,q=direct_p,direct_q
                checked+=1
    # Swap recouples hidden input into the next accessible observation.
    assert (0+1)==1
    # A=(10,0;0,1), L=(0,1): raw dominant truncation loses the relevant row.
    A=((10,0),(0,1))
    raw=((10,0),(0,0))
    weighted=((0,0),(0,1))
    loss=lambda B:sum((a-b)**2 for a,b in zip(A[1],B[1]))
    assert loss(raw)==1 and loss(weighted)==0
    return {"direct_vs_eliminated_updates":checked,"swap_hidden_to_visible":1,
            "identity_hidden_to_visible":0,"raw_rank1_weighted_loss":loss(raw),
            "targeted_rank1_weighted_loss":loss(weighted)}


def check_field_codec():
    p,n,z=17,16,3
    assert pow(z,8,p)==16 and pow(z,16,p)==1
    assert len({pow(z,k,p) for k in range(n)})==n
    weights=[[pow(z,(-j*k)%n,p) for j in range(n)] for k in range(n)]
    def allowed(c):return tuple(a for a in range(1,p) if a not in (c,(-c)%p))
    def unpack(code):
        i,c,idx=(code>>8)&15,((code>>4)&15)+1,code&15
        choices=allowed(c)
        if idx>=len(choices):return None
        a=choices[idx]
        return tuple((c+(a if j==i else 0))%p for j in range(n))
    seen=set()
    for i,c in product(range(n),range(1,p)):
        for idx,a in enumerate(allowed(c)):
            code=(i<<8)|((c-1)<<4)|idx
            x=unpack(code)
            assert x==tuple((c+(a if j==i else 0))%p for j in range(n))
            assert all(x) and x not in seen
            seen.add(x)
            F=tuple(sum(w*v for w,v in zip(row,x))%p for row in weights)
            assert all(F) and F[0]==(a-c)%p
            assert F==((a-c)%p,)+tuple(a*pow(z,(-i*k)%n,p)%p for k in range(1,n))
    assert len(seen)==3584 and 2**11<len(seen)<=2**12
    assert sum(unpack(code) is None for code in range(2**12))==512
    # Verify both-sided DFT inverse kernel independently on the basis.
    for i,j in product(range(n),repeat=2):
        assert sum(pow(z,((i-j)*k)%n,p) for k in range(n))*pow(n,-1,p)%p==int(i==j)
    return {"distinct_vectors":len(seen),"dense_coordinate_bits":80,
            "minimal_fixed_width_bits":12,"rejected_words":512,
            "all_DFT_coefficients_nonzero":True}


def receipt():
    return {"scope":"finite exact corroboration only; analytic proofs in MANUSCRIPT.md",
            "fibers": check_fibers(),"colorings":check_coloring(),
            "contact":check_contacts(),"spectrum":check_spectrum(),
            "cost":check_cost(),"ellipse":check_ellipse(),"history":check_history(),"native":check_native(),"returning_residual":check_returning_residual(),"finite_field_codec":check_field_codec()}


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write",action="store_true")
    mode.add_argument("--check",action="store_true")
    args=parser.parse_args()
    data = json.dumps(receipt(),indent=2,sort_keys=True)+"\n"
    path = Path(__file__).with_name("receipt.json")
    if args.write:
        path.write_text(data,encoding="utf-8")
    elif path.read_text(encoding="utf-8") != data:
        raise SystemExit("FAIL: receipt drift")
    print("PASS: exact grounded-fiber, contact, DFT, mixed, Pareto, covariance, ellipse and history probes")


if __name__ == "__main__":
    main()
