"""Authenticated BBP/RZ and PE J*0 N rail: read-only pinned sister mirror."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from pathlib import Path
import sys,json
from probe import digest,plain
import calorimetry as C

def main():
    ap=ArgumentParser();ap.add_argument("sister_root");ap.add_argument("--full",action="store_true");a=ap.parse_args()
    if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
    sys.path.insert(0,str(Path(a.sister_root).resolve()))
    from observational_succ import talisman_riemann_zappa as RZ
    from observational_succ import talisman_existential as PE
    from observational_succ.talisman_overlap import Overlap,certified_bank
    from observational_succ.talisman_extension import literal_force_lock
    from observational_succ.talisman_tensor import source_states
    native=[]
    for m in (6,8,9):
        n=RZ.native_atlas(m);raw=n.raw;words=n.words
        e=[C.EX.rz_pair(words[i-raw.start],words[j-raw.start]) for i,j,_ in raw.pairs]
        for (i,j,c),p in zip(raw.pairs,e):
            assert p["cut"]==RZ.determinant_cut(words[i-raw.start],words[j-raw.start])==c
        u=C.rz_atlas(raw,e);v=C.rz_atlas(n.real)
        # Compare full lag group heat against inherited variation tape at each lag.
        for A,F in ((raw,u),(n.real,v)):
            rows=F["calorimeter"]["rows"]
            for j,lagrow in enumerate(A.lag_variation()):
                H=[Q(0)]*A.L
                for (i,k,c),r in zip(A.pairs,rows):H[k-i]+=r["weight"]*r["tape"]["square"][j]
                assert tuple(H)==tuple(2**j*x for x in lagrow)
        r=dict(m=m,count=len(raw.pairs),raw_Q=u["Q_B"],completed_Q=v["Q_B"],raw_F=u["terminal"],
               completed_F=v["terminal"],raw_N_rail=u["calorimeter"]["N_rail"],
               mixed=u["calorimeter"]["mixed"],raw_digest=digest(u),completed_digest=digest(v),native_digest=digest(n))
        if a.full:r.update(native=n,raw=u,completed=v)
        native.append(r)
    # Controlled non-uniform labels on the native atlas grammar.
    controls=[]
    for name,labels in (("constant",(0,)*16),("distinct",tuple(range(16))),("two-fibres",(0,8)*8)):
        A=RZ.horizon_atlas(labels,16,16,1);r=C.rz_atlas(A)
        row=dict(name=name,Q=r["Q_B"],F=r["terminal"],mixed=r["calorimeter"]["mixed"],digest=digest(r))
        if a.full:row["full"]=r
        controls.append(row)
    o=Overlap.replay(certified_bank(1472));actual=source_states(o);wrong=literal_force_lock(o,16**2,1472//8)
    pe=[]
    for h in (1,3,5):
        t=PE.arrow(o,o.start,o.start+h,scaled=actual)
        f=PE.arrow(o,o.start,o.start+h,scaled=wrong.scaled)
        l=C.EX.jstar_arrow(t,1);r=C.EX.jstar_arrow(t,-1);k=C.EX.jstar_arrow(f,1)
        amps=tuple(v*v for v in t.signed_lanes)
        assert l["lift"].s==-sum(amps) and r["lift"].s==sum(amps) and k["lift"].s==l["lift"].s
        assert t.start!=f.start
        # Native J*0 actual sum to recorded endpoint, not new Dirac law.
        folded=((16**h*t.start,Q(1)),)
        for j in t.signed_lanes:folded,_=PE.convolution(folded,((j,1),))
        assert folded==((t.end,1),)
        row=dict(h=h,quadratic_lanes=amps,center=l["lift"].s,opposite=r["lift"].s,wrong=k["lift"].s,
                 digest=digest((l,r,k)))
        if a.full:row["full"]=(l,r,k)
        pe.append(row)
    out=dict(scope="actual fixed-origin RZ + declared lifted PE; neither a Gibbs source nor quantum dynamics",
             native=native,controls=controls,jstar=pe)
    print(json.dumps(plain(out),sort_keys=True,indent=2))
if __name__=="__main__":main()
