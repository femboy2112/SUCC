"""Deterministic exact receipt, including independent literal odd-state replay."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse,json,random
import diagrams as D

HERE=Path(__file__).resolve().parent

def literal(x,steps):
    xs=[x];ks=[];g=[F(1)];C=B=0;P=Q=1;ds=[]
    for _ in range(steps):
        y=3*x+1;k=0
        while y%2==0:y//=2;k+=1
        # Independent expanded affine formula and direct interaction picture.
        C=3*C+P; B=3*B+P*(2**k-2);P*=2**k;Q*=3
        z=F(P,Q);ds.append(z*(y+1)-g[-1]*(x+1))
        assert P*y==Q*xs[0]+C and P*(y+1)==Q*(xs[0]+1)+B
        ks.append(k);xs.append(y);g.append(z);x=y
    return xs,tuple(ks),g,ds


def run():
    # Ordinary-source holdout, disjoint from preceding OS cohort.
    turns=vertices=free=closed=0;largest=0;max_rank=0;degree=4
    rng=random.Random(202612271149)
    cohort=rng.sample(range(16001,22000,2),384)
    for x in cohort:
        xs,w,g,ds=literal(x,32);s=D.history(x,w)
        assert (xs,g,ds)==(s["states"],s["gamma"],s["d"])
        assert D.interaction_diagrams(s,degree)[degree]==(g[-1]*(xs[-1]+1))**degree
        assert s["compiled"]["affine"](x+1)==xs[-1]+1
        for b in (2,5,10):
            c=D.deep_vertex_census(s,b,2)
            assert c["incoming"]==sum(v for v,u in zip(ds,xs) if (3*u+1)%2**b==0)
            assert c["outgoing"]==sum(v for v,y in zip(ds,xs[1:]) if (y+1)%(2**b*9)==0)
        h=D.tail_vertex_bound(s,100)
        assert h["high_rank_charge"]==sum(v for v,k in zip(ds,w) if k>h["record_rank"])
        turns+=len(w);vertices+=sum(v>0 for v in ds);free+=sum(v==0 for v in ds)
        closed+=len(set(xs))<len(xs);largest=max(largest,max(xs));max_rank=max(max_rank,max(w))
    # Exact native marks on same canonical h, including long rails and root.
    native=[]
    for h in (1,7,23,31,47,55,127,255,10087):
        if D.R.rail(h)["c"]:continue
        s=D.native_history(h,4,True)
        xs,w,g,ds=literal(h,len(s["word"]))
        assert (xs,w,g,ds)==(s["states"],s["word"],s["gamma"],s["d"])
        native.append(dict(h=h,J=len(w),end=xs[-1],vertices=sum(d>0 for d in ds),
                           q_final=s["macro"]["q_final"]))
    # Exhaustive finite loop catalog (not a cycle-exclusion search over all words).
    counts=dict(all=0,positive=0,integer=0,negative=0,noninteger_positive=0)
    for n in range(1,5):
        for w in product(range(1,5),repeat=n):
            t=D.loop(w);counts["all"]+=1
            counts["positive"]+=t["positive"];counts["negative"]+=not t["positive"]
            counts["integer"]+=t["integer_cycle"]
            counts["noninteger_positive"]+=t["positive"] and not t["integer_cycle"]
            f=D.compile_word(w)
            for q in (0,1,17):
                x=f["residue"]+f["modulus"]*q
                xs,ww,*_=literal(x,n);assert ww==w and D.read_word(x,w)==xs
                assert xs[-1]%f["Q"]==f["output_ternary"]
            # Mutated residue one odd stride: final gate must reject it.
            try:D.read_word(f["residue"]+2,w)
            except ValueError:pass
            else:raise AssertionError("bad gate accepted")
    a=D.loop((1,3));assert a["fixed"]==F(5,7) and a["orbit"]==[F(5,7),F(11,7),F(5,7)]
    assert D.loop((1,))["fixed"]==-1 and D.loop((2,))["fixed"]==1
    hostile=[]
    for k in (2,4,8,16,32,64,128):
        x=(2**k-1)//3; s=D.history(x,(k,))
        assert s["states"][-1]==1 and s["d"][0]==F(2**k-2,3)
        hostile.append(dict(k=k,source=x,vertex=s["total"],vertex_per_source=s["total"]/x,
                           rank_impulse=k-1,ratio=s["total"]/(k-1)))
    # Same counts, different order / carry; both valid on their own sources.
    f=D.compile_word((1,2));g=D.compile_word((2,1))
    assert f["P"]==g["P"] and f["Q"]==g["Q"] and f["B"]!=g["B"]
    # Exact series recovery once repeated root is witnessed.
    s=D.history(7,D.actual_ranks(7,17));p=D.periodic_tail(s,5,1)
    assert [D.series_coefficient(p,j) for j in range(18)]==s["gamma"]
    ref=D.history(7,(1,1,2,3,4),True)
    assert D.jet_polynomial(ref["word"],6)[6][-1]==ref["compiled"]["affine"].a**6
    return dict(holdout=dict(seed=202612271149,source_count=len(cohort),turns=turns,
                  vertices=vertices,free=free,repeat_seen=closed,peak=largest,max_rank=max_rank,jet_degree=degree),
                native=native,finite_loops=counts,ghost=a,hostile=hostile,order_control=dict(B12=f["B"],B21=g["B"]),
                root_series=p,example=dict(states=ref["states"],ranks=ref["word"],d=ref["d"],gamma=ref["gamma"],W=ref["W"]))

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--svg",action="store_true");p.add_argument("--loops",action="store_true");a=p.parse_args()
    if a.svg:print(D.svg_example(D.history(7,(1,1,2,3,4))),end="")
    elif a.loops:print(D.svg_loops(),end="")
    else:print(json.dumps(run(),sort_keys=True,indent=2,default=str))
