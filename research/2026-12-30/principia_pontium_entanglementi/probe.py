"""Deterministic compact/full replay on the RZ parent, no sister merge."""
import argparse
from dataclasses import asdict, is_dataclass
from fractions import Fraction
from hashlib import sha256
import json
import sys
# Exact controlled source integers exceed the default decimal display cap.
sys.set_int_max_str_digits(0)
from random import Random
from observational_succ.talisman_entanglement import (
    MarkedBridge, entropic_atlas, lag_counts, lag_one, mc_uniform,
    mc_diagnostics, native_bridge, silent_parameter, restore_fibres)
from observational_succ.talisman_riemann_zappa import native_atlas, horizon_atlas


def convert(x):
    if isinstance(x,Fraction):return str(x)
    if is_dataclass(x):return {k:convert(v) for k,v in asdict(x).items()}
    if isinstance(x,dict):return {str(k):convert(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [convert(v) for v in x]
    return x


def digest(x):
    return sha256(json.dumps(convert(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()


def main(full=False,epochs=(7,9,10)):
    results={}
    for m in epochs:
        n=native_atlas(m)
        data={}
        for name,h in (("raw",n.raw),("completed",n.real)):
            E=entropic_atlas(h.labels,h.L,h.M,h.H,start=h.start)
            assert E.long==h.charges and E.variation==h.total_variation
            rail=tuple(native_bridge(0,0,c.marks,c.words,c.depth) for c in E.cells)
            for c in rail:
                assert sum(c.path_probability(a) for a in c.marks)==1
                restore_fibres(c.marks,c.cuts(),c.depth)
            data[name]=dict(full=E.full,debt=E.debt,long=E.long,variation=E.variation,
                imbalance=E.imbalance,bond_dimension_histogram=[
                   {str(k):sum(c.rank(j)==k for c in rail)
                    for k in sorted(set(c.rank(j) for c in rail))}
                   for j in range(h.depth+1)],
                rail_digest=digest(rail),cuts_digest=digest(tuple(c.cuts() for c in rail)))
            if full:data[name]["rail"]=rail
        results[str(m)]=dict(B=n.raw.B,L=n.raw.L,M=n.raw.M,H=n.raw.H,
              source_digest=digest(n),charts=data)
        if full:results[str(m)]["native_full"]=n
    examples=((0,0,0,0,2,3,1,3),(0,0,0,1,1,3,1,3))
    A,B=(MarkedBridge(tuple(range(8)),p,4) for p in examples)
    h=[horizon_atlas(p,8,16,0) for p in examples]
    assert h[0].lag_shells()==h[1].lag_shells()
    assert h[0].lag_variation()==h[1].lag_variation()
    control=dict(words=examples,counts=lag_counts(examples[0],4),
                 ranks=[A.bonds(),B.bonds()],purities=[tuple(c.purity(j) for j in range(5)) for c in (A,B)],
                 cuts=[A.cuts(),B.cuts()])
    coherence={name:mc_diagnostics(mc_uniform(2,**kwargs)) for name,kwargs in
               (("Bell",{}),("dephased",{"dephased":True}),("phase_pi",{"phases":(0,2)}),
                ("phase_pi_half",{"phases":(0,1)}))}
    rng=Random(113609);seeds=[1,3,27,703,10087]+[rng.randrange(1,2**18)|1 for _ in range(32)]
    tapes=[lag_one(x,96) for x in seeds]
    bipolar=[dict(source=t["source"],stopped=t["stopped"],recharge=t["recharge"],
                  signed_loss=t["signed_loss"],downward=t["downward"],digest=digest(t))
              for t in tapes]
    silent=[]
    for R in (2,3,4,5,8):
        L=silent_parameter(R);x=2**(L+1)-1;N=L+2+R;t=lag_one(x,N)
        e=t["edges"][L+1];assert e[14]==R
        r=dict(R=R,L=L,N=N,edge=e,full_tape_digest=digest(t))
        if full:r["tape"]=t
        silent.append(r)
    out=dict(native=results,spectral_alias=control,coherence=coherence,
             bipolar=bipolar,silent=silent)
    if full:out["bipolar_full"]=tapes
    return convert(out)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true")
    p.add_argument("--epochs",nargs="+",type=int,default=(7,9,10))
    args=p.parse_args();print(json.dumps(main(args.full,args.epochs),sort_keys=True,indent=2))
