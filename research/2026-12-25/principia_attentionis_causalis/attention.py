"""Native finite chronological attention, retaining the cemetery and marked source."""
from fractions import Fraction as F
from pathlib import Path
from math import ceil, floor
import importlib.util

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("attention_dgm", HERE.parent/"principia_dissipationis_gammae/dissipation.py")
D = importlib.util.module_from_spec(spec)
spec.loader.exec_module(D)
G, I, B, SCALE = D.G, D.I, D.B, D.S
SOURCE = G.V.S.D
Q = F(1, B)


def dot(a, b):
    assert len(a) == len(b)
    return sum((x*y for x,y in zip(a,b)), F())


def age_prior(s, q, n):
    """First n ages plus exact mass of ALL older ages (integer shape replay)."""
    if type(s) is not int or s < 1 or not 0 < q < 1 or n < 1:
        raise ValueError("positive integer shape, proper radix contraction and aperture")
    q = F(q)
    w = [(1-q)**s*c*q**j for j,c in enumerate(G.coefficients(s,n))]
    tail = 1-sum(w)
    assert 0 < tail < 1
    return w, tail


def compatibility(x):
    # IA's native primitive angular Green kernel; signed kernel, positive tilt.
    return 1+I.kernel(x)


def row(values, t, s, q=Q):
    """Absolute labels: slot 0 is unavailable-age cemetery, then 0,...,t.
    No future values enter a row. The cemetery is a mass, not a source sample.
    """
    ages, tail = age_prior(s,q,t+1)
    prior = [tail] + list(reversed(ages))
    tilt = [F(1)] + [compatibility(values[t]-values[j]) for j in range(t+1)]
    raw = [a*w for a,w in zip(prior,tilt)]
    z = sum(raw)
    p = [a/z for a in raw]
    assert sum(p) == 1 and all(a>0 for a in p)
    return dict(t=t,prior=prior,tilt=tilt,raw=raw,Z=z,p=p,tail=tail)


def derivative(old, new):
    """Common absolute label basis; cemetery persists, new birth appended."""
    assert len(new) == len(old)+1 and sum(old)==sum(new)==1
    g=new[-1]; r=[x/(1-g) for x in new[:-1]]
    historical=[(1-g)*(x-y) for x,y in zip(r,old)]+[F()]
    arrival=[-g*x for x in old]+[g]
    total=[x-y for x,y in zip(new,old+[F()])]
    assert all(x+y==z for x,y,z in zip(historical,arrival,total))
    assert sum(historical)==sum(arrival)==sum(total)==0
    return dict(g=g,conditional=r,historical=historical,arrival=arrival,delta=total)


def susceptibility(p, h):
    mu=dot(p,h)
    d=[x*(y-mu) for x,y in zip(p,h)]
    assert sum(d)==0
    return d


def secant(p, h, eps):
    """Exact positive linear tilt, not finite-difference approximation to exp."""
    mult=[1+eps*x for x in h]
    if not all(x>0 for x in mult):
        raise ValueError("positive tilt")
    z=dot(p,mult); pp=[x*y/z for x,y in zip(p,mult)]
    d=susceptibility(p,h)
    assert [x-y for x,y in zip(pp,p)]==[eps*x/z for x in d]
    return pp


def cross(p,a,b):
    """Bilinear covariance; no positivity asserted for signed cross terms."""
    lhs=dot(p,[x*y for x,y in zip(a,b)])-dot(p,a)*dot(p,b)
    rhs=sum((p[i]*p[j]*(a[i]-a[j])*(b[i]-b[j])
             for i in range(len(p)) for j in range(i)),F())
    assert lhs==rhs==dot(a,susceptibility(p,b))
    return lhs


def recover(rows, outputs):
    """Invert the triangular observable map given its frozen row ledger.
    Outputs omit cemetery PAYLOAD but do not renormalize its mass.
    """
    x=[]
    for r,y in zip(rows,outputs):
        p=r["p"]
        x.append((y-dot(p[1:-1],x))/p[-1])
    return x


def source(J, n, s, q=Q):
    history=G.source_history(J,n-1,F(1,2))
    values=history["v"]
    assert all(sum(l["force"] for l in marks)==g for marks,g in zip(history["lanes"],history["g"]))
    lower,upper=SOURCE.tail_interval(0,J+n+8)
    rows=[row(values,t,s,q) for t in range(n)]
    output=[dot(r["p"][1:],values[:t+1]) for t,r in enumerate(rows)]
    assert recover(rows,output)==values
    # Verify no future access by mutating every future mark.
    assert all(row(values[:t+1]+[x+F(3,7) for x in values[t+1:]],t,s,q)==r
               for t,r in enumerate(rows))
    derivatives=[derivative(a["p"],b["p"]) for a,b in zip(rows,rows[1:])]
    # Signed source direction: raw published four lanes, not fitted phases.
    lane_columns=[]
    for offset in range(4):
        v=[F()]+[m[offset]["force"] for m in history["lanes"]]
        # Cemetery and first source endpoint have no incoming force sample.
        lane_columns.append(v)
    responses=[]
    for t,r in enumerate(rows):
        p=r["p"]; h=[F()]+[sum(x[j] for x in lane_columns) for j in range(t+1)]
        ds=[susceptibility(p,[F()]+x[:t+1]) for x in lane_columns]
        direct=susceptibility(p,h)
        assert [sum(xs) for xs in zip(*ds)]==direct
        assert cross(p,h,h)>=0
        secant(p,h,F(1,100))
        responses.append(dict(lanes=ds,aggregate=direct,covariance=cross(p,h,h)))
    return dict(history=history,raw_seed=SOURCE.lifted_orbit(0),
                common_source_interval=[lower,upper],rows=rows,
                derivatives=derivatives,outputs=output,lane_responses=responses)


