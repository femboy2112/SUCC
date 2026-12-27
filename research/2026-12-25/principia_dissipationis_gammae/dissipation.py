"""Signed common-history dissipation, with three independent interval evaluations."""
from fractions import Fraction as F
from math import floor, ceil, prod
from pathlib import Path
import importlib.util
P=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("diss_gc",P.parent/"principia_gammae_computationalis/computational.py")
G=importlib.util.module_from_spec(sp);sp.loader.exec_module(G)
I=G.IA; B=G.B; S=I.SCALE
ZERO=(0,0,0,0); ONE=(S,S,0,0)
def neg(a):return (-a[1],-a[0],-a[3],-a[2])
def sub(a,b):return I.add(a,neg(b))
def scale(a,w):
    if not isinstance(w,tuple):w=(F(w),F(w))
    x=[F(v)*u for v in a[:2] for u in w]
    y=[F(v)*u for v in a[2:] for u in w]
    return floor(min(x)),ceil(max(x)),floor(min(y)),ceil(max(y))
def intersect(*a):
    z=max(x[0] for x in a),min(x[1] for x in a),max(x[2] for x in a),min(x[3] for x in a)
    assert z[0]<=z[1] and z[2]<=z[3]
    return z
def avg(a):return I.divide(I.sum_boxes(a),len(a))
def pad(a,e):
    k=ceil(F(e)*S);return a[0]-k,a[1]+k,a[2]-k,a[3]+k

def split(u,v,kernel):
    n=len(u);assert n==len(v)==kernel["n"]
    w=kernel["weights"];r=kernel["multiplier"]
    aa,ae=I.spectrum(u);bb,be=I.spectrum(v)
    low=I.sum_boxes([scale(I.mul(aa[j],bb[-j%n]),r[j]) for j in range(n)])
    spectral=I.sum_boxes([scale(I.mul(aa[j],bb[-j%n]),(1-r[j][1],1-r[j][0])) for j in range(n)])
    a=[I.unit(x) for x in u];b=[I.unit(x) for x in v]
    z=[I.unit(x+y) for x,y in zip(u,v)]
    edge=scale(I.sum_boxes([scale(I.mul(sub(a[(t+j)%n],a[t]),sub(b[(t+j)%n],b[t])),w[j])
              for t in range(n) for j in range(n)]),F(1,2*n))
    factors=[];local=[]
    for t in range(n):
        f=sub(ONE,I.sum_boxes([scale(I.unit(u[(t+j)%n]-u[t]),w[j]) for j in range(n)]))
        factors.append(f);local.append(I.mul(z[t],f))
        assert f[1]>=0
    row=avg(local)
    residual=intersect(spectral,edge,row,sub(avg(z),low))
    retention=G.deficit(u,ae,kernel)["retention"]
    # The L2 error of the local residual port is at most the retained primary energy.
    def sq(x,y):
        return 0 if x<=0<=y else min(x*x,y*y)
    err_lower=F(sum(sq(g[0]-z0[1],g[1]-z0[0])+sq(g[2]-z0[3],g[3]-z0[2])
                    for g,z0 in zip(local,z)),n*S*S)
    assert err_lower<=retention[1]
    return dict(physical_mean=avg(z),low=low,residual=residual,spectral=spectral,edge=edge,row=row,
                factors=factors,local=local,retention=retention,port_error_lower=err_lower)

def mutation(bank,block,marked,Q,K):
    """One rational source-anchor shift, not independently tuned prime phases."""
    rows=block["rows"];lo,hi=bank["source_interval"]
    M=6*prod(m["p"] for m in bank["packet"])
    maxa=max(abs(t["coef"]) for t in rows)
    D=M*(1000*maxa+1)+1
    delta=F(round(-(lo+hi)*D/2),D)
    assert delta and all(delta.denominator%p for p in (2,3,*[m["p"] for m in bank["packet"]]))
    bound=max(abs(delta+lo),abs(delta+hi))*maxa
    out=[]
    for p in marked:
        for c in p["cells"]:
            ix=c["indices"];u=c["receipt"]["primary"];v=c["receipt"]["complement"]
            raw=[rows[i]["ref"]+rows[i]["coef"]*delta for i in ix]
            assert all(G.DG.project_primary(x,p["p"])==a for x,a in zip(raw,u))
            assert all(raw[j+1]-B**Q*raw[j]==rows[ix[j+1]]["ref"]-B**Q*rows[ix[j]]["ref"] for j in range(len(ix)-1))
            v2=[(x-a)%1 for x,a in zip(raw,u)]
            out.append(dict(p=p["p"],label=c["label"],weight=p["weight"]*len(ix),
                            result=split(u,v2,G.cyclic_kernel(len(ix),Q,K))))
    return dict(delta=delta,selected_turn_cap=bound,ports=out)

