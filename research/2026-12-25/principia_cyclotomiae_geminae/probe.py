"""Exact replay and compact digest receipt."""
import argparse,json,hashlib,sys
from fractions import Fraction as F
import geminae as G
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
def enc(x):
    if isinstance(x,F):return [x.numerator,x.denominator]
    raise TypeError(type(x))
def dump(x):return json.dumps(x,sort_keys=True,separators=(",",":"),default=enc)
def build(full=False):
    rows,null,births,v,l,t=G.carry_ledger(320)
    k=G.green()
    traces={d:G.trace_green(G.projector(d)) for d in G.DIV}
    assert sum(traces.values())==F(143,864)
    assert traces[12]==F(1,9)
    gt={s:G.gamma_trace(s) for s in (0,1,2,4,8)}
    assert all(z==G.closed_trace(s) for s,z in gt.items())
    local=[G.local(p,e) for p in (5,7,11) for e in (1,2,3,5,7)]
    mg=G.marked_gamma(v,F(3,2),48)
    alias=G.alias(); paths=G.path_replay(v)
    out=dict(scope="twelfth marked local normalization; not selected cancellation",clocks=len(v)-1,
             births_count=len(births),source=rows,null=null,births=births,vertices=v,primary_ledger=l,
             cyclotomic_marks=t,marked_gamma=mg,paths=paths,local=local,green=k,traces=traces,gamma_traces=gt,
             primitive_alias=alias,poles=G.pole_receipt())
    for n in ("source","null","births","vertices","primary_ledger","cyclotomic_marks","marked_gamma","paths"):
        out[n+"_sha256"]=hashlib.sha256(dump(json.loads(dump(out[n]))).encode()).hexdigest()
        if not full:del out[n]
    return out
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--full",action="store_true")
    print(dump(build(a.parse_args().full)))