def phasor_cross(p, u, v):
    """Signed complex common-age covariance, checked by independent edge sum.
    Include cemetery as zero observable (labelled omission), with mass retained.
    """
    a=[D.ZERO]+[I.unit(x) for x in u]
    b=[D.ZERO]+[I.unit(x) for x in v]
    def mean(xs):
        return I.sum_boxes([D.scale(x,w) for x,w in zip(xs,p)])
    direct=D.sub(mean([I.mul(x,y) for x,y in zip(a,b)]),I.mul(mean(a),mean(b)))
    edges=I.sum_boxes([D.scale(I.mul(D.sub(a[i],a[j]),D.sub(b[i],b[j])),p[i]*p[j])
                       for i in range(len(p)) for j in range(i)])
    return dict(direct=direct,edges=edges,intersection=D.intersect(direct,edges))


def clock_row(values,t,s,q):
    """Outward huge-order Gamma prior; no exponential-size rational power."""
    lo,hi=G.interval_power(1-q,1-q,s)
    coeff=[c*q**a for a,c in enumerate(G.coefficients(s,t+1))]
    ages=[(max(F(),lo*c),min(F(1),hi*c)) for c in coeff]
    tail=(max(F(),1-sum(v[1] for v in ages)),min(F(1),1-sum(v[0] for v in ages)))
    prior=[tail]+list(reversed(ages))
    tilt=[F(1)]+[compatibility(values[t]-values[j]) for j in range(t+1)]
    raw=[(l*w,u*w) for (l,u),w in zip(prior,tilt)]
    z=(sum(x[0] for x in raw),sum(x[1] for x in raw))
    assert z[0]>0
    p=[(l/z[1],min(F(1),u/z[0])) for l,u in raw]
    assert sum(x[0] for x in p)<=1<=sum(x[1] for x in p)
    return dict(shape=s,q=q,p=p,prior=prior,Z=z,tail=tail)


def phasor_cross_bounds(p,u,v):
    a=[D.ZERO]+[I.unit(x) for x in u]
    b=[D.ZERO]+[I.unit(x) for x in v]
    def mean(xs):
        return I.sum_boxes([D.scale(x,w) for x,w in zip(xs,p)])
    direct=D.sub(mean([I.mul(x,y) for x,y in zip(a,b)]),I.mul(mean(a),mean(b)))
    edges=I.sum_boxes([D.scale(I.mul(D.sub(a[i],a[j]),D.sub(b[i],b[j])),
                               (p[i][0]*p[j][0],p[i][1]*p[j][1]))
                       for i in range(len(p)) for j in range(i)])
    return dict(direct=direct,edges=edges,intersection=D.intersect(direct,edges))


def cell(params,s):
    bank=G.DA.shell(*params)
    for block in bank["blocks"]:
        m=I.measure(bank,block,1,1,1)
        for mark in m["surviving"]:
            for c in mark["cells"]:
                r=c["receipt"]; n=r["n"]
                if n<2: continue
                u,v=r["primary"],r["complement"]
                lift=G.lift_cell(m,c,mark["p"],m["rows"])
                selected=[m["rows"][i] for i in c["indices"]]
                x=[a["ref"] for a in selected]
                assert all((a+b-z)%1==0 for a,b,z in zip(u,v,x))
                rows=[row(x,t,s,F(1,B**m["Q"])) for t in range(n)]
                result=[]
                q,_,clock_shape,_=G.shape(n,m["Q"],1)
                for t,r in enumerate(rows):
                    p=r["p"]
                    result.append(dict(row=r,raw_cross=cross(p,[F()]+u[:t+1],[F()]+v[:t+1]),
                        complex_cross=phasor_cross(p,u[:t+1],v[:t+1]),
                        clock=clock_row(x,t,clock_shape,q)))
                    result[-1]["clock_cross"]=phasor_cross_bounds(result[-1]["clock"]["p"],u[:t+1],v[:t+1])
                return dict(params=params,p=mark["p"],label=c["label"],Q=m["Q"],
                            selected=selected,lift=lift,primary=u,complement=v,rows=result,
                            source_interval=bank["source_interval"],excluded=bank["excluded"],lost=m["lost"])
    raise ValueError("no nontrivial source cell")


