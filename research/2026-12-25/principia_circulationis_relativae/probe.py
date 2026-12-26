"""Exact geometry, selected BBP/Talisman horizons and communication certificates."""
from fractions import Fraction as F
from math import isqrt,lcm
from functools import lru_cache
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import gzip,hashlib,json,sys
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
ROOT=Path(__file__).resolve().parent
def load(name,path):
    spec=spec_from_file_location(name,path);m=module_from_spec(spec);spec.loader.exec_module(m);return m
IC=load("cr_ic",ROOT.parent/"principia_innovationis_causalis/probe.py")
AR,RE=IC.AR,IC.RE
def floor(x):return F(x)//1
def ceil(x):return -floor(-x)
def width(I):return I[1]-I[0]
def inside(I,x):return I[0]<=x<=I[1]
def overlap(I,J):return max(I[0],J[0])<=min(I[1],J[1])
def subset(I,J):return J[0]<=I[0]<=I[1]<=J[1]
def scale(I,c):
    a,b=I;return (c*a,c*b) if c>=0 else (c*b,c*a)
def sub(I,J):return (I[0]-J[1],I[1]-J[0])
def point(x):return (x,x)
def roundI(I,p):
    q=2**p;return (F(floor(q*I[0]),q),F(ceil(q*I[1]),q))
def sqrtI(I,p):
    q=2**p
    lo=isqrt(floor(q*q*I[0]));hi=isqrt(floor(q*q*I[1]))
    if F(hi*hi,q*q)<I[1]:hi+=1
    assert F(lo*lo,q*q)<=I[0]<=I[1]<=F(hi*hi,q*q)
    return F(lo,q),F(hi,q)
def divI(I,J):
    assert J[0]>0 and I[0]>=0
    return (I[0]/J[1],I[1]/J[0])
@lru_cache(None)
def geo_bank(maxm):
    # Fixed generous dyadic working precision. Check certified width, no floating or pi input.
    p=4*maxm+40;h=c=sqrtI(point(F(1,2)),p);rows=[]
    for m in range(maxm+1):
        M=4*2**m;L=scale(h,M);U=scale(divI(h,c),M)
        G=roundI((L[0],U[1]),p)
        assert F(4,M*M)<=width(G)<=F(128,M*M)
        assert L[1]-G[0]<=F(1,64*4**m)
        if rows:assert subset(G,rows[-1]["G"])
        rows.append(dict(m=m,M=M,p=p,h=h,c=c,G=G))
        cp=sqrtI(((1+c[0])/2,(1+c[1])/2),p)
        h=roundI(divI(h,scale(cp,2)),p);c=cp
    return rows
def rational_polygon(n):
    pts=[(F(n*n-i*i,n*n+i*i),F(2*n*i,n*n+i*i)) for i in range(n+1)]
    L=U=F(0)
    A=RE.chart(F(1,4));AI=RE.inv(A);G=RE.mm(RE.transpose(A),A)
    # Passive coordinates and oriented area agree exactly, including metric.
    for x,y in zip(pts,pts[1:]):
        det=x[0]*y[1]-x[1]*y[0];dot=RE.dot(x,y);assert det>0
        a,b=RE.mv(AI,x),RE.mv(AI,y)
        assert RE.dot(a,RE.mv(G,b))==dot
        assert RE.det(A)*(a[0]*b[1]-a[1]*b[0])==det
        L+=det/2;U+=det/(1+dot)
    return 4*L,4*U
@lru_cache(None)
def g(n):
    x=8*n-7;v=F(4,x)-F(2,x+3)-F(1,x+4)-F(1,x+5)
    assert v==F(6,x*(x+3))+F(4,x*(x+4))+F(5,x*(x+5)) and v>0
    return v
@lru_cache(None)
def bbp_bank(N):
    S=F(0);out=[]
    for n in range(1,N+1):
        S+=g(n)/16**(n-1)
        I=(S+g(n+1)/16**n,S+F(16,15)*g(n+1)/16**n)
        assert width(I)==g(n+1)/(15*16**n)
        if out:assert subset(I,out[-1]["B"])
        out.append(dict(N=n,S=S,B=I))
    return out
def tail(n,s):
    ps=sum((g(n+r)/16**r for r in range(1,s+1)),F(0));v=g(n+s+1)/16**s
    I=(ps+v/16,ps+v/15)
    assert width(I)==v/240
    return I
