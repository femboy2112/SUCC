"""Exact carried replay and finite controls for CC theorems."""
import argparse,json,hashlib,sys
from fractions import Fraction as F
import coherence as C
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
def enc(x):
    if isinstance(x,F):return [x.numerator,x.denominator]
    raise TypeError(type(x))
def dump(x):return json.dumps(x,sort_keys=True,separators=(",",":"),default=enc)
def build(full=False):
    rows,null,births,v,l=C.triple_ledger(320)
    jets=C.signed_lane_ports(137,320,{5:25,11:11,13:13})
    for z in jets:assert z["raw"]==v[z["n"]]["P"]
    x={}
    for p in C.P:
        D=0
        while p**D<=8*65536:D+=1
        x[p]=C.epoch_certificate(p,65536,D)
    r=C.golden_return13();t=C.T.formal_parameter(r)
    formal=[]
    for k in range(1,5):
        z=C.T.multiple(k,r);u=C.T.modfrac(C.T.formal_parameter(z)/13,13,5)
        assert C.T.poly_eval(C.golden13(5),u,13**5)==k
        formal.append(dict(k=k,t=C.T.formal_parameter(z),charge=k))
    fft=[C.complete_orbit(p,e) for p in C.P for e in (1,2,3)]
    vd=[C.vdc_controls(2**24,d) for d in ({5:4,11:3,13:2},{5:10,11:6,13:1},{5:10,11:6,13:6})]
    assert [x["plan"]["case"] for x in vd]==[0,1,2]
    out=dict(scope="actual triple born-port mixing and non-saturating selected primitive lock; full cofactor OPEN",
             clocks=len(v)-1,birth_count=len(births),source=rows,null=null,births=births,vertices=v,
             ledger=l,born_ports=jets,fields=C.twelfth_field(),pole_matrix=C.primitive_matrix(),
             E13=dict(talisman_count=C.T.count(C.T.TAL,13),golden_count=C.T.count(C.T.GOLD,13),
                      return_order=7,return_parameter=t,sheets=C.T.finite_sheet_counts(13),formal=formal),
             epoch_scans=x,complete_orbits=fft,vdc=vd,phase_gap=C.selected_gap_receipts(),periodic_counter=[C.periodic_counter(q) for q in (12,24)],crew_gaps=[C.crew_gap(w) for w in (4,8,16)])
    for n in ("source","null","births","vertices","ledger","born_ports","vdc","phase_gap"):
        out[n+"_sha256"]=hashlib.sha256(dump(json.loads(dump(out[n]))).encode()).hexdigest()
        if not full:del out[n]
    return out
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--full",action="store_true")
    print(dump(build(a.parse_args().full)))
