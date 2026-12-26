"""Compact deterministic receipt; --full preserves the entire carry tape."""
import argparse,hashlib,json,sys
from fractions import Fraction as F
import interaction as I

def enc(x):
    if isinstance(x,F):return [x.numerator,x.denominator]
    raise TypeError(type(x))
def dump(x):return json.dumps(x,sort_keys=True,separators=(",",":"),default=enc)
def digest(x):return hashlib.sha256(dump(json.loads(dump(x))).encode()).hexdigest()

def build(full=False):
    charts=[]
    for J,t,s in ((0,2,3),(17,3,4),(43,4,2),(101,3,5)):
        a=I.source_chart(J,t);r=I.receiver(a,s)
        d=a["denominators"];v=[F((-1)**i,i+1) for i in range(len(d))]
        eps=min(c["margin"]/abs(I.dot(c["difference"],v)) for c in r["chamber"] if I.dot(c["difference"],v))/4
        secs=[I.exact_step(a,r,v,e) for e in (eps,-eps)]
        H=r["H"];T=I.lane_gamma(F(3,2),I.Q,a["labels"]);U=I.lane_gamma(F(-3,2),I.Q,a["labels"])
        Hs=I.congruence(H,U)
        assert I.congruence(Hs,T)==H
        M=I.moments(d,H,1);assert I.recover(d,M,1)==H
        charts.append(dict(chart=a,receiver=r,direction=v,epsilon=eps,secants=secs,
                           gamma=T,gamma_inverse=U,gamma_H=Hs,moments=M,
                           rank=I.rank(H),jet=I.mixed_jet(d,H,1,2)))
    graphs=[];paths=[]
    for end,start,h in ((16,11,1),(24,19,-3)):
        z=I.actual_graph(end,start,h)
        gap=I.rational_gap(z["graph"]);assert gap["lower"]>0
        channels=I.graph_moment_channels(z["graph"])
        graphs.append(dict(source=z,gap=gap,channels=channels))
        for d in (2,3,4):
            for affine in (False,True):
                paths.append(I.common_path_emission(z["twin"]["vertices"],start,d,h,F(3,2),affine,F(1,7)))
    selected=[I.selected_receiver(params,3) for params in ((160,1,2,80,2,-1),(320,0,1,150,1,1))]
    H=[[F(2),F(-1)],[F(-1),F(3)]];U=I.cayley(H,F(3,7))
    assert I.mm(I.tr(U),U)==I.eye(4)
    one=[[F(i==j==0) for j in range(4)] for i in range(4)]
    same=I.lag_gamma(2,I.Q,one,"common")
    separate=I.lag_gamma(2,I.Q,I.lag_gamma(2,I.Q,one,"left"),"right")
    assert same!=separate
    payload=dict(charts=charts,graphs=graphs,paths=paths,selected=selected,
                 controls=dict(cayley=U,shared=same,independent=separate))
    out=dict(scope="finite marked receiver; no selected asymptotic cancellation",
             source_windows=[dict(J=x["chart"]["J"],t=x["chart"]["t"],shape=x["receiver"]["shape"],
                                  dimension=len(x["chart"]["labels"]),rank=x["rank"]) for x in charts],
             source_marks=sum(len(x["chart"]["marks"]) for x in charts),
             twin_ports=sum(len(x["source"]["twin"]["ports"]) for x in graphs),
             graph_edges=sum(len(x["source"]["graph"]["edges"]) for x in graphs),
             exact_positive_gaps=[x["gap"]["lower"] for x in graphs],
             character_channels=sum(len(x["channels"]) for x in graphs),
             path_records=sum(len(x["paths"]) for x in paths),path_cases=len(paths),
             selected_cells=[dict(p=x["cell"]["p"],rows=len(x["records"]),
                                  signed_box=x["records"][-1]["ordinary"]["interval"]) for x in selected],
             shared_age_11=same[1][1],independent_age_11=separate[1][1])
    for k,v in payload.items():out[k+"_sha256"]=digest(v)
    if full:out["payload"]=payload
    return out
if __name__=="__main__":
    if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
    parser=argparse.ArgumentParser();parser.add_argument("--full",action="store_true")
    print(dump(build(parser.parse_args().full)))
