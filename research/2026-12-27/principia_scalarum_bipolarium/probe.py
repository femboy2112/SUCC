"""Deterministic receipt; run from any directory with Python 3."""
import json
from pathlib import Path
from itertools import product
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from observational_succ import bipolar_staircases as bs
from observational_succ.virtual_diagrams import actual_worldline
from observational_succ.quartic_coercivity import Bank
from observational_succ.cucc import Context

def literal(x, n):
    """Independent arithmetic replay, not WordDiagram or valuation helper."""
    states, word, carries = [x], [], [0]
    H = P = 1
    for _ in range(n):
        y, a = 3*x+1, 0
        while y % 2 == 0:
            y //= 2
            a += 1
        carries.append(3*carries[-1]+P)
        H *= 3
        P *= 2**a
        assert P*y-H*states[0] == carries[-1]
        states.append(y)
        word.append(a)
        x = y
    return tuple(states), tuple(word), tuple(carries)

def check(w):
    assert literal(w.source,len(w.diagram.word))==(w.states,w.diagram.word,w.carries)

def receipt():
    rng=Random(20261227)
    bank=Bank(((5,1),(7,1),(11,1)))
    for i in range(256):
        x=rng.randrange(1,2**48)*2+1
        w=actual_worldline(x,32)
        check(w)
        if i<32:
            p=bs.paid_staircases(w,Context(str(x),"holdout","odd steps"),bank,bank.epoch,(i%7)-3)
            assert p["decoded"]==w
        a=bs.switch_law(x)
        check(a["world"])
        assert literal(a["world"].states[-1],1)[1][0]==a["next_a"]
    for _ in range(512):
        x=rng.randrange(1,2**40)*2+1
        a=bs.switch_law(x)
        check(a["world"])
        assert literal(a["world"].states[-1],1)[1][0]==a["next_a"]
    for i in range(256):
        kind=("ABA","BAB")[i%2]
        r,s,t=(rng.randrange(1,17) for _ in range(3))
        eps=1 if kind=="ABA" else rng.randrange(1,3)
        j=rng.randrange(1001)
        w=bs.bind_triple(kind,r,s,t,j,eps)
        check(w)
        assert all(b.complete for b in bs.blocks(w))
        assert w.source-bs.bind_triple(kind,r,s,t,j-1 if j else j+1,eps).source in (
            2**(sum(w.diagram.word)+(2 if kind=="ABA" else eps+1)),
            -2**(sum(w.diagram.word)+(2 if kind=="ABA" else eps+1)))
    scan={}
    for kind in ("AB","BA"):
        n=hits=equal=grow=0
        for r,s in product(range(1,81),repeat=2):
            for eps in ((1,2) if kind=="AB" else (1,)):
                p=bs.pair_window(kind,r,s,eps)
                if p["gap"]>0:
                    n+=1; hits+=p["count"]; equal+=p["equal"]; grow+=p["strict_growth"]
        scan[kind]={"subcritical_rank_exit_pairs":n,"nondecreasing_sources":hits,
                    "equal_sources":equal,"growing_sources":grow}
    assert scan["AB"]["nondecreasing_sources"]==scan["BA"]["nondecreasing_sources"]==0
    groups=[]
    for j in range(1,5):
        q=bs.seven_group_formula(j)
        q["enumerated_slopes"]=len(bs.slope_group(7**j))
        assert q["enumerated_slopes"]==6*7**(j-1)
        if j<=2:
            q["enumerated_affine_group"]=len(bs.affine_group(7**j))
            assert q["enumerated_affine_group"]==q["group_order"]
        groups.append(q)
    joint=len(bs.affine_group(385))
    assert joint==23100
    seam=bs.paid_commutator(2,bank,bank.epoch,-3)
    assert seam["affine_mod"][-1]==(1,1)
    return {"seed":20261227,"fixed_scope":{"literal_histories":256,"edges":8192,
            "independent_maximal_runs":768,"random_triples":256,"paid_histories":32,
            "rank_cap_inclusive":80}, "examples":{"A_then_B":literal(43,3),
            "long_B":literal(129,3),"B_A_B":literal(9,4),"regated":bs.lawful_boundary(17)},
            "subcritical_windows":scan,"seven_powers":groups,"joint_affine_group":joint,
            "native_bank":{"modulus":bank.modulus,"epoch":bank.epoch,"formal_comparison":seam["affine_mod"]},
            "universal_termination_proved":False}

if __name__=="__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))
