"""Reproducible exact, finite, blind decoder and co-terminal controls."""
import argparse
from dataclasses import asdict,is_dataclass
from fractions import Fraction
from collections import defaultdict
from itertools import product
from pathlib import Path
import hashlib,gzip,json,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from observational_succ.bipolar_decoder import *


def clean(x):
    if is_dataclass(x):return dict(type=type(x).__name__,fields=clean(asdict(x)))
    if isinstance(x,Fraction):return str(x)
    if isinstance(x,dict):
        if all(isinstance(k,str) for k in x):return {k:clean(v) for k,v in x.items()}
        return {"ordered_mapping":[[clean(k),clean(v)] for k,v in x.items()]}
    if isinstance(x,(tuple,list)):return [clean(y) for y in x]
    if isinstance(x,(str,bool,int)) or x is None:return x
    raise TypeError(type(x))


def canon(x):return json.dumps(clean(x),sort_keys=True,separators=(",",":")).encode()


def run():
    # Training-sized exhaustive aligned words; disjoint 4-clock holdout actual sources.
    W=tuple(sorted(set(product(range(1,4),repeat=3))|set(compositions(3,7))));charts=[compile_history(w,()) for w in W]
    buckets=defaultdict(list)
    for D in charts:buckets[D["terminal_base"]%54].append(D["letters"])
    pairs=[];rejects=[];counts=defaultdict(int)
    for w,z in product(W,repeat=2):
        try:p=merge_pair(w,z)
        except Inconsistent as e:rejects.append((w,z,str(e)));continue
        counts["compatible"]+=1
        if w==z:counts["diagonal"]+=1
        elif sum(w)==sum(z):counts["distinct_same_K"]+=1
        else:counts["distinct_unequal_K"]+=1
        assert any(p["state"][1])==(w!=z)
        trials=[]
        for h in (0,11,73):
            f=paired_pp(p,h);t=f["tape"]
            i=next((i for i,v in enumerate(p["state"][1]) if v),0)
            exact=ChiralReport(1,i,"state",t["state"][i])
            E=pull_chiral(p,(exact,))
            assert E["exact"]==(h if w!=z else None)
            r=ChiralReport(2,i,"state",t["state"][i]%256,256)
            l=Report(3,0,"state",3,4,t["left"][0]%81)
            q=Report(4,1,"delta",2,8,(t["right"][1]-t["right"][2])%256)
            D=pull_chiral(p,(r,),(l,),(q,))
            assert (h-D["residue"])%D["step"]==0
            a,y=actual_step(t["left"][-1]);rn=rebase(D,a)
            j,k=rn["affine"];assert (h-j)%k==0
            future=realize(rn["direct"]["pair"],(h-j)//k)
            assert future["left"]==t["left"]+(y,) and future["right"]==t["right"]+(y,)
            trials.append(dict(validation=h,raw=f,exact=E,conditional=D,
                               rank=terminal_rank(D,2**12*3**6),rebase=rn,future=future))
        pairs.append(dict(pair=p,structure=structural_aperture(p,2**12*3**6),trials=trials))
    # All 72 selected actual positive odd sources, not used to fit an aperture.
    seeds=tuple(range(10001,10145,2))
    cohort=decoder_sheet(seeds,4,6);hold=[]
    for row in cohort["raw"]:
        t=row["tape"];w=t["letters"][:4];K=sum(w);C=row["rail"]["C"]
        g=joint_clock(4,K,C,K-1,t["C_impulse_delta"],t["B_impulse_delta"])
        assert tuple(i["letters"] for i in g["accepted"])==(t["letters"],)
        rr=(Report(1,0,"state",2,6,t["source"]%64),Report(2,1,"delta",3,4,(t["states"][1]-t["states"][2])%81))
        d=cucc_decode(4,K,C,K-1,rr);assert len(d["fibres"])==1
        f=d["fibres"][0];idx=(t["source"]-f["origin_residue"])//f["origin_step"]
        assert idx>=0 and f["origin_residue"]+idx*f["origin_step"]==t["source"]
        R=target(f,10,7);assert target_residue(f,10,7,idx%R["rank"])==(t["states"][4]%2**10,t["states"][4]%3**7)
        hold.append(dict(mark=row["mark"],gamma=g,decoder=d,target=R,validation_index=idx))
    p=merge_pair((1,3,3),(2,4,1));wild=[]
    for b in range(1,17):
        h=(-17*pow(81,-1,2**b))%2**b
        r=ChiralReport(1,1,"state",(40+192*h)%2**(b+6),2**(b+6))
        D=pull_chiral(p,(r,));h2=h+2**b
        a,y=actual_step(11+54*h);c,z=actual_step(11+54*h2)
        assert (D["residue"],D["step"])==(h,2**b) and a!=c
        wild.append(dict(bits=b,decoder=D,witnesses=((h,a,y),(h2,c,z))))
    union=merger_decode((3,7,0,0),(3,7,0,0))
    summary=dict(words=len(W),ordered_pair_count=len(W)**2,compatible=dict(counts),rejected=len(rejects),
                 pair_translations=3*len(pairs),heldout_sources=len(seeds),counterexamples=len(wild),
                 partial_union_rows=len(union["rows"]),partial_union_fibres=len(union["fibres"]))
    return summary,dict(charts=charts,buckets=dict(buckets),compatible=pairs,rejected=rejects,
                        cohort=cohort,holdout=hold,no_free_aperture=wild,partial_union=union)


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--out",type=Path,default=Path(__file__).parent);args=ap.parse_args()
    summary,raw=run();payload=canon(raw);args.out.mkdir(parents=True,exist_ok=True)
    compressed=gzip.compress(payload,compresslevel=9,mtime=0)
    (args.out/"carry.json.gz").write_bytes(compressed)
    receipt=dict(summary=summary,raw_bytes=len(payload),gzip_bytes=len(compressed),sha256=hashlib.sha256(payload).hexdigest())
    (args.out/"RECEIPT.json").write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
    print(json.dumps(receipt,sort_keys=True))
