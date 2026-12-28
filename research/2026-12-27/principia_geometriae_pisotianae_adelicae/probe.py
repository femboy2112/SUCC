"""Deterministic exact receipt, with disjoint held-out words and literal seeds."""
import json
from itertools import product
from pathlib import Path
from random import Random
import pisot as p


def run():
    # Independent exhaustive residue criterion vs integral divisibility.
    quotient_checks=0
    for k in range(1,8):
        for a,b in product(range(-12,13),repeat=2):
            z=p.ZBeta(a,b); r=p.integer_class(z,k)
            p.exact_div_pow(z-p.ZBeta(r),k)
            ds,tail=z.digits(k)
            assert z==p.ZBeta.from_digits(ds,tail)
            quotient_checks+=1
    # Holdout alphabet: valuation labels 5..10 are outside the unittest grid.
    rng=Random(0x736978)
    holdouts=0
    maxbits=0
    for _ in range(128):
        w=tuple(rng.randrange(5,11) for _ in range(rng.randrange(1,5)))
        s=p.sigma(w)
        m=p.Affine23.word(w)
        t=p.sigma_mark(w)
        assert t==p.Affine23.word(s)
        assert t.C==p.P_word(p.bits(s),3)
        assert p.unrank(p.rank_element(t.V,t.n).div_beta())==(m.V,m.n)
        z=p.source_cylinder(s)
        rec=p.actual(z,s,source_id=f"holdout:{holdouts}")
        assert rec["word"]==s and z>=2**(t.V-2*t.n)
        maxbits=max(maxbits,z.bit_length());holdouts+=1
    # Literal seed holdout disjoint from test seeds (<256).
    actual_words=0;actual_turns=0
    for x in range(257,1024,2):
        z=x;w=[]
        for _ in range(12):
            a=p.v2(3*z+1);z=(3*z+1)//2**a;w.append(a)
        r=p.actual(x,tuple(w),f"literal:{x}")
        assert r["states"][-1]==z
        actual_words+=1;actual_turns+=len(w)
    a=p.actual(19,(1,3),"alias-A")
    b=p.actual(29,(3,1),"alias-B")
    assert p.pair_normalized(a["C"],2,4,1,1)==p.pair_normalized(b["C"],2,4,1,1)
    def simple(r):
        return {k:v for k,v in r.items() if k!="rank"}
    # Independent control against dropping the unwrapped high digit.
    z=p.BETA*p.BETA*p.BETA
    assert z.digits(3)[0]==(0,0,0) and z.digits(3)[1]==p.ZBeta(1)
    paid=[]
    for k in range(1,5):
        epoch=p.first_birth(3,k)
        r=p.paid_ternary(5,k,epoch)
        rejected=False
        try: p.paid_ternary(5,k,epoch-1)
        except ValueError: rejected=True
        assert rejected
        paid.append(dict(depth=k,birth=epoch,raw_carry_residue=r,
                         before_birth_rejected=rejected))
    family=[]
    w=(1,)
    for j in range(3):
        m=p.Affine23.word(w);x=p.source_cylinder(w)
        r=p.actual(x,w,f"sigma:{j}")
        family.append(dict(k=j,n=m.n,V=m.V,C=int(m.C),source=x,terminal=r["states"][-1],
                           altitude_lower_bound=(2**(m.V-2*m.n) if m.V>=2*m.n else 1)))
        w=p.sigma(w)
    return dict(quotient_checks=quotient_checks,substituted_holdouts=holdouts,
                maximum_holdout_seed_bits=maxbits,literal_holdout_words=actual_words,
                literal_holdout_turns=actual_turns,alias=[simple(a),simple(b)],
                shallow_normalized_pair=p.pair_normalized(5,2,4,1,1),
                gamma_precision_length_8=p.gamma_precision(8),
                paid_talisman=paid,sigma_family=family,
                selected_roots_depth_8=[p.root(2,8),p.root(3,8)])


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
