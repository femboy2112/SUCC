"""Deterministic finite Riemann--Zappa receipt; --full retains complete tape."""
from dataclasses import asdict, is_dataclass
from fractions import Fraction as F
import argparse
import hashlib
import json
import random
import sys

from observational_succ.talisman_riemann_zappa import horizon_atlas, native_atlas, epoch_dirichlet
from observational_succ.talisman_origin_transversality import dyadic_atlas
from observational_succ.talisman_selector_coercivity import interval_score, charge_bound


def plain(x):
    if isinstance(x,F):return str(x)
    if is_dataclass(x):return plain(asdict(x))
    if isinstance(x,dict):return {str(k):plain(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [plain(v) for v in x]
    return x


def dump(x):
    return json.dumps(plain(x),sort_keys=True,separators=(",",":"))


def hash_rows(rows):
    h=hashlib.sha256()
    for row in rows:h.update(dump(row).encode()+b"\n")
    return h.hexdigest()


def compact(a):
    return dict(B=a.B,L=a.L,M=a.M,H=a.H,start=a.start,
                pairs=len(a.pairs),cuts=[sum(r) for r in a.counts],
                charge=a.charges,signed=a.signed,variation=a.variation,
                W=a.total_variation,variation_bound=a.variation_bound,
                positive=(a.total_variation+a.terminal-a.mu)/2,
                negative=(a.total_variation-a.terminal+a.mu)/2,
                signed_s1=a.lag_dirichlet(1),variation_s1=a.lag_dirichlet(1,variation=True),
                label_digest=hash_rows(a.labels),pair_digest=hash_rows(a.pairs),
                lag_digest=hash_rows(a.lag_shells()),tv_lag_digest=hash_rows(a.lag_variation()))


def native(m,full):
    a=native_atlas(m)
    assert a.raw.charges==dyadic_atlas(a.raw.labels,a.raw.L,a.raw.M,a.raw.H)[0]
    assert a.real.charges==dyadic_atlas(a.real.labels,a.real.L,a.real.M,a.real.H)[0]
    # Independent geometric CS interval observable, not computed from our labels.
    B,L,M,H=a.raw.B,a.raw.L,a.raw.M,a.raw.H
    floors=tuple((w.scaled%w.D)*(1<<48)//w.D for w in a.words)
    cells=[interval_score(floors[i:i+L],M) for i in range(0,B,L)]
    lo=sum((x[0] for x in cells),F(0))/len(cells)
    hi=sum((x[1] for x in cells),F(0))/len(cells)
    cb=charge_bound(hi,L,M)
    assert a.raw.terminal<=cb
    assert a.raw.total_variation<=a.raw.depth*(cb+F(M*(2*H+1),L))
    result=dict(epoch=m,raw=compact(a.raw),completed=compact(a.real),
                seam_carries=sum(q-w.quotient for q,w in zip(a.completed,a.words)),
                changed_horizons=sum(x!=y for x,y in zip(a.raw.pairs,a.real.pairs)),
                source_digest=hash_rows(a.tower),word_digest=hash_rows(a.words),
                branch_digest=hash_rows(a.branches),completion_digest=hash_rows(a.completion_intervals),
                tail_digest=hash_rows(a.tail),
                CS_interval=[lo,hi],CS_charge_bound=cb,
                CS_cell_digest=hash_rows(cells))
    if full:result["full"]=a;result["full_CS_cells"]=cells
    return result,a.raw


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    args=parser.parse_args()
    if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
    natives=[];atlases=[]
    for m in (7,10,11):
        result,a=native(m,args.full);natives.append(result);atlases.append(a)
    rng=random.Random(51331)
    controls=[]
    for name,labels in [
        ("constant_lock",(0,)*64),
        ("distinct_words",tuple(range(64))),
        ("low_bit_lock",(0,128)*32),
        ("fresh_seeded_fixture",tuple(rng.randrange(256) for _ in range(64))),
    ]:
        a=horizon_atlas(labels,16,256,2)
        r=dict(name=name,**compact(a))
        if args.full:r["full"]=a
        controls.append(r)
    result=dict(scope="Finite off-asymptotic exact source receipts; no selected-limit proof",
                native=natives,controls=controls,
                finite_Z_2_1=epoch_dirichlet(atlases,2,1),
                finite_V_2_1=epoch_dirichlet(atlases,2,1,variation=True))
    print(json.dumps(plain(result),sort_keys=True,indent=2))


if __name__=="__main__":main()
