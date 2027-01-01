"""RD original-zero selected full-bank and high-clock source probes."""
from dataclasses import asdict,is_dataclass
from fractions import Fraction
from pathlib import Path
import argparse,base64,gzip,hashlib,json,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from observational_succ.defect_realization import *
from restore_carry import pack,restore,canonical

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
    cnt=dict(virtual_marks=0,virtual_windows=0,echo_pairs=0,echo_target_censuses=0,
             overlap_pairs=0,overlap_complete_anchors=0,heavy_overlap_cases=0,
             tail_checks=0,omission_controls=0,actual_slices=0,actual_slice_pairs=0,
             bank_primes=0,bank_clocks=0,bank_selected_pairs=0,bank_echo=0,
             bank_cheap=0,bank_residual=0)
    V=tuple(virtual_pole(n) for n in (1,2,3,4,17,29,97,257,1009,1000001))
    cnt["virtual_marks"]=len(V)
    W=tuple(virtual_word(n,H) for n,H in ((0,4),(31,5),(100003,6),(10000000,8)))
    cnt["virtual_windows"]=len(W)
    echoes=[];census=[];omitted=[]
    for B,C,mode in ((16,4,1),(128,6,3),(1024,4,16),(100003,6,1),
                     (10000000,4,256)):
        for n,m in ((B,B),(B,B+1),(B,2*B),(B,C*B),(2*B,C*B),(C*B,B)):
            echoes.append(pair_echo(B,C,mode,n,m,F(1,256)))
        S=target_census(B,C,mode,B,tuple(range(B,min(B+64,C*B)))+(C*B,),
                        F(1,1024),(F(0),F(1,32),F(31,32)))
        census.append(S);omitted.append(omitted_fourth_control(B,mode))
    cnt["echo_pairs"]=len(echoes);cnt["echo_target_censuses"]=len(census)
    cnt["omission_controls"]=len(omitted)
    overlaps=[]
    for B,H,y in ((10000,4,0),(1000000,4,60),(10000000,5,200),
                  (100000000,6,1000)):
        A=window(B+1,H,H,y)
        partners=(B,B+1,B+H,B+17,3*B//2,2*B-1,2*B)
        S=overlap_census(A,B,2,partners)
        cnt["overlap_pairs"]+=len(S["rows"]);cnt["overlap_complete_anchors"]+=A.complete
        cnt["heavy_overlap_cases"]+=S["heavy"]
        overlaps.append(S)
    tails=[tail_echo_check(n,m,H,d) for n,m,H in ((1,5,1),(31,57,3),(128,257,4),
                       (1000001,1500003,5)) for d in (0,3,7)]
    cnt["tail_checks"]=len(tails)
    slices=[actual_atlas(B,N,M,mode) for B,N,M,mode in ((13,9,16,1),(47,12,16,3),(121,12,256,5))]
    cnt["actual_slices"]=len(slices);cnt["actual_slice_pairs"]=sum(len(z["rows"]) for z in slices)
    # Full finite good bank, rigorous logarithm certificates, independent
    # integer charge census. Mode 3 retains both echo and residual pairs.
    bank=common_bank_probe(1024,mode=3)
    cnt["bank_primes"]=len(bank["bank"]["ports"]);cnt["bank_clocks"]=len(bank["raw"])
    cnt["bank_selected_pairs"]=len(bank["pairs"])
    for c in ("echo","cheap","residual"):cnt["bank_"+c]=bank["counts"].get(c,0)
    short=overlap_certificate(window(1000001,2,2),window(1500001,2,2))
    assert short["conductor"]>1000 and abs(short["echo"])<F(1,1000000)
    return dict(counts=cnt,virtual=V,virtual_windows=W,echoes=echoes,target_censuses=census,
                omitted=omitted,overlap_censuses=overlaps,tail_compensation=tails,
                actual_slices=slices,actual_full_bank=bank,short_horizon_control=short)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    result=run();full=clean(result);raw=canonical(full)
    packed=pack(full);encoded=canonical(packed);assert canonical(restore(packed))==raw
    gz=gzip.compress(encoded,mtime=0);enc=base64.b64encode(gz).decode()
    # Use bounded chunks to keep connector content verification feasible.
    for old in a.out.glob("carry.b64.part-*"):old.unlink()
    for i in range(0,len(enc),96000):
        (a.out/f"carry.b64.part-{i//96000:03d}").write_text(enc[i:i+96000]+"\n")
    receipt=dict(counts=result["counts"],raw_bytes=len(raw),packed_bytes=len(encoded),
                 packed_sha256=hashlib.sha256(encoded).hexdigest(),gzip_bytes=len(gz),
                 parts=(len(enc)+95999)//96000,raw_sha256=hashlib.sha256(raw).hexdigest(),
                 gzip_sha256=hashlib.sha256(gz).hexdigest())
    (a.out/"RECEIPT.json").write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
    print(json.dumps(receipt,sort_keys=True))
