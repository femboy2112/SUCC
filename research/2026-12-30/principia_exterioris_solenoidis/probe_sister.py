"""Run on the exact read-only RZ sister tree/mirror; no imports into Collatz parent."""
from argparse import ArgumentParser
from dataclasses import asdict,is_dataclass
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from random import Random
import json,sys
import exterior as EX


def plain(x):
    if isinstance(x,Q):return str(x)
    if is_dataclass(x):return plain(asdict(x))
    if isinstance(x,dict):return {str(k):plain(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [plain(v) for v in x]
    return x


def digest(x):return sha256(json.dumps(plain(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()


def main():
    ap=ArgumentParser();ap.add_argument("sister_root");ap.add_argument("--full",action="store_true");a=ap.parse_args()
    if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
    sys.path.insert(0,str(Path(a.sister_root).resolve()))
    from observational_succ import talisman_riemann_zappa as RZ
    from observational_succ import talisman_existential as PE
    from observational_succ.talisman_overlap import Overlap,certified_bank
    from observational_succ.talisman_extension import literal_force_lock
    from observational_succ.talisman_tensor import source_states
    rng=Random(379145)
    out=[]
    for m in (6,8):
        native=RZ.native_atlas(m);atlas=native.raw
        words=native.words;rows=[];transports=[]
        for i,j,c in atlas.pairs:
            x,y=words[i-atlas.start],words[j-atlas.start]
            r=EX.rz_pair(x,y)
            assert r["cut"]==c==RZ.determinant_cut(x,y)
            assert r["shells"]==tuple(RZ.shell_weight(c,k,atlas.depth) for k in range(1,atlas.depth+1))
            rows.append(r)
        choices=[(i,j) for i,j,c in atlas.pairs if j-atlas.start+1<len(words)]
        rng.shuffle(choices)
        for i,j in choices[:96]:
            x,y=words[i-atlas.start],words[j-atlas.start]
            X,Y=words[i-atlas.start+1],words[j-atlas.start+1]
            t=EX.rz_pair_transport(x,y,X,Y,native.tower[i+1].force,native.tower[j+1].force)
            transports.append(t)
        r=dict(m=m,depth=atlas.depth,count=len(rows),transport_count=len(transports),
               native_digest=digest(native),pair_digest=digest(rows),transport_digest=digest(transports),
               examples=[dict(clocks=(z["left"].clock,z["right"].clock),determinant=z["determinant"],cut=z["cut"]) for z in rows[:2]],
               transport_examples=[dict(carries=z["carries"],signed_impulse=z["signed_impulse"]) for z in transports[:1]])
        if a.full:r.update(native=native,pairs=rows,transports=transports)
        out.append(r)
    o=Overlap.replay(certified_bank(1472))
    actual=source_states(o);lock=literal_force_lock(o,16**2,1472//8)
    rows=[]
    for h in (1,2,5):
        native=PE.arrow(o,o.start,o.start+h,scaled=actual)
        hostile=PE.arrow(o,o.start,o.start+h,scaled=lock.scaled)
        A=EX.jstar_arrow(native,1);B=EX.jstar_arrow(native,-1)
        C=EX.jstar_arrow(hostile,1)
        assert A["lift"].z==B["lift"].z and A["lift"].s==-B["lift"].s
        assert A["lift"].z==EX.ONE.scale(native.end) and not native.raw_current
        assert A["lift"].s==C["lift"].s and native.start!=hostile.start
        f=((16**h*native.start,Q(1)),)
        for lane in native.signed_lanes:f,_=PE.convolution(f,((lane,1),))
        assert f==((native.end,1),)
        # Raw projected current is still faithful on the authenticated unwrapped edge.
        assert not PE.zero_current(PE.difference(f,((native.end,1),)))
        row=dict(h=h,signed_lanes=native.signed_lanes,actual_center=A["lift"].s,
                 reversed_center=B["lift"].s,wrong_entry_center=C["lift"].s,
                 actual_digest=digest(A),reversed_digest=digest(B),wrong_entry_digest=digest(C))
        if a.full:row.update(actual=A,reversed=B,wrong_entry=C)
        rows.append(row)
    result=dict(scope="Read-only pinned RZ/J*0 sister, exact current/gamma masks; declared chiral lift, no physical claim",
                atlases=out,jstar=rows)
    print(json.dumps(plain(result),sort_keys=True,indent=2))


if __name__=="__main__":main()
