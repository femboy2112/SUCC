"""Deterministic bridge receipts; --full keeps every computed source/report array."""
import sys,json,hashlib
from fractions import Fraction as F
from pathlib import Path
import bridge as V
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
def encode(x):
    def enc(v):
        if isinstance(v,F):return [v.numerator,v.denominator]
        raise TypeError(type(v))
    return json.dumps(x,default=enc,sort_keys=True,separators=(",",":")).encode()
def digest(x):return hashlib.sha256(encode(x)).hexdigest()
def pack(z,summary,full):
    summary=dict(summary,sha256=digest(z))
    if full:summary["full"]=z
    return summary
def run(full=False):
    euler=[]
    for H,p,s in ((10,3,F(1,2)),(13,5,F(-2,3)),(16,11,F(3,2))):
        z=V.euler_jet(H,p,s)
        euler.append(pack(z,dict(H=H,p=p,order=s,addresses=len(z["bank"]),
                                last_primary=z["primary"][-1],last_lift=z["lift"][-1]),full))
    sew=V.all_prime_sew(17)
    switches=[V.switch_bridge(*x) for x in ((16,11,3,1),(16,3,4,3),(16,5,3,1,"local"))]
    fleet=[]
    for width in (4,8,16,32):
        z=V.crew_prior(width)
        fleet.append(pack(z,{k:z[k] for k in ("width","shape_count","weights","tail","max_cap","l2","tail_cap")},full))
    frames=[V.native_frame(n) for n in (18,23)]
    heads=[]
    for params in ((64,8,3,4,1),(192,12,5,6,-3),(512,12,7,8,16)):
        z=V.heterodyne(*params)
        single=V.heterodyne(*params,crew=False)
        heads.append(pack(z,dict(params=params,shape_count=z["crew"]["shape_count"],
            tail=z["tail"],means=z["means"],single_means=single["means"],
            single_tail=single["tail"],single_sha256=digest(single)),full))
        if full:heads[-1]["single_full"]=single
    m=V.origin_mutation(48,5,3,4,1)
    mutation=pack(m,dict(delta=m["delta"],selected_turn_cap=m["selected_turn_cap"],primes=m["primes"],
                     native_means=m["native"]["means"],mutant_means=m["mutant"]["means"]),full)
    return dict(euler=euler,sewing=pack(sew,dict(H=17,last=sew["prefix"][-1]),full),
        divisors=[V.divisor_operator(a) for a in (1,4,9,12,21,45,60,78)],
        switches=switches,frames=frames,controls=V.bridge_controls(),
        fleet=fleet,heads=heads,mutation=mutation)
if __name__=="__main__":
    v=encode(run("--full" in sys.argv))+b"\n"
    if "--write" in sys.argv:Path(__file__).with_name("receipt.json").write_bytes(v)
    else:sys.stdout.buffer.write(v)
