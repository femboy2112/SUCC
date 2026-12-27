"""Reproducible, exact finite probes; compare independent time-step recurrence."""
import itertools,json,random
from fractions import Fraction as F
from pathlib import Path
import reactivation as R

def probe():
    out={"scope":"finite rational/arithmetic controls, not universal Collatz or selected BBP law"}
    out["blocks"]=[R.block(b) for b in R.WORDS]
    counts={};seen={}
    for n in range(1,6):
        for labels in itertools.product(R.WORDS,repeat=n):
            m=R.mark_blocks(labels);key=(m["K"],m["residue"])
            assert key not in seen;seen[key]=labels
            assert R.decode_ternary(*key)["labels"]==labels
            for t in (0,3):
                x=m["x"]+t*m["dx"];y=m["y"]+t*m["dy"]
                actual=R.actual_blocks(x,n)
                assert tuple(a["word"] for a in actual)==labels and actual[-1]["path"][-1]==y
                assert R.decode_terminal(m["K"],y)["source"]==x
        counts[n]=4**n
    out["word_counts"]=counts
    accepted={};expected={0:1,2:3}
    for K in range(4,11,2):expected[K]=3*expected[K-2]+expected[K-4]
    for K in range(2,11,2):
        a=0
        for r in range(3**K):
            try:R.decode_ternary(K,r)
            except ValueError:continue
            a+=1
        assert a==expected[K];accepted[K]=a
    out["exhaustive_rank_residues"]=accepted
    out["interior_unit_images"]=R.unit_images()
    out["rankless_alias"]=[R.decode_terminal(4,161),R.decode_terminal(2,161)]
    flags=[R.general_flags("".join(b)) for b in itertools.product("01",repeat=4)]
    assert len(set(flags))==16
    assert all(R.general_flags(R.unflags(*s))==s for s in flags)
    out["flag_classes"]=len(flags)
    actual=[]
    for x in range(1,258):
        actual.extend(R.actual_blocks(x,4))
    out["actual_block_control"]={"count":len(actual),"odd_sewn_Walsh":sum(s["hit"] for s in actual),
                                "not_Walsh_examples":[s for s in actual if not s["hit"]][:4]}
    rng=random.Random(20261226);holds=[]
    for J,s,q in [(0,1,R.Q),(23,3,R.Q),(43,-2,R.Q),(91,F(3,2),F(1,7)),(211,F(-3,2),F(2,9))]:
        labels=tuple(rng.choice(R.WORDS) for _ in range(9))
        g=R.signal_probe(J,labels,s,q)
        holds.append(dict(J=J,s=s,q=q,labels=labels,
                          min_gap=min(x["gap"] for x in g["decoder"]["tape"])))
        a=g["chart"];x=[F(rng.randrange(-20,21),rng.randrange(1,10)) for _ in a["denominators"]]
        R.order_raised(a,x,s,q)
    out["gamma_holdouts"]=holds
    a=R.I.source_chart(17,4)
    left=R.signal_probe(17,("1100","1010","1111","1001"),2)
    right=R.signal_probe(17,("1100","1010","1111","1100"),2)
    gl,gr=left["transport"]["g"],right["transport"]["g"]
    assert gl[:-1]==gr[:-1] and gl[-1]!=gr[-1]
    out["last_symbol_aperture_control"]=[gl,gr]
    out["impulses"]=[]
    for J,t,s in [(0,3,1),(17,7,2),(91,12,3),(23,7,-1)]:
        v=R.hidden_impulse(J,t,s);g=v["transport"]["g"]
        out["impulses"].append(dict(J=J,t=t,s=s,force_norm2=R.R.norm2(g),
               bound=R.contrast_force_bound(J,s),anchor=v["anchor"]))
    out["skeleton"]=[R.skeleton_tape([b],R.block(b)["x"]) for b in R.WORDS]
    out["masked_ports"]=[]
    for labels in [("1100",),("1111",),("1111","1001")]:
        p=R.port_decode(labels);src=p["source"]
        out["masked_ports"].append(dict(labels=labels,clock=src["clock"],depth=src["depth"],
            carry_residue=p["carry_residue"],endpoint_residue=p["endpoint_residue"],
            mask=p["mask"],signed_ternary_journal=p["signed_ternary_journal"]))
    return out
if __name__=="__main__":
    out=probe()
    print(json.dumps(out,default=str,indent=2,sort_keys=True))
