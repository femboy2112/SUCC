"""Deterministic exact PI receipt; no finite test promoted to global capture."""
from random import Random
import json
import innovation as pi


def run():
    rng=Random(0x5049534f54)
    formal=actual_turns=paid=0
    # Held-out alphabet excludes focused test labels 1..4.
    for _ in range(128):
        w=tuple(rng.randrange(5,21) for _ in range(rng.randrange(1,6)))
        x=pi.pa.source_cylinder(w)
        r=pi.actual(x,w,f"formal-holdout:{formal}")
        assert pi.decode_defects(r["tape"])==(w,r["mark"])
        assert r["mark"].C==pi.pa.P_word(pi.pa.bits(w),3)
        pi.paid_flags(r,7)
        formal+=1;paid+=len(w)
    ntrial=0;no_descent=0;floor_turns=0;injective_turns=0;norm_points=0
    max_no_descent=0
    # Disjoint from focused seeds <=255 and parent PA holdouts 257..1023.
    for x in range(1025,1792,2):
        w=pi.literal_word(x,12);r=pi.actual(x,w,f"literal-holdout:{x}")
        ntrial+=1;actual_turns+=12
        first=next((j for j,y in enumerate(r["source"]["states"]) if y<x),13)
        size=min(first-1,12)
        if size:
            t=pi.actual(x,w[:size],f"literal-holdout:{x}")
            rows=pi.norm_budget(t);norm_points+=len(rows)
            pi.floor_debt(t);no_descent+=1;floor_turns+=size
            max_no_descent=max(max_no_descent,size)
            if len(set(t["source"]["states"][:-1]))==size:
                pi.injective_budget(t);injective_turns+=size
    witnesses=[]
    for high in (4,13):
        for v in (8,16,32):
            r=pi.sharp_family(high,v)
            rr={k:x for k,x in r.items() if k!="word"}
            rr["source_bits"]=r["source"].bit_length()
            witnesses.append(rr)
    a=pi.actual(pi.pa.source_cylinder((1,38)),(1,38))
    b=pi.actual(pi.pa.source_cylinder((37,2)),(37,2))
    assert pi.paid_flags(a,7)==pi.paid_flags(b,7)
    alias=dict(words=[a["word"],b["word"]],sources=[a["source"]["states"][0],b["source"]["states"][0]],
               carries=[int(a["mark"].C),int(b["mark"].C)],ranks=[a["mark"].n,a["mark"].V],
               joint_residues=a["joint"]["residues"],paid=pi.paid_flags(a,7))
    p=pi.actual(15,(1,1,1))
    norm=pi.norm_budget(p)
    # Uniform sufficient depth on first actual innovation: pay exact full epoch.
    d=norm[0]
    mask=pi.mask_single(p,0,d["ternary_depth"],d["ternary_epoch"])
    assert mask["rank_residue"]==d["ternary_residue"]
    rejected=False
    try:pi.mask_single(p,0,d["ternary_depth"],d["ternary_epoch"]-1)
    except ValueError:rejected=True
    assert rejected
    return dict(certificates=dict(joint=pi.JOINT.verify(),ternary=pi.TERNARY.verify(),
                                  potential36=pi.bellman(pi.JOINT),potential9=pi.bellman(pi.TERNARY)),
                floor13=dict(A=str(pi.A13),power101_pass=pi.A13**101<pi.Q(14,27)),
                formal_holdouts=formal,paid_holdout_turns=paid,literal_holdout_seeds=ntrial,
                literal_holdout_turns=actual_turns,no_descent_seeds=no_descent,
                floor_turns=floor_turns,injective_turns=injective_turns,
                norm_points=norm_points,max_no_descent=max_no_descent,
                sharp_moving_source=witnesses,alias=alias,deep_mask=mask,early_mask_rejected=rejected,
                first_silence_letters=[pi.silence_letter(k) for k in range(1,9)])


if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
