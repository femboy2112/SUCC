"""Exact source, complementary moment and mutation receipt; --full emits all payloads."""
import argparse,hashlib,json,sys
from fractions import Fraction as F
import support as S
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
    rows,null,births,rails,d=S.source(320);a=S.moments(d);b=S.mixed(a);dt=S.differences(d)
    # Full triangular exact flux identity, independent signed differences vs normalized mixed table.
    count=0
    for k,r in enumerate(dt):
        for n,v in enumerate(r):
            assert S.flux(a,n,k,b)==v
            count+=1
    assert all(v>0 for i,row in enumerate(b) for v in row)
    checks=[];poly=S.kernel_poly(32)
    for n,k in [(0,0),(0,1),(0,4),(1,0),(1,57),(2,126),(17,7),(41,19),(113,44)]:
        lo,hi=S.null_interval(n,k,32,poly)
        val=dt[k][n];assert lo<=val<=hi
        checks.append(dict(n=n,k=k,value=val,lo=lo,hi=hi))
    grids=[]
    for N in (4,16,64,128):
        z=S.bernstein(a,N)
        assert z["mean"]==a[1]
        assert z["second"]==a[2]+(a[1]-a[2])/N
        grids.append(z)
    ctrl=S.source_controls(rows,null,births,rails,d)
    out=dict(scope="literal null moments; exact reconstruction theorem in README; finite evidence only",
             clocks=len(d)-1,birth_count=len(births),source=rows,null=null,births=births,rails=rails,
             delta=d,normalized=a,delta_triangle=dt,mixed_triangle=b,flux_checks=count,
             origin_differences=[dt[k][0] for k in range(5)],mass=a[0],
             sign_crossings=S.sign_crossings(dt,range(5)),quadrature=checks,grids=grids,
             gram=[S.hankel_pivots(a,8,o) for o in (0,1)],
             finite_mutations=[S.finite_mutation(n) for n in (2,6,10)],controls=ctrl)
    for key in ("source","null","births","rails","delta","normalized","delta_triangle","mixed_triangle","quadrature","grids","gram","finite_mutations","controls"):
        shrink(out,key,full)
    return out
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");args=p.parse_args()
    print(dump(build(args.full)))
