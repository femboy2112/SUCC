"""Independent native phase-only oracle for the full-carry TO probe.

Deliberately discards winding ONLY in this redundant count oracle.
The primary probe preserves the entire unwrapped carrier and force.
Uses direct rational polynomial force and modular numerator update,
not the primary raw quotient recurrence or branch selector.
"""
import argparse,json
from fractions import Fraction as F
from math import lcm
from observational_succ.duck_bbp import forcing
from observational_succ.talisman_chronological import epoch
from observational_succ.talisman_origin_rigidity import word_aperture
from observational_succ.talisman_origin_transversality import (
    atlas_capital,radix_depth,floor_log2,tagged_digits,code_word_labels,max_ridge,dyadic_atlas)

def score(labels,L,M,H):
    out={}
    for tilt in (F(1),F(1,2),F(-1,2)):
        p=atlas_capital(labels,L,M,H,tilt)
        out[str(tilt)]=dict(charge=str(p["charge"]),ordered_long=2*p["matches"],
            floor_log2=floor_log2(p["capital"]),gt_one=p["capital"]>1,
            class_floor_log2=[floor_log2(x) for x in p["products"]])
    vals,inc,exact=dyadic_atlas(labels,L,M,H)
    return dict(tilts=out,ridge=max_ridge(labels,L),dyadic_charge=list(map(str,vals)),
                signed_shells=list(map(str,inc)),exact_depth_pairs=exact)

def main():
    ap=argparse.ArgumentParser();ap.add_argument("--scales",type=int,nargs="+",default=[14,15]);args=ap.parse_args()
    charts={m:epoch(m) for m in args.scales};stores={m:[] for m in args.scales}
    apertures={m:word_aperture(v[2]) for m,v in charts.items()}
    D=1;A=0
    for n in range(1,2*max(v[0] for v in charts.values())):
        f=forcing(n);C=lcm(D,f.denominator);A=(16*(C//D)*A+(C//f.denominator)*f.numerator)%C;D=C
        for m,(B,L,K) in charts.items():
            if B<=n<2*B:stores[m].append(apertures[m]*A//D)
    rows=[]
    for m,(B,L,K) in charts.items():
        M=apertures[m];h=radix_depth(M);d,k,P=tagged_digits(B+h+1,h)
        assert len(stores[m])==B
        rows.append(dict(B=B,L=L,M=M,native=score(stores[m],L,M,h),
           coded=score(code_word_labels(d,M,B),L,M,h),
           lock=score((M-1,)*B,L,M,h)))
    print(json.dumps(rows,sort_keys=True,indent=2))
if __name__=="__main__":main()
