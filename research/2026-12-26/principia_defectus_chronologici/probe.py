"""Reproducible exact artifact; full histories hashed, concise witness fields retained."""
from fractions import Fraction as F
from hashlib import sha256
from collections import Counter
import json
import defect as C
def default(x):
    if isinstance(x,F):return [x.numerator,x.denominator]
    raise TypeError(type(x))
def canonical(x):return json.dumps(x,default=default,sort_keys=True,separators=(",",":"))
def digest(x):return sha256(canonical(x).encode()).hexdigest()

def receipt():
    N=96;k=4;x=C.journal(N,k)
    p=[r["records"]["P"] for r in x["ledger"]]
    q=[r["records"]["Q"] for r in x["ledger"]]
    selected=[{key:r[key] for key in ("n","winding","transition","absolute","angular","absolute_point","angular_point","completed_defect","analytic_transition","total_clock","single19")} for r in p[:4]]
    word=[];hist={}
    for L in (1,2,3,4):
        dep=C.required_depth(L)
        words=[C.word_from_endpoints(x,s,L,dep) for s in range(N-L+1)]
        word.extend(words)
        hist[L]=dict(depth=dep,words=len(words),histogram=sorted(Counter(w["word"] for w in words).items()))
    controls=[]
    for depth,clock in ((1,12),(2,12),(4,12),(2,24)):
        h=C.foreign_restart(N,clock,depth); ds=h.pop("differences")
        h.update(full_difference_digest=digest(ds),angular_residues=[z["angular_difference_k"] for z in ds],
                 apertures=[C.comparison_apertures(ds,L,depth) for L in (1,3,5)])
        controls.append(h)
    return dict(rows=N,depth=k,births=len(x["births"]),two_rail_full_digest=digest(x),
                P_defect_histogram=sorted(Counter(r["absolute"]["defect"]%19 for r in p).items()),
                Q_defect_histogram=sorted(Counter(r["absolute"]["defect"]%19 for r in q).items()),
                seam_rows=[r["n"] for r in p if r["analytic_transition"]["seam"]],
                branch_rows=[r["n"] for r in x["ledger"] if r["marks"]["marks"][19]["P"]["native_disk"] is None],
                first_four=selected,words=word,word_histograms=hist,
                cones=[C.raw_cone(x,s,L) for s,L in ((0,4),(11,4),(31,8),(64,8))],
                targets=[C.word_target(L,d) for L,d in ((1,1),(2,2),(4,4),(9,1),(18,1))],
                foreign=controls,synthetic_seams=C.seam_control())
if __name__=="__main__":print(json.dumps(receipt(),sort_keys=True,default=default,indent=2))
