"""SC exact native and hostile controls, with complete marked receipts."""
import argparse
from dataclasses import asdict,is_dataclass
from fractions import Fraction
from pathlib import Path
from itertools import product
import gzip,hashlib,json,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))

from observational_succ.spectral_completion import *
from observational_succ.bipolar_decoder import merge_pair, paired_pp, compositions, rebase
from observational_succ.talisman_aperture_decoder import gamma_force_replay
from observational_succ.talisman_riemann_zappa import native_atlas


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
    W=tuple(sorted(set(product(range(1,4),repeat=3))|set(compositions(3,7))))
    pairs=[];rejected=[];gamma_receipts=[];counts=dict(compatible=0,exact_identifications=0,
        diagonal_no_aperture=0,finite_character_predictions=0,finite_character_unresolved=0)
    for w,z in product(W,repeat=2):
        try:p=merge_pair(w,z)
        except Inconsistent as e:rejected.append((w,z,str(e)));continue
        counts["compatible"]+=1
        slopes=tuple(slope_rail(p,i) for i in range(len(w)+1))
        trials=[]
        for h in (19,131):
            f=paired_pp(p,h);t=f["tape"]
            # Every exact signed difference paid as a declared observation.
            exact=tuple(ChiralReport(i,i,"state",v) for i,v in enumerate(t["state"]))
            E=pair_bank(p,exact)
            if w==z:
                assert E["bank"]["exact"] is None;counts["diagonal_no_aperture"]+=1
                replay=None
            else:
                assert E["bank"]["exact"]==h;counts["exact_identifications"]+=1
                replay=exact_replay(E["bank"],p,14,144)
            # Paid mixed prime powers at different marks and depths.
            rr=(ChiralReport(10,1,"state",t["state"][1]%256,256),
                ChiralReport(11,1,"delta",t["delta"][1]%81,81))
            l=(Report(12,0,"state",3,4,t["left"][0]%81),)
            r=(Report(13,1,"delta",2,9,(t["right"][1]-t["right"][2])%512),)
            D=pair_bank(p,rr,l,r);B=D["bank"];L=B["period"];res=B["residue"]
            assert (h-res)%L==0
            targets=[]
            for c,b,M in ((0,1,L),(0,1,2*L),(p["terminal_base"],p["terminal_stride"],2**12*3**6),
                            (*tuple(lane[1] for lane in p["state"]),256)):
                g=synthesize(B,c,b,M)
                if g["value"] is not None:
                    assert g["value"]==(c+b*h)%M;counts["finite_character_predictions"]+=1
                else:
                    assert g["witnesses"][0][1]!=g["witnesses"][1][1];counts["finite_character_unresolved"]+=1
                targets.append(dict(target=(c,b,M),result=g))
            # Paid next branch can be transported from old bank without any double charge.
            a,y=actual_step(t["left"][-1]);N=rebase(D["native"],a);j,k=N["affine"]
            transported=rebase_bank(B,j,k)
            assert (transported["new"]["residue"],transported["new"]["period"])==(N["direct"]["residue"],N["direct"]["step"])
            F=forecast(p["terminal_base"]+p["terminal_stride"]*res,p["terminal_stride"]*L,30)
            actual,_=actual_word(t["left"][-1],len(F["rows"]))
            assert tuple(v["letter"] for v in F["rows"])==actual
            lanes=tuple(zip(*p["state"]));H=joint_horizon(B,lanes,6,limit=64)
            idx=((h-res)//L)%H["period"]
            if H["status"]=="enumerated":
                assert H["rows"][idx]["cuts"]==tuple(first_split(v%64,0,6) for v in t["state"])
            if w==(1,3,3) and z==(2,4,1):
                for mod in (0,256,81):
                    gamma_receipts.append(gamma_synthesize(p,tuple(ChiralReport(20+i,i,"delta",v%mod if mod else v,mod) for i,v in enumerate(t["delta"]))))
            trials.append(dict(validation_h=h,full_native=f,exact=E,replay=replay,mixed=D,
                               targets=tuple(targets),rebase=N,transported=transported,forecast=F,horizon=H))
        pairs.append(dict(pair=p,slopes=slopes,trials=trials))
    # Fresh deterministic holdout of distinct positive seeds, independent of
    # the selected co-terminal pair translations. Finite residue bank only.
    hold=[]
    for x in range(20001,20145,2):
        depth=4+(x%7);stride=2**depth*3**(1+x%3);base=x%stride
        F=forecast(base,stride,depth+2);w,_=actual_word(x,32)
        assert tuple(r["letter"] for r in F["rows"])==w[:len(F["rows"])]
        P=precision_budget(base,stride,w)
        j=(x-base)//stride;y=x
        for row in P["rows"]:
            u,v=row["condition"]["index"];assert j>=u and (j-u)%v==0
            j=(j-u)//v;a,y=actual_step(y);assert a==row["letter"] and y==row["after"][0]+row["after"][1]*j
        assert P["total_purchase"]+P["initial_dyadic"]==P["total_valuation"]+P["final_dyadic"]
        hold.append(dict(seed_for_validation=x,residue=(base,stride),forecast=F,paid_budget=P,
                         validation_terminal=y,validation_index=j))
    # Hostile finite precision, same input transcript and different next letter.
    hostile=[]
    for b in range(1,21):
        h=(-17*pow(81,-1,2**b))%2**b;p=merge_pair((1,3,3),(2,4,1))
        r=ChiralReport(1,1,"state",(40+192*h)%2**(b+6),2**(b+6))
        B=pair_bank(p,(r,))["bank"]
        assert (B["residue"],B["period"])==(h,2**b)
        F=forecast(11+54*h,54*2**b,30);assert F["frontier"]["status"]=="unresolved" and not F["rows"]
        hostile.append(dict(bits=b,bank=B,forecast=F))
    # Authentic Talisman Gamma four-tap forcing and native RZ raw/real
    # atlases with original conductor/interval/carry retained.
    A=native_atlas(6);small=native_atlas(5,tower=A.tower)
    replay=gamma_force_replay(A.tower[-1].n)
    assert replay["source"]==A.tower or tuple(replay["source"])==tuple(A.tower)
    rz=[]
    for atlas in (small,A):
        rz.append(dict(source=atlas,raw=recycle_rz(atlas.raw),real=recycle_rz(atlas.real)))
    audits=[]
    for M,N in ((4,6),(8,9),(6,10),(1,7)):
        for a,b in product((-3,0,2,5),(-2,0,3)):
            rr=(AffineReport(1,3,a,3%M,M),AffineReport(2,-2,b,-2%N,N))
            audits.append(quotient_audit(rr,lcm(M,N)))
    return dict(summary=dict(words=len(W),ordered_pairs=len(W)**2,rejected=len(rejected),
          pair_translations=2*len(pairs),**counts,heldout_sources=len(hold),
          holdout_paid_turns=sum(len(r["paid_budget"]["rows"]) for r in hold),
          hostile_apertures=len(hostile),quotient_audits=len(audits),rz_epochs=(5,6),
          rz_paid_pairs=sum(len(d[k]["marks"]) for d in rz for k in ("raw","real"))),
          raw=dict(compatible=pairs,rejected=rejected,holdout=hold,hostile=hostile,rz=rz,
                   original_gamma=replay,quotient_audits=audits,gamma_synthesis=gamma_receipts))


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--out",type=Path,default=Path(__file__).parent)
    args=ap.parse_args();R=run();payload=canon(R["raw"]);args.out.mkdir(parents=True,exist_ok=True)
    zipped=gzip.compress(payload,compresslevel=9,mtime=0)
    (args.out/"carry.json.gz").write_bytes(zipped)
    receipt=dict(summary=R["summary"],raw_bytes=len(payload),gzip_bytes=len(zipped),
                 sha256=hashlib.sha256(payload).hexdigest(),gzip_sha256=hashlib.sha256(zipped).hexdigest())
    (args.out/"RECEIPT.json").write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
    print(json.dumps(receipt,sort_keys=True))
