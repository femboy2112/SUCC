"""Deterministic compact receipt; --full carries every raw object used."""
import argparse,json,hashlib,sys
from fractions import Fraction as F
import rigidity as R
I=R.I

def enc(x):
    if isinstance(x,F):return [x.numerator,x.denominator]
    raise TypeError(type(x))
def dump(x):return json.dumps(x,sort_keys=True,separators=(",",":"),default=enc)
def digest(x):return hashlib.sha256(dump(json.loads(dump(x))).encode()).hexdigest()

def build(full=False):
    windows=[];summary=[]
    for J,t,h,s in ((3,2,1,3),(17,4,-3,5),(43,3,2,2),(67,5,-4,7),(101,2,3,4)):
        b=R.bridge(J,t,h,s);a=b["chart"];r=b["receiver"]
        # Original literal coefficients, including all denominator and CRT labels.
        literal=R.split(a,a["coefficients"]);int_tape=R.integral_tape(a,a["coefficients"])
        assert R.join(a,literal["g"],literal["origin"],literal["local"])==a["coefficients"]
        assert R.integral_join(a,int_tape)==a["coefficients"]
        v=[F((-1)**i,i+2) for i in range(t)]
        x=R.quotient_section(a,I.mv(b["quotient"]["maps"]["Fv"],v))
        p=R.coupled_probe(b,x);channels=R.coupled_channels(b)
        box=R.coupled_channel_box(channels,v)
        assert I.IO.overlaps(box,p["coupled_interval"])
        eps=min(c["margin"]/abs(I.dot(c["difference"],x)) for c in r["chamber"] if I.dot(c["difference"],x))/5
        sec=[]
        for e in (eps,-eps):
            pp=I.exact_step(a,r,x,e);dv=R.invert_row(a,r,pp)
            assert dv==[e*vv for vv in v];sec.append(dict(eps=e,row=pp,inverse_v=dv))
        dp=I.mv(r["dP"],x);assert R.invert_tangent(b["quotient"],dp)==v
        normalized=R.normalized_gamma(a,a["coefficients"],F(3,2))
        raw=R.raw_gamma(a,a["coefficients"],F(3,2))
        assert R.normalized_gamma(a,normalized["output"],F(-3,2))["output"]==a["coefficients"]
        assert R.raw_gamma(a,raw["output"],F(-3,2))["output"]==a["coefficients"]
        trans=R.quotient_transport(t,F(3,2))
        windows.append(dict(bridge=b,literal=literal,integer_tape=int_tape,
                            section=x,probe=p,coupled_channels=channels,channel_box=box,
                            secants=sec,probability_tangent=dp,normalized=normalized,raw=raw,transport=trans))
        summary.append(dict(J=J,t=t,h=h,s=s,dimension=4*(t+1),rank=t,
                            hidden=3*(t+1)+1,vertices=t+2,edges=len(b["graph"]["edges"]),
                            lower=p["constant"]["coupled_lower"],upper=p["constant"]["coupled_upper"],
                            channel_count=len(channels)))
    a=windows[1]["bridge"]["chart"];d=a["denominators"];x=R.zeros(len(d));x[0]=d[0];x[1]=-d[1]
    constant=[F(v,4) for v in d]
    boundary=R.normalized_gamma(a,constant,1)
    raw=R.raw_gamma(a,x,1)
    assert not any(R.split(a,x)["g"]) and any(raw["g"])
    assert not any(R.split(a,constant)["g"]) and any(boundary["g"])
    controls=dict(normalized_constant=boundary,raw_contrast=raw,
                  missing_last=I.mv(R.visible_maps(a["t"])["Z"],R.zeros(a["t"]-1)+[F(1)]),
                  universal=R.universal_bounds())
    payload=dict(windows=windows,controls=controls)
    out=dict(scope="fixed-anchor quotient, frozen midpoint work pullback; no selected asymptotic theorem",
             windows=summary,marked_coefficients=sum(z["dimension"] for z in summary),
             complementary_coordinates=sum(z["hidden"] for z in summary),
             twin_ports=sum(len(z["bridge"]["twin"]["ports"]) for z in windows),
             q_lane_marks=sum(sum(len(v) for v in z["bridge"]["q_lane_marks"]) for z in windows),
             graph_edges=sum(z["edges"] for z in summary),mixed_channels=sum(z["channel_count"] for z in summary),
             exact_secants=2*len(summary),raw_gamma_blocks=sum(len(z["raw"]["tape"]) for z in windows),
             uniform=R.universal_bounds())
    for k,v in payload.items():out[k+"_sha256"]=digest(v)
    if full:out["payload"]=payload
    return out
if __name__=="__main__":
    if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true")
    print(dump(build(p.parse_args().full)))
