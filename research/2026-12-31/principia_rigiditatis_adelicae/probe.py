"""RA full carry: actual spectral, Gamma and prime-to-six transport."""
from dataclasses import asdict,is_dataclass
from fractions import Fraction
from pathlib import Path
from itertools import product
import argparse,base64,gzip,hashlib,json,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from observational_succ.adelic_rigidity import *
from observational_succ.talisman_entanglement import silent_parameter, lag_one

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
    counts=dict(tapes=0,steps=0,switches=0,distinct=0,factors=0,
                gamma_windows=0,spacing_probes=0,repeat_witnesses=0,
                deck_probes=0,deck_witnesses=0,silent_controls=0)
    actual=[]
    for x in (1,3,5,27,703,10087,17531,29011,99991):
        R=adelic_tape(x,18,audit_factors=True)
        T=R["parent"]["native"];xs,w=T["states"],T["letters"]
        counts["tapes"]+=1;counts["steps"]+=18
        counts["switches"]+=len(R["switches"])
        counts["distinct"]+=R["distinct_bound"] is not None
        counts["factors"]+=len(R["factorization"])
        S=sorted({p for F in R["factorization"] for p,e in F})
        if R["distinct_bound"] is not None:
            assert R["distinct_bound"]["support"]["lower"]<=len(S)
        windows=[word_cofactor(xs[i],w[i:i+l]) for i,l in product((0,2,5),(1,3,5))]
        counts["gamma_windows"]+=len(windows)
        spacing=[recurrence_spacing(xs,w,q) for q in (7,19,49,125,343)]
        counts["spacing_probes"]+=len(spacing)
        counts["repeat_witnesses"]+=sum(len(z["gaps"]) for z in spacing)
        decks=[finite_deck(xs,w,S0,b) for S0,b in product(((7,),(5,7,11),(13,19,31)),(4,8,16))]
        counts["deck_probes"]+=len(decks)
        counts["deck_witnesses"]+=sum(len(z["witnesses"]) for z in decks)
        actual.append(dict(source=x,full=R,prime_support=S,windows=windows,
                           spacing=spacing,decks=decks))
    hostile=[]
    for r in (1,3,5,8):
        L=silent_parameter(r);x=2**(L+1)-1;N=L+2+r
        T=lag_one(x,N);w=T["letters"];xs=T["states"];i=L+1
        assert w[:N]==(1,)*L+(2,2)+(1,)*r and w[N]!=1
        assert T["edges"][i][14]==r
        Z=cofactor_shells(xs[i+1],xs[i+2],r+2)
        assert Z["rank_lower"]==1+2**(r+1)*3**(T["edges"][i][13]+1)
        U=Q(2**sum(w[:N])*xs[N],3**N)
        normalized=(U/x)**2-1
        assert normalized<Q(8,x)+Q(16,x*x)
        pulse=moment_pulse(xs[i+1],i+1,sum(w[:i+1]))
        assert decode_pulse(pulse["value"])["coefficient"]==Z["cofactors"][0]
        W=word_cofactor(xs[i+1],w[i+1:i+2])
        counts["silent_controls"]+=1
        hostile.append(dict(recharge=r,L=L,source=x,native=T,shells=Z,
                            normalized=normalized,relative_flux_bound=Q(8,x)+Q(16,x*x),
                            pulse=pulse,window=W))
    return dict(counts=counts,actual=actual,hostile=hostile)

if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--out",type=Path,required=True)
    a=parser.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    result=run();raw=canon(result);gz=gzip.compress(raw,mtime=0)
    enc=base64.b64encode(gz).decode()
    for i in range(0,len(enc),60000):(a.out/f"carry.b64.part-{i//60000:02d}").write_text(enc[i:i+60000]+"\n")
    receipt=dict(counts=result["counts"],raw_bytes=len(raw),gzip_bytes=len(gz),
                 parts=(len(enc)+59999)//60000,raw_sha256=hashlib.sha256(raw).hexdigest(),
                 gzip_sha256=hashlib.sha256(gz).hexdigest())
    (a.out/"RECEIPT.json").write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
    print(json.dumps(receipt,sort_keys=True))