def deck_count(I,a,H,d=1,r=0):
    assert H%d==0 and 0<=r<d
    l,u=I;lo=ceil((H*(l-a)-r)/d);hi=floor((H*(u-a)-r)/d)
    K=min(H//d,max(0,hi-lo+1))
    if width(I)>=1:assert K==H//d
    else:assert abs(F(K)-F(H,d)*width(I))<=1
    return dict(count=K,lo=lo,hi=hi,H=H,d=d,r=r,a=a,winding=(floor(l),floor(u)))
def contains_k(c,k):
    H,d,r=c["H"],c["d"],c["r"]
    if k%d!=r:return False
    i=(k-r)//d;Q=H//d
    return ceil(F(c["lo"]-i,Q))<=floor(F(c["hi"]-i,Q))
def bitprefix(I,N):
    q=16**N;l,u=I
    assert l<u
    a,b=floor(q*l),ceil(q*u)-1;K=b-a+1
    assert K>=1 and K>=q*width(I)
    return dict(lo=a,hi=b,K=K,bits=(K-1).bit_length())
def floor_cert(I):
    a,b=map(floor,I);return a if a==b else None
def cofactor(row,geo,bbp):
    n,H,k=row["n"],row["H"],row["k"];a=row["v"]/H
    assert row["phase"]==a+F(k,H) and bbp[n-1]["S"]*16**(n-1)==row["P"]
    first=next(d for d in geo if width(d["G"])*16**(n-1)<F(1,2*H))
    m=first["m"];s=0
    while g(n+s+1)/(240*16**s)>=F(1,2*H):s+=1
    def report(G,s):
        T=tail(n,s);I=sub(scale(G,16**(n-1)),T)
        assert inside(I,row["P"])
        c=deck_count(I,a,H);assert contains_k(c,k)
        return dict(s=s,geometry=G,tail=T,raw_interval=I,deck=c)
    matched=report(geo[n]["G"],0);geomonly=report(first["G"],0);joint=report(first["G"],s)
    assert joint["deck"]["count"]==1
    YG=scale(geo[min(len(geo)-1,m+12)]["G"],16**(n-1))
    YB=scale(bbp[n+24]["B"],16**(n-1))
    assert overlap(YG,YB)
    WG,WB=floor_cert(YG),floor_cert(YB)
    dg,db=floor_cert(scale(YG,16)),floor_cert(scale(YB,16))
    assert WG is not None and WB==WG and dg is not None and db==dg
    kap=WG-row["W"];assert kap in (0,1)
    # Record previous width if available, and exact independent origin digit.
    return dict(n=n,H=H,m=m,s=s,source={key:v for key,v in row.items() if key not in ("shadow",)},a=a,matched=matched,geometry_only=geomonly,joint=joint,previous_geometry_width=width(geo[m-1]["G"])*16**(n-1) if m else None,previous_tail_width=g(n+s)/(240*16**(s-1)) if s else None,YG=YG,YB=YB,W=WG,kappa=kap,digit=dg-16*WG)
def ap_verify(k,j,t,geo,bbp):
    n=AR.AP.Native(k,j+t);r=AR.replay(k,j,n.cut[j],t)
    assert r["ref"]==n.om[j:j+t+1] and r["force"]==n.kicks[j:j+t]
    rows=[]
    for i,omega in enumerate(r["ref"]):
        clock=j+i;J=r["cuts"][i];A=F(15,16)*(16**k-1)*16**clock
        e=g(J+1)-g(J+2);S=(16**k-1)*16**(clock-J)
        bound=(S*e/16,S*e/15)
        G=geo[2*(clock+k)+28]["G"];B=bbp[clock+k+24]["B"]
        rg=sub(point(omega),scale(G,A));rb=sub(point(omega),scale(B,A))
        assert subset(rg,bound) and subset(rb,bound) and overlap(rg,rb)
        rows.append(dict(j=clock,J=J,omega=omega,W=n.W[clock],Gamma=n.gam[clock],f=r["force"][i] if i<t else None,lanes=r["lanes"][i] if i<t else None,signed_w=n.w[clock] if i<t else None,A=A,bound=bound,geometric=rg,bbp=rb))
    return dict(k=k,j=j,t=t,rows=rows)
def dist(I):
    l,u=I
    def d(x):return abs(x-floor(x+F(1,2)))
    lo=F(0) if ceil(l)<=floor(u) else min(d(l),d(u))
    hi=F(1,2) if ceil(l-F(1,2))<=floor(u-F(1,2)) else max(d(l),d(u))
    assert 0<=lo<=hi<=F(1,2);return lo,hi
def ref(m,geo):
    q=2**(2*m+6);return F(floor(q*geo[m]["G"][0]),q)
def first_escape(m,geo,IG,IB,rho=F(1,32)):
    r=ref(m,geo);Dg=sub(IG,point(r));Db=sub(IB,point(r))
    assert Dg[0]>0 and Db[0]>0
    j=0;previous=None
    while True:
        dg=dist(scale(Dg,16**j));db=dist(scale(Db,16**j))
        if dg[0]>=rho and db[0]>=rho:break
        assert dg[1]<rho and db[1]<rho
        previous=(dg,db);j+=1
        assert j<200
    assert rho<=16**j*Dg[0]<=16**j*Dg[1]<=16*rho or j==0
    assert j==m//2 and F(1,8*4**m)<Dg[0]<=Dg[1]<F(1,2*4**m)
    return dict(m=m,r=r,threshold=rho,j=j,previous=previous,geometric=dg,bbp=db,seed_error_G=Dg,seed_error_B=Db)
def bank_escape(bank,starts,IG,IB):
    Q=lcm(*(x.denominator for x in bank));rows=[]
    for a in starts:
        for j in range(a,a+100):
            A=dist(scale(IG,Q*16**j));B=dist(scale(IB,Q*16**j))
            if A[0]>=F(1,17) and B[0]>=F(1,17):
                dg=[dist(scale(sub(IG,point(r)),16**j)) for r in bank];db=[dist(scale(sub(IB,point(r)),16**j)) for r in bank]
                assert min(x[0] for x in dg+db)>=F(1,17*Q)
                rows.append(dict(start=a,j=j,Q=Q,bank=bank,harmonic_G=A,harmonic_B=B,dist_G=dg,dist_B=db));break
            assert A[1]<F(1,17) and B[1]<F(1,17)
        else:raise AssertionError("no finite escape in declared probe")
    return rows
def rails(schedule,geo,IG,IB):
    refs=[ref(m,geo) for m in schedule];coeff=[];marks=[]
    for j,r in enumerate(refs):
        a=16**j;t=-a*r
        G=sub(scale(IG,a),point(-t));B=sub(scale(IB,a),point(-t))
        N=floor_cert(sub(G,point(-F(1,2))))
        assert N is not None and N==floor_cert(sub(B,point(-F(1,2))))
        coeff.append((a,t-N));marks.append(dict(j=j,m=schedule[j],r=r,winding=N,dG=sub(G,point(N)),dB=sub(B,point(N))))
    seams=[]
    for j in range(len(refs)-1):
        c=16**(j+1)*(refs[j+1]-refs[j]);ell=marks[j+1]["winding"]-16*marks[j]["winding"]
        assert coeff[j+1]==(16*coeff[j][0],16*coeff[j][1]-c-ell)
        seams.append(dict(c=c,ell=ell))
    for j in range(len(refs)-1):
        L=len(refs)-1-j
        future=sum(((s["c"]+s["ell"])/16**(i+1) for i,s in enumerate(seams[j:])),F(0))
        assert coeff[j]==(F(coeff[-1][0],16**L),future+coeff[-1][1]/16**L)
    locked=max(abs(x) for r in marks for x in r["dG"]+r["dB"])<=F(1,256)
    if locked:
        assert all(s["ell"]==0 for s in seams) and max(abs(s["c"]) for s in seams)+F(17,256)<1
    return dict(schedule=schedule,marks=marks,coeff=coeff,seams=seams,locked=locked)
def controls(geo,bbp):
    # Algebraic transgression at rational probes (d log ratio evaluated rationally).
    algebra=[]
    for n in range(1,33):
        u=F(n-1,32);B=(4-2*u**3-u**4-u**5)/(1-u**8/16);G=4/(1+(1-u)**2)
        dlog=-4*u/(2-u*u)-4*(u-1)/(1+(u-1)**2)
        assert B==G+dlog;algebra.append((u,B,G,dlog))
    # Sparse irrational finite-prefix model (not pi): zero gaps, eventual first-escape does not yield density.
    # Rational truncation plus positive omitted digit bound.
    sparse=[1,2,6,24,120,720];X=sum((F(1,16**n) for n in sparse[:-1]),F(0))
    assert floor(X*16**120)%16==1 and all(floor(X*16**j)%16==0 for j in range(25,120))
    # Rational periodic 1/17 boundary.
    assert all(dist(point(F(16**j,17)))==(F(1,17),F(1,17)) for j in range(12))
    # Direct enumeration of half-open prefix and closed deck cells.
    grids=[]
    for I in [(F(1,16),F(3,16)),(F(1,17),F(2,17)),(F(-1,7),F(1,5)),(F(0),F(1))]:
        for N in [1,2]:
            c=bitprefix(I,N);q=16**N
            got=[k for k in range(floor(q*I[0])-1,ceil(q*I[1])+1) if max(I[0],F(k,q))<min(I[1],F(k+1,q))]
            assert len(got)==c["K"] and got==list(range(c["lo"],c["hi"]+1))
            grids.append((I,N,c))
    return dict(transgression=algebra,rational_polygon=[(n,rational_polygon(n)) for n in [2,3,8,16,23,32]],prefix=grids,sparse=sparse)
def run():
    geo=geo_bank(720);bbp=bbp_bank(280)
    IG=geo[550]["G"];IB=bbp[259]["B"];assert overlap(IG,IB)
    ctrl=controls(geo,bbp)
    for _,G in ctrl["rational_polygon"]:assert overlap(G,IB) and subset(IG,G)
    lc=IC.lc(192);ns=[1,2,3,4,8,16,24,32,48,64,96,128,160,192]
    rows=[cofactor(lc[n-1],geo,bbp) for n in ns]
    # Two methods overlap at matched and deliberately unmatched clocks.
    checks=[]
    for m,n in [(0,1),(2,3),(8,5),(12,11),(24,13),(31,29),(48,23),(64,51),(96,80),(128,97)]:
        G=geo[m]["G"];B=bbp[n-1]["B"];assert overlap(G,B)
        checks.append(dict(m=m,N=n,G=G,B=B,S=bbp[n-1]["S"],communication=bitprefix(G,n)))
    frozen=[first_escape(m,geo,IG,IB) for m in [0,1,2,4,8,12,16,24,32,48,64,80,96]]
    banks=bank_escape([F(22,7),F(157,50),F(355,113),ref(4,geo)],list(range(25))+list(range(64,81))+list(range(120,129)),IG,IB)
    aps=[ap_verify(k,j,t,geo,bbp) for k,j,t in [(1,0,8),(2,8,9),(3,19,8),(4,32,10),(2,57,8),(5,80,9)]]
    rail=[rails([4]*25,geo,IG,IB),rails([2*n+6 for n in range(25)],geo,IG,IB)]
    assert not rail[0]["locked"] and rail[1]["locked"]
    return dict(dual=rows,geometry=checks,escape=frozen,bank=banks,ap=aps,rail=rail,controls=ctrl,independent_enclosures=dict(G=IG,B=IB))
def ser(x):
    if isinstance(x,F):return str(x)
    raise TypeError(type(x))
def main():
    r=run();raw=json.dumps(r,sort_keys=True,default=ser,separators=(",",":")).encode();data=gzip.compress(raw,mtime=0)
    for p in ROOT.glob("receipt.json.gz.part*"):p.unlink()
    parts=[]
    for i in range(0,len(data),49152):
        b=data[i:i+49152];p=ROOT/("receipt.json.gz.part%02d"%(i//49152));p.write_bytes(b);parts.append(dict(name=p.name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
    manifest=dict(bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),raw_sha256=hashlib.sha256(raw).hexdigest(),parts=parts)
    (ROOT/"RECEIPT_MANIFEST.json").write_text(json.dumps(manifest,indent=2)+"\n")
    res=dict(dual=[dict(n=x["n"],m=x["m"],s=x["s"],H_bits=x["H"].bit_length(),matched=x["matched"]["deck"]["count"],geometry_only=x["geometry_only"]["deck"]["count"],joint=x["joint"]["deck"]["count"],kappa=x["kappa"],digit=x["digit"]) for x in r["dual"]],geometry=len(r["geometry"]),escape=[(x["m"],x["j"]) for x in r["escape"]],bank=[(x["start"],x["j"]) for x in r["bank"]],ap_states=sum(len(a["rows"]) for a in r["ap"]),ap_zero_kicks=sum(y["f"]==0 for a in r["ap"] for y in a["rows"] if y["f"] is not None),rail=[dict(locked=x["locked"],nonzero_seams=sum(s["ell"]!=0 for s in x["seams"])) for x in r["rail"]])
    (ROOT/"RESULTS.json").write_text(json.dumps(res,indent=2)+"\n");print(json.dumps(res))
if __name__=="__main__":main()
