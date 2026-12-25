"""RT exact source, conductor, confluent jets and directed phase calibrations."""
import importlib.util
import hashlib
import gzip
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("fo",HERE.parent/"principia_fibrae_originis"/"probe.py")
fo=importlib.util.module_from_spec(sp);sp.loader.exec_module(fo)
go=fo.go
b=16
sys.set_int_max_str_digits(0)

def lanes(n,W):
    if W=="P":return [(4,8*n-7),(-2,8*n-4),(-1,8*n-3),(-1,8*n-2)]
    if W=="Q":return [(4,8*n-6),(2,8*n-5),(2,8*n-4),(-1,2*(8*n-1))]
    raise ValueError(W)

def force(n,W):return sum((F(c,d) for c,d in lanes(n,W)),F())
def mark(c,d):
    q=[(p,k,F(c*pow(d//k,-1,k)%k,k)) for p,k in go.factor(d)]
    winding=F(c,d)-sum((r[2] for r in q),F())
    assert winding.denominator==1
    return dict(c=c,d=d,primary=q,winding=winding)

def history(last):
    H=1;a=F();k=0;V=P=Q=delta=F()
    rows=[dict(n=0,P=P,Q=Q,delta=delta,H=H,a=a,k=k,V=V)]
    for n in range(1,last+1):
        p,q=force(n,"P"),force(n,"Q")
        P=b*P+p;Q=b*Q+q
        dn=P-Q;d=dn-b*delta
        h=2*n-1
        EP=math.lcm(h,4*n-1,8*n-7,8*n-3)
        EQ=math.lcm(h,4*n-3,8*n-5,8*n-1)
        g=math.gcd(EP,EQ);G=math.gcd(p.denominator,q.denominator)
        assert g==math.lcm(3,h)
        assert G==g//(3 if n%9==8 else 1)
        E=math.lcm(EP,EQ);A=EP//g;B=EQ//g;s=E*d
        assert s.denominator==1
        gamma=F((int(s)*pow(B,-1,A))%A,EP) if A>1 else F()
        V=b*V+gamma
        newH=math.lcm(H,g)
        newa=(newH*V%1)/newH
        c=newH*(b*a+gamma-newa)
        assert c.denominator==1
        newk=(b*(newH//H)*k+int(c))%newH
        assert V%1==newa+F(newk,newH)
        assert P-V==3*b**(n-1)
        assert p-gamma==(3 if n==1 else 0)
        rows.append(dict(n=n,P=P,Q=Q,delta=dn,p=p,q=q,d=d,
                         EP=EP,EQ=EQ,g=g,G=G,gamma=gamma,V=V,
                         H=newH,a=newa,k=newk,c=c,
                         Pmarks=[mark(*x) for x in lanes(n,"P")],
                         Qmarks=[mark(*x) for x in lanes(n,"Q")]))
        H,a,k,delta=newH,newa,newk,dn
    return rows

def tail(n,W,depth=16):
    s=sum((force(n+j,W)/b**j for j in range(1,depth+1)),F())
    return [s,s+force(n+depth+1,W)/(15*b**depth)]

def binomial(x,N):
    a=[F(1)]
    for k in range(1,N+1):a.append(a[-1]*(x-k+1)/k)
    return a

def series(N):
    p=binomial(F(-1,8),N);q=binomial(F(1,8),N)
    r=[F(1)]
    for k in range(1,N+1):r.append(sum(q[j]*r[k-j] for j in range(1,k+1)))
    return [x-y for x,y in zip(p,r)]

def nullvec(M,n):
    M=[list(map(F,row)) for row in M];piv=[];r=0
    for j in range(n):
        k=next((k for k in range(r,len(M)) if M[k][j]),None)
        if k is None:continue
        M[r],M[k]=M[k],M[r];v=M[r][j];M[r]=[x/v for x in M[r]]
        for k in range(len(M)):
            if k!=r:
                v=M[k][j];M[k]=[x-v*y for x,y in zip(M[k],M[r])]
        piv.append(j);r+=1
    out=[F(0)]*n;j=next(j for j in range(n) if j not in piv);out[j]=1
    for k,i in enumerate(piv):out[i]=-M[k][j]
    return out

def jets(L):
    cs=series(2*L)
    H=[[(-1)**(i+j+1)*cs[i+j+1] for j in range(L)] for i in range(L)]
    U=[r.copy() for r in H];piv=[]
    for i in range(L):
        d=U[i][i];assert d>0;piv.append(d)
        for j in range(i+1,L):
            q=U[j][i]/d
            for k in range(i,L):U[j][k]-=q*U[i][k]
    A=nullvec([[cs[i-j] for j in range(L)] for i in range(L,2*L-1)],L)
    cv=lambda i:sum((A[j]*cs[i-j] for j in range(min(i,L-1)+1)),F())
    B=[-cv(i) for i in range(L)]
    scale=math.lcm(*(F(x).denominator for x in A+B))
    A=[int(scale*x) for x in A];B=[int(scale*x) for x in B]
    coeff=[cv(i)+(B[i] if i<L else 0) for i in range(2*L)]
    assert coeff[:-1]==[0]*(2*L-1) and coeff[-1]!=0
    # Independent literal polynomial calculation in x, no ratio/cauchy input:
    # express A(y-1),B(y-1) in monomials y=x^8, then multiply full P,Q.
    def expand(a):
        return [sum(a[j]*math.comb(j,k)*(-1)**(j-k) for j in range(k,L)) for k in range(L)]
    AP,BQ=expand(A),expand(B)
    poly={}
    for z,W in ((AP,[(0,8),(3,-4),(4,-2),(5,-2)]),(BQ,[(1,8),(2,4),(3,4),(6,-1)])):
        for i,k in enumerate(z):
            for j,c in W:poly[8*i+j]=poly.get(8*i+j,0)+k*c
    literal=[sum(c*math.comb(j,i) for j,c in poly.items() if j>=i) for i in range(2*L)]
    assert literal[:-1]==[0]*(2*L-1) and literal[-1]!=0
    assert literal[-1]==15*8**(2*L-1)*coeff[-1]
    return dict(L=L,A_in_y_minus_one=A,B_in_y_minus_one=B,pivots=piv,
                first_coefficient=coeff[-1],literal_2P2Q_jet=literal)

def shadow(rows,M,last):
    J=M+1;P=rows[M]["P"];Q=rows[M]["Q"]
    m=math.ceil(b*P+rows[J]["p"]+F(2,rows[J]["G"]))
    target=F(m,b**J);d=b**M*target-P;out=[]
    for n in range(J,last+1):
        r=rows[n];g=r["G"];x=b*d-r["p"]
        e=F(math.floor(g*x)-1,g);d=x-e
        p,q=r["p"]+e,r["q"]+e
        assert e>=0 and p>0 and q>0
        assert r["p"].denominator%p.denominator==0 and r["q"].denominator%q.denominator==0
        P=b*P+p;Q=b*Q+q
        assert P-Q==r["delta"] and b**n*target-P==d
        assert F(1,g)<=d<F(2,g)
        assert (b**n*target).denominator==1
        out.append(dict(n=n,e=e,d=d,P=P,Q=Q,p=p,q=q))
    return dict(M=M,J=J,target=target,rows=out)

def q_oily(N,K=12):
    a=8*N+1
    terms=[(F(c,b**j),8*(N+j)-shift) for j in range(1,K+1)
           for shift,c in ((6,4),(5,2),(4,2),(1,F(-1,2)))]
    rem=F(17,2)/(15*b**K*a)
    def lap(s):
        v=sum((c/(p+a*s) for c,p in terms),F())
        return [v-rem,v+rem]
    norm=lap(F(0))
    def L(s):return go.div(lap(s),norm)
    lo,hi=F(0),F(1)
    for _ in range(30):
        mid=(lo+hi)/2;v=L(mid)
        if v[0]>mid:lo=mid
        elif v[1]<mid:hi=mid
        else:break
    lognum=[F(0),F(0)]
    for c,p in terms:lognum=go.add(lognum,go.scale(go.log_interval(F(p,a)),-c/p))
    lognum=go.add(lognum,[-rem,rem])
    logplusgamma=go.div(lognum,norm)
    root_lo=F(math.isqrt(5*2**80),2**40)
    golden=[(root_lo-1)/2,(root_lo+F(1,2**40)-1)/2]
    defect=go.scale(go.add(go.sub([lo,hi],golden),logplusgamma),a)
    return dict(N=N,a=a,lambda_Q=go.outward([lo,hi]),log_plus_gamma=go.outward(logplusgamma),
                scaled_oily_defect=go.outward(defect),norm=go.outward(norm))

def bank(rows,B,tp,tq,M=2,h=1,depth=10):
    labels=[(W,t) for W,t0 in (("P",tp),("Q",tq)) for t in range(t0,t0+M)]
    raws=[];G=[];wprime=[]
    for n in range(B,2*B):
        gn=go.add([rows[n]["P"]]*2,tail(n,"P",depth))
        G.append(gn);wprime.append([F(rows[n]["k"],rows[n]["H"])]*2)
        points=[]
        for W,t in labels:
            N=n-t
            y=go.scale(tail(N,"P",n+depth-N),b**t)
            if W=="Q":y=go.add(y,[b**t*rows[N]["delta"]]*2)
            independent=go.scale(tail(N,W,n+depth-N),b**t)
            assert max(y[0],independent[0])<=min(y[1],independent[1])
            Z=b**t*rows[N][W]
            assert go.add(y,[Z]*2)==gn
            points.append(dict(W=W,t=t,N=N,Y=y,Z=Z))
        raws.append(dict(n=n,G=gn,points=points))
    def means(phases):
        v=go.mean_character(phases)
        return {k:go.outward(x) for k,x in v.items() if k!="error"}
    mu=means([go.scale(x,h) for x in G]);gram=[];scattering=[]
    for i in range(len(labels)):
        for j in range(len(labels)):
            # G and tails share one cutoff; use exact raw Z differences
            # rather than adding correlated interval errors.
            d=[r["points"][i]["Z"]-r["points"][j]["Z"] for r in raws]
            gd=means([[h*x]*2 for x in d])
            c=means([go.scale(go.add(x,[v]*2),h) for x,v in zip(G,d)])
            if i==j:assert c==mu
            gram.append(dict(i=i,j=j,phase=gd))
            scattering.append(dict(i=i,j=j,phase=c))
    return dict(B=B,labels=labels,mu=mu,cofactor_mu=means([go.scale(x,h) for x in wprime]),
                gram=gram,scattering=scattering,raws=raws)

def run():
    rows=history(240)
    j=[jets(L) for L in range(1,9)]
    z=[shadow(rows,M,M+100) for M in (0,7,19,101)]
    q=[q_oily(N) for N in (1,17,257,1024)]
    banks=[bank(rows,B,tP,tQ) for B,tP,tQ in ((23,3,2),(47,4,2),(97,4,2))]
    full=dict(history=rows,jets=j,shadows=z,oily=q,banks=banks)
    digest=lambda x:hashlib.sha256(go.encode(x).encode()).hexdigest()
    compact=dict(scope="exact finite source/CRT, literal jet witnesses, directed Q and phase intervals",
                 full_sha256=digest(full),history_sha256=digest(rows),
                 history_anchors=[rows[x] for x in (1,2,8,17,101,240)],jets=j,oily=q,
                 shadows=[dict(M=x["M"],target=x["target"],sha256=digest(x),
                               offsets=[(r["n"],r["e"],r["d"]) for r in x["rows"]],
                               first=x["rows"][0],last=x["rows"][-1]) for x in z],
                 banks=[dict(**{k:v for k,v in x.items() if k!="raws"},
                             sha256=digest(x),raw_anchors=[x["raws"][0],x["raws"][-1]]) for x in banks])
    if "--receipt" in sys.argv:
        raw=go.encode(full).encode()
        # Convert Fraction values to their canonical string representation.
        r=json.loads(go.encode(compact))
        events=[{k:x[k] for k in ("n","g","G","gamma","Pmarks","Qmarks")}
                for x in json.loads(raw)["history"][1:]]
        receipt=dict(compact=r,all_literal_marks=events)
        data=gzip.compress(json.dumps(receipt,sort_keys=True,separators=(",",":")).encode(),mtime=0)
        summary=dict(full_sha256=r["full_sha256"],full_bytes=len(raw),
                     receipt_sha256=hashlib.sha256(data).hexdigest(),receipt_bytes=len(data),
                     history_rows=240,history_sha256=r["history_sha256"],
                     jets=[{k:x[k] for k in ("L","first_coefficient","literal_2P2Q_jet")} for x in r["jets"]],
                     oily=r["oily"],shadows=[{k:x[k] for k in ("M","target","sha256")} for x in r["shadows"]],
                     banks=[{k:x[k] for k in ("B","labels","mu","cofactor_mu","gram","scattering","sha256")} for x in r["banks"]])
        out=Path(sys.argv[sys.argv.index("--receipt")+1]);out.mkdir(parents=True,exist_ok=True)
        (out/"receipt.json.gz").write_bytes(data)
        (out/"RESULTS.json").write_text(json.dumps(summary,indent=2)+"\n")
    elif "--full" in sys.argv:print(go.encode(full))
    else:print(go.encode(compact))

if __name__=="__main__":run()