def measure(params,K=1):
    bank=G.DA.shell(*params);out=[]
    for block in bank["blocks"]:
        m=I.measure(bank,block,1,1,1);cells=[]
        for p in m["surviving"]:
            for c in p["cells"]:
                r=c["receipt"];n=r["n"]
                k=G.cyclic_kernel(n,m["Q"],K)
                cells.append(dict(p=p["p"],label=c["label"],indices=c["indices"],weight=p["weight"]*n,
                                  result=split(r["primary"],r["complement"],k),lift=G.lift_cell(m,c,p["p"],m["rows"])))
        if not cells:
            out.append(dict(status="empty",bank=bank,block=block,IA=m));continue
        W=sum(c["weight"] for c in cells)
        def aggregate(cs,key):
            return I.sum_boxes([scale(c["result"][key],F(c["weight"],W)) for c in cs])
        residual=aggregate(cells,"residual");low=aggregate(cells,"low")
        ref=intersect(I.add(residual,low),m["reference_mean"])
        mutant=mutation(bank,block,m["surviving"],m["Q"],K)
        out.append(dict(status="certified",IA=m,cells=cells,residual=residual,low=low,reference=ref,
                        mutation=mutant,mutant_residual=aggregate(mutant["ports"],"residual"),
                        mutant_mean=aggregate(mutant["ports"],"physical_mean")))
    return dict(bank=bank,blocks=out)

def triangle(s,N,k,h,r):
    """Literal selected triangular Gram, with certified common source aperture."""
    C=I.SC;m=B**k-1;c=h*m*(B**r-1)
    lo,width=C.aperture(s+N+8);A=lo+width/2
    turns=[c*B**(s+j)*A for j in range(N)]
    w=avg([I.unit(t) for t in turns]);wh=I.bounds_sq(w)
    full=I.sum_boxes([I.unit(turns[j]-turns[i]) for j in range(N) for i in range(j)])
    gram=(F(N, N*N)+F(2*full[0],S*N*N),F(N,N*N)+F(2*full[1],S*N*N))
    assert max(gram[0],wh[0])<=min(gram[1],wh[1])
    # Match CA first-representative lag pairs exactly via its source cuts.
    cuts={j:C.critical(m*B**(s+j)) for j in range(1,N)}
    first={}
    for j,J in cuts.items():first.setdefault(J,j)
    good=[];excluded=[];err=F()
    for j in range(1,N):
        J=cuts[j]
        for i in range(j):
            d=J-s-i
            if d<1 or first[J]!=j or first.get(J+r)!=j+r or j+r>=N or J>s+j:
                excluded.append((i,j));continue
            qp=m*(B**(s+j+r)-B**(s+i+r));q=m*(B**(s+j)-B**(s+i))
            x=h*(qp*G.V.upper(J+r)-q*G.V.upper(J))
            a=h*(qp-q);assert a* A==turns[j]-turns[i]
            err+=7*(abs(a*A-x)+abs(a)*width/2)
            good.append(dict(i=i,j=j,J=J,d=d,ref=x,coef=a))
    ref=I.sum_boxes([I.unit(t["ref"]) for t in good])
    # Missing pairs, source displacement, interval rounding; compare midpoint Gram.
    gap=F(2,N*N)*(len(excluded)+err)
    rr=(F(1,N)+F(2*ref[0],S*N*N)-gap,F(1,N)+F(2*ref[1],S*N*N)+gap)
    assert max(rr[0],gram[0])<=min(rr[1],gram[1])
    return dict(s=s,N=N,k=k,h=h,r=r,source=[lo,lo+width],gram=gram,weyl=wh,reference=ref,
                gap=gap,covered=len(good),excluded=excluded,rows=good)

def gamma_age_weights(M):
    """Shifted NB law on a bank of M ages; excluded tail not renormalized."""
    assert M>=4
    q=F(1,B);shape=round(F(M-1,2)*(1-q)/q)
    a=G.coefficients(shape,M);w=[(1-q)**shape*q**j*v for j,v in enumerate(a)]
    return dict(M=M,q=q,shape=shape,weights=w,tail=1-sum(w),l2=sum(x*x for x in w))

def controls():
    q=17;u=[F(j*j,q) for j in range(q)];K=G.cyclic_kernel(q,1,1)
    aligned=split(u,[(-x)%1 for x in u],K)
    # Both ports dissipate but their signed cross-overlap can cancel.
    opposed=split(u,[(F(j,q)-x)%1 for j,x in enumerate(u)],K)
    assert aligned["residual"][0]>S//2
    assert abs(opposed["residual"][0])<S//2 and abs(opposed["residual"][1])<S//2
    return dict(aligned=aligned,opposed=opposed)
