"""Deterministic exact receipts; --full retains complete rational arrays."""
import sys,json,hashlib
from fractions import Fraction as F
import quiet as Q
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
def enc(v):
    if isinstance(v,F):return [v.numerator,v.denominator]
    raise TypeError(type(v))
def encode(x):return json.dumps(x,default=enc,sort_keys=True,separators=(",",":")).encode()
def pack(x,summary,full):
    y=dict(summary,sha256=hashlib.sha256(encode(x)).hexdigest())
    if full:y["full"]=x
    return y
def sums(x):
    return {k:v for k,v in x.items() if k not in ("relative","filtered","signed_lags")}
def run(full=False):
    rows=Q.talisman(1024)
    nav=Q.N.journal(1024)
    for t in (2,8,31,101,638,1024):
        a=rows[t-1];b=nav[t]
        assert (a["H"],a["theta"],a["k"])==(b["H"],b["theta"],b["k"])
    reports=[]
    for params in ((64,8,1,3,4),(192,10,-3,8,5),(512,12,7,12,6)):
        z=Q.actual_report(nav,*params)
        reports.append(pack(z,{k:v for k,v in z.items() if k not in ("one","fleet")}|
                             {"one":sums(z["one"]),"fleet":sums(z["fleet"])},full))
    gate=Q.coupled_head_report(64,8,3,4,1,12)
    gate=pack(gate,{k:v for k,v in gate.items() if k not in ("head_bank","ledger")}|
                      {"ledger":sums(gate["ledger"])},full)
    ctr=Q.controls()
    controls=[pack(x,dict(shape=x["shape"],lock=sums(x["lock"]),rotor=sums(x["rotor"])),full) for x in ctr]
    order=Q.order_ledger(Q.phasor_midpoints(nav,64,8,1)[0],4)
    return dict(order_split=order,talisman=pack(rows,dict(clocks=len(rows),ternary_losses=sum(r["g"]!=r["reduced_g"] for r in rows),
               parent_samples=[2,8,31,101,638,1024]),full),
        shadows=[Q.shadow_admission(*p) for p in ((38,4,4),(158,19,19),(638,79,79))],
        actual=reports,coupled_head=gate,controls=controls,
        fleet_slopes=[Q.fleet_monotone(M,M+3) for M in (4,8,16)],
        charges=[Q.charge_check(nav,n,hs,ds) for n,hs,ds in
             ((64,[16,-1],[0,1]),(192,[1,1,-1],[0,1,2]),(512,[256,-16,1,-1],[0,1,0,0]))])
if __name__=="__main__":sys.stdout.buffer.write(encode(run("--full" in sys.argv))+b"\n")
