"""Exact twin clock witness and full primary/carry replay."""
import argparse,hashlib,json,sys
from fractions import Fraction as F
import twin as T
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
def enc(x):
    if isinstance(x,F):return [x.numerator,x.denominator]
    raise TypeError(type(x))
def dump(x):return json.dumps(x,default=enc,sort_keys=True,separators=(",",":"))
def digest(x):return hashlib.sha256(dump(json.loads(dump(x))).encode()).hexdigest()
def shrink(x,k,full):
    x[k+"_sha256"]=digest(x[k])
    if not full:del x[k]
def build(full=False):
    rows,null,births,v,l=T.actual_ledger(320)
    points={};sheets={};roundtrips=[];formal=[]
    for p in (5,11):
        m={5:3,11:2}[p];g=T.return_point(p)
        points[str(p)]=dict(talisman_count=T.count(T.TAL,p),golden_count=T.count(T.GOLD,p),
                            return_order=m,return_point=g,return_parameter=T.formal_parameter(g))
        assert T.multiple(m,(5%p,11%p),T.GOLD,p) is None
        sheets[str(p)]=T.finite_sheet_counts(p)
        for e in (1,2,3,5,7):
            for n in (1,17,121):
                assert T.differential_series(n,p,2*e)==T.differential_series(n,p,2*e,True)
                for a in (0,1,p**e-1,(35*n+7)%p**e):
                    roundtrips.append(T.encode(n,p,e,a))
        for k in range(1,7):
            r=T.multiple(k,g);e=5
            u=T.modfrac(T.formal_parameter(r)/p,p,e)
            a=T.poly_eval(T.golden_poly(p,e),u,p**e)
            assert a==k
            formal.append(dict(p=p,k=k,parameter=T.formal_parameter(r),scaled_residue=u,charge=a))
    finite=[dict(p=p,e=e,order=T.dlog_two(p,e)[0],log3=T.dlog_two(p,e)[1]) for p in (5,11) for e in (1,2,3)]
    # Wrong truncated carry: two distinct deep jets have same residue at low depth.
    alias=[T.encode(21,5,3,a) for a in (1,26)]
    assert alias[0]["charge"]%25==alias[1]["charge"]%25 and alias[0]["golden_t"]!=alias[1]["golden_t"]
    out=dict(scope="formal local normalization with actual source primary/carry; not global isogeny or selected cancellation",
             clocks=len(v)-1,birth_count=len(births),source=rows,null=null,births=births,vertices=v,ledger=l,
             point_counts=points,finite_sheets=sheets,roundtrips=roundtrips,formal_multiples=formal,
             finite_logs=finite,alias=alias,max_depth={str(p):max(z["marks"][p]["depth"] for z in l) for p in (5,11)})
    for k in ("source","null","births","vertices","ledger","roundtrips","formal_multiples","alias"):shrink(out,k,full)
    return out
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(dump(build(a.full)))