def stationary_controls():
    # Exact semigroup on two observed positions and absorbing cemetery.
    q=Q
    def matrix(s):
        r0,t0=age_prior(s,q,1);r1,t1=age_prior(s,q,2)
        return [[F(1),F(),F()],[t0,r0[0],F()],[t1,r1[1],r1[0]]]
    def mul(a,b):
        return [[dot(row,col) for col in zip(*b)] for row in a]
    assert mul(matrix(2),matrix(3))==matrix(5)
    # Conditioning away the cemetery fails the same semigroup.
    def cond(s):
        w,_=age_prior(s,q,2)
        return [[F(1),F()],[w[1]/sum(w),w[0]/sum(w)]]
    assert mul(cond(2),cond(3))!=cond(5)
    # Stationary but nonexponential tilt: compare age2 coefficient at orders 1+1 vs 2,
    # eliminating normalizers via division by age0.
    w0,w1,w2=F(1),F(1),F(2)
    one=[w0,w1*q,w2*q*q];two=[w0,2*w1*q,3*w2*q*q]
    conv2=2*one[0]*one[2]+one[1]**2
    assert conv2!=two[2]
    # Exponential tilt DOES recover the same family with new parameter.
    c=F(3,2);a,_=age_prior(3,q,8);b,_=age_prior(3,q*c,8)
    assert all(x*c**j*b[0]==y*a[0] for j,(x,y) in enumerate(zip(a,b)))
    # Phase-only rows cannot authenticate integer winding or global phase.
    x=[F(1,7),F(2,3),F(3,11)]
    assert row(x,2,3)==row([x[0]+1,x[1]-4,x[2]+7],2,3)
    assert row(x,2,3)==row([u+F(1,5) for u in x],2,3)
    # Positive adaptive selection manufactures a mean from exactly flat marginals.
    # Each endpoint has two ages with opposite signs (and a 4-point orthogonal bank).
    a=[1,-1,1,-1];b=[1,1,-1,-1]
    assert dot(a,b)==sum(a)==sum(b)==0
    adaptive=[F(2*(x+y)+(x*x+y*y),4+x+y) for x,y in zip(a,b)]
    assert sum(adaptive)/4==F(1,4) # (2+x)/(...) tilt 2+x
    return dict(cemetery=matrix(5),conditional_product=mul(cond(2),cond(3)),
                conditional_order5=cond(5),nonexponential=[conv2,two[2]],
                adaptive=adaptive,adaptive_mean=sum(adaptive)/4)


def fo_probe(start, count, first_age, width, h=1, polynomial=(1,)):
    """Native BBP tail probe; finite illustrative aperture (not asymptotic FO bank).
    All phasor and score envelopes outward. Unknown ages remain a separate mass.
    """
    if not count or first_age<0 or first_age+width>start or not h or not any(polynomial):
        raise ValueError("valid common endpoints and nonzero polynomial/character")
    s=max(1,round(F(width-1,2)*(1-Q)/Q))
    weights,tail=age_prior(s,Q,width)
    rows=[]; bound=F(1+B*B,B*B*6)
    m,M=1-bound,1+bound
    for n in range(start,start+count):
        turns=[]; ps=[]; scores=[]
        for j in range(width):
            a=first_age+j;birth=n-a
            lo=hi=F()
            # Shift in birth window, not age. Keep a certified native analytic tail.
            for ell,c in enumerate(polynomial):
                x,y=SOURCE.tail_interval(birth+ell,a+8)
                lo+=B**a*min(c*x,c*y)
                hi+=B**a*max(c*x,c*y)
            midpoint=(lo+hi)/2;rad=(hi-lo)/2
            turns.append(dict(age=a,birth=birth,interval=[lo,hi]))
            ps.append(D.pad(I.unit(h*midpoint),7*abs(h)*rad))
            center=compatibility(midpoint)
            lip=(1+Q)*rad
            scores.append((max(m,center-lip),min(M,center+lip)))
        zlo=sum(w*l for w,(l,u) in zip(weights,scores))
        zhi=sum(w*u for w,(l,u) in zip(weights,scores))
        # Any completion of omitted age slot, |value|<=1 and m<=score<=M.
        zlo+=m*tail;zhi+=M*tail
        plain=I.sum_boxes([D.scale(v,w) for w,v in zip(weights,ps)])
        weighted=I.sum_boxes([D.scale(v,(w*l,w*u)) for v,w,(l,u) in zip(ps,weights,scores)])
        full=D.scale(D.pad(weighted,M*tail),(1/zhi,1/zlo))
        rows.append(dict(n=n,turns=turns,score_bounds=scores,denominator=[zlo,zhi],
                         plain_known=plain,plain_completed=D.pad(plain,tail),
                         attention_completed=full))
    return dict(start=start,count=count,first_age=first_age,width=width,shape=s,h=h,
                polynomial=list(polynomial),weights=weights,tail=tail,rows=rows,
                means={key:D.avg([r[key] for r in rows])
                       for key in ("plain_known","plain_completed","attention_completed")})
