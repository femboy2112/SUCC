"""Deterministic full native IS receipts; validation truth never decoder input."""
from dataclasses import asdict,is_dataclass
from fractions import Fraction
from itertools import product
from pathlib import Path
import base64,gzip,hashlib,json,sys,argparse
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from observational_succ.spectral_identity import *
from observational_succ.bipolar_decoder import merge_pair, paired_pp, ChiralReport, Inconsistent
from observational_succ.talisman_entanglement import lag_one
from observational_succ.talisman_riemann_zappa import first_split, shell_weight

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
    tails=[dict(certificate=certificate(n),windows=tuple(window(n,l,w) for l,w in product((1,7,21),(False,True)))) for n in (0,1,3,17,256,2**90+1)]
    hold=[]; counts=dict(native_histories=0,constant_unresolved=0,compatible_pairs=0,
                        rejected_pairs=0,exact_pair_decodes=0,unresolved=0,rz_shell_checks=0)
    for x in (1,15,27,97,171,703,10087,29011,2**31+1,2**65+1):
        t=lag_one(x,9)
        ds=tuple((i,a-b) for i,(a,b) in enumerate(zip(t["states"],t["states"][1:])))
        G=paid_history_certificate(t["C_impulse_delta"],t["B_impulse_delta"],ds)
        assert G["status"]=="identified" and G["payload"][0]==x
        P=pullback(G["transport"]["terminal"],G["transport"]["word"])
        assert P["origin"]["source"]==x
        counts["native_histories"]+=1
        hold.append(dict(validation=x,tape=t,reports=ds,decoded=G,pullback=P))
    t=lag_one(15,1);amb_tape=t;ds=((0,t["states"][0]-t["states"][1]),)
    amb=paid_history_certificate(t["C_impulse_delta"],t["B_impulse_delta"],ds)
    assert amb["status"]=="unresolved";counts["constant_unresolved"]+=1
    words=((1,3,3),(2,4,1),(1,1,1),(1,1,3),(1,2,2),(2,1,3))
    pairs=[];rejected=[]
    for w,z in product(words,repeat=2):
        try:p=merge_pair(w,z)
        except Inconsistent as exc:
            rejected.append((w,z,str(exc)));counts["rejected_pairs"]+=1;continue
        counts["compatible_pairs"]+=1
        for h in (23,107):
            f=paired_pp(p,h);t=f["tape"];out=[]
            for M in (0,16,81):
                rr=tuple(ChiralReport(i,i,"delta",v%M if M else v,M) for i,v in enumerate(t["delta"]))
                S=paid_pair_certificate(p,rr)
                if M or w==z:
                    assert S["status"]=="unresolved";counts["unresolved"]+=1
                else:
                    assert S["payload"]==(t["left"][0],t["right"][0],t["left"][-1])
                    counts["exact_pair_decodes"]+=1
                out.append(S)
            moments=[]
            for x,y in zip(t["left"],t["right"]):
                d,e=pair_moments(x,y);R=recover_pair(d,e)
                if x!=y:assert (R["left"],R["right"])==(x,y)
                else:assert R["status"]=="unresolved diagonal"
                shells=[]
                for depth in (3,6,9):
                    M=2**depth;c=first_split(x%M,y%M,depth);c2=first_split(d%M,0,depth)
                    assert c==c2
                    ss=tuple(shell_weight(c,j,depth) for j in range(1,depth+1))
                    assert ss==tuple(2**j*int(d%2**j==0)-2**(j-1)*int(d%2**(j-1)==0) for j in range(1,depth+1))
                    counts["rz_shell_checks"]+=len(ss)
                    shells.append(dict(depth=depth,cut=c,signed=ss,variation=tuple(map(abs,ss))))
                moments.append(dict(sources=(x,y),signed_moments=(d,e),inverse=R,shells=shells))
            pairs.append(dict(pair=p,validation_h=h,full_native=f,decisions=out,marked_relative=moments))
    aliases=[]
    for M in range(1,33):
        P=joint_period(M);rows=[joint_modular(n,M) for n in range(P)]
        assert len(set(rows))==P and rows==[joint_modular(n+P,M) for n in range(P)]
        aliases.append(dict(conductor=M,period=P,rows=rows,witnesses=((0,P),)))
    # Equal scalar signed difference, distinct first-moment / origin.
    hostile=[dict(h=h,origins=(51+256*h,49+256*h),moments=pair_moments(51+256*h,49+256*h)) for h in (0,1,2,100)]
    assert all(row["moments"][0]==2 for row in hostile)
    return dict(counts=counts,tail_windows=tails,histories=hold,unresolved_constant=dict(tape=amb_tape,report=ds,result=amb),
                pairs=pairs,rejected=rejected,modular_aliases=aliases,hostile=hostile)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    obj=run();raw=canon(obj);gz=gzip.compress(raw,mtime=0)
    encoded=base64.b64encode(gz).decode()
    for i in range(0,len(encoded),60000):
        (a.out/f"carry.b64.part-{i//60000:02d}").write_text(encoded[i:i+60000]+"\n")
    receipt=dict(counts=obj["counts"],raw_bytes=len(raw),gzip_bytes=len(gz),
                 parts=(len(encoded)+59999)//60000,raw_sha256=hashlib.sha256(raw).hexdigest(),gzip_sha256=hashlib.sha256(gz).hexdigest())
    (a.out/"RECEIPT.json").write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
    print(json.dumps(receipt,sort_keys=True))
