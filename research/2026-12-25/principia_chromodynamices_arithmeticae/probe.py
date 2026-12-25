"""Exact primary charges, gauge/branch witnesses, interbirth winding and capacity.
Finite arc counts are observations, not proofs of the manuscript asymptotics.
"""
import importlib.util
import math
import gzip
import hashlib
import json
import sys
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("cp",HERE.parent/"principia_cohaerentiae_primariae"/"probe.py")
cp=importlib.util.module_from_spec(sp);sp.loader.exec_module(cp)
rt=cp.rt; er=cp.er; go=cp.go; b=16

def ports(x):
    return {p:F(er.mod(d*x,d),d) for p,d in go.factor(x.denominator) if d>1}

def charge_rows(rows):
    out=[]; colored={}
    for n,r in enumerate(rows[1:],1):
        H=r["H"]; rr={}
        for W in ("P","Q"):
            s=H*r[W.lower()]
            ps=ports(s); assert (s-sum(ps.values(),F())).denominator==1
            for p,v in ps.items():
                assert v and go.factor(v.denominator)==[(p,v.denominator)]
                colored.setdefault(p,{}).setdefault(n,[]).append(W)
            prev=rows[n-1];th=H*r[W]%1;old=prev["H"]*prev[W]%1
            c=b*H//prev["H"]*old+s-th
            assert c.denominator==1
            k=c/H;assert k==r[W.lower()]+b*old/prev["H"]-th/H
            rr[W]=dict(ports=ps,c=c,kappa=k,phase=s%1)
        born=cp.birth(rows,n)
        if born and born[0]==born[1] and born[0]>3:
            p=born[0]
            assert ports(r["p"])[p]==F(p-1,2*p) and ports(r["q"])[p]==F(p+1,2*p)
        out.append(dict(n=n,H=H,rails=rr,birth=born))
    last=len(rows)-1
    for p,events in colored.items():
        if p*p>8*last:
            assert len(events)<=3 and all(len(ws)==1 for ws in events.values())
    return out,colored

def birth_induction(H,q,c):
    """Exponents of Fourier pullback checked for every cell and target mode."""
    N=H*q;B=c%q;tests=0
    for h in range(N):
        for x in range(H):
            y=(b*q*x+c)%N
            assert (F(h*y,N)-F(h*c,N)-F((b*h)%H*x,H)).denominator==1
            # Weyl central phase from pure newborn charge.
            assert (F((H*h)*c,N)-F(h*B,q)).denominator==1
            tests+=1
    # Orthogonality via complete residues for all different branch pairs.
    for u in range(q):
        for v in range(u):
            step=(u-v)%q;g=math.gcd(step,q); period=q//g
            assert period>1
            assert sorted((r*step)%q for r in range(q))==[g*j for j in range(period) for _ in range(g)]
    return dict(H=H,q=q,c=c,beta=B,checks=tests)

def hodge(N,x,d):
    arc={(x+j)%N for j in range(d)}
    s=F(d,N);j=[int(i in arc)-s for i in range(N)]
    div=[N*(j[(i-1)%N]-j[i]) for i in range(N)]
    assert div==[N*(int(i==(x+d)%N)-int(i==x)) for i in range(N)]
    assert sum(j)==0
    e=sum(v*v for v in j)/N
    assert e==s*(1-s)
    # Exact finite sawtooth with terminal-relative coordinate (CH-13).
    z=[F((i-x-d)%N,N)-F(N-1,2*N) for i in range(N)]
    assert all(j[i]==z[i]-z[(i+d)%N] for i in range(N))
    return e

def actual_current(rows):
    checks=0;positive=0;cov=[]
    for n in range(3,len(rows)):
        H=rows[n]["H"];old=rows[n-1]["H"]
        x={W:rows[n][W]-(H*rows[n][W]%1)/H for W in ("P","Q")}
        y={W:b*(rows[n-1][W]-(old*rows[n-1][W]%1)/old) for W in ("P","Q")}
        d={W:x[W]-y[W] for W in ("P","Q")}
        if all(F(0)<v<F(1) for v in d.values()) and 0<x["P"]-x["Q"]-d["P"] and x["P"]-y["Q"]<1:
            assert y["Q"]<x["Q"]<y["P"]<x["P"]
            cov.append((n,-d["P"]*d["Q"]))
            positive+=1
        checks+=1
    return dict(checks=checks,disjoint=positive,last_cov=cov[-3:])

def event_bank(N):
    bank={};prime_count=0
    for p in rt.fo.primes(8*N):
        if p==2:continue
        Q=p
        while Q<=8*N:
            for k in (1,2,3):
                n=(k*Q+7)//8
                if 1<=n<=N:bank.setdefault(n,[]).append((p,Q,k))
            n=(Q+1)//2
            if 1<=n<=N:bank.setdefault(n,[]).append((p,Q,4))
            Q*=p
    E=set(bank);lags=[sum(n+d in E for n in E) for d in (1,2,3,5,9,17,31,63)]
    return dict(N=N,active=len(E),isolated=sum(len(v)==1 and v[0][0]==v[0][1] for v in bank.values()),
                lags=lags,clustered=sum(len(v)>1 for v in bank.values()))

def screen(rows,n,ages):
    # ages list (coefficient, rail, age); exact aged raw sum, then project.
    assert sum(a for a,W,t in ages)==1
    A=sum(a for a,W,t in ages if W=="P"); T=max(t for a,W,t in ages)
    y=sum((a*b**t*rows[n-t][W] for a,W,t in ages),F())
    zs=[];culled=0
    for p in rt.fo.primes(8*n):
        if p<=2*n or p<=5:continue
        K=8*n//p
        if K!=8*(n-T)//p:continue
        chi=er.chi4(p);num=A+K-1 if chi==1 else K-A
        want=er.mod(F(b**n*chi*num,4*K),p)
        assert er.mod(p*y,p)==want
        assert (y.denominator%p==0)==(want!=0)
        culled+=want==0
        zs.append((p,K,chi,num,want))
    return dict(n=n,T=T,A=A,ages=ages,high_ports=len(zs),culled=culled,ports=zs)

def full_screen(rows,n):
    # Construct CRT coefficient explicitly and compare direct literal state.
    primes=[p for p in rt.fo.primes(8*n) if p>2*n and p>5]
    a=0;M=1
    for p in primes:
        K=8*n//p;v=1-K if er.chi4(p)==1 else K
        a+=M*((v-a)*pow(M,-1,p)%p);M*=p
    if a>M//2:a-=M
    y=a*rows[n]["P"]+(1-a)*rows[n]["Q"]
    assert all(y.denominator%p for p in primes)
    return dict(n=n,prime_count=len(primes),coefficient=a,modulus=M,raw_displacement=a*rows[n]["delta"])

def block(rows,n,L,W):
    H=rows[n]["H"];M=rows[n+L]["H"];a=rows[n];z=rows[n+L]
    th=H*a[W]%1;end=M*z[W]%1
    K=math.floor(M*z[W])-b**L*(M//H)*math.floor(H*a[W])
    f=sum((b**(L-j)*rt.force(n+j,W) for j in range(1,L+1)),F())
    assert F(K,M)==f+b**L*th/H-end/M
    return F(K,M),f

def winding_shell(B,L,rows=None):
    grid=8; hist=[[0]*grid for _ in range(grid)];free=0;one=0
    vals=[]
    for n in range(B,2*B):
        z=[]
        for W in ("P","Q"):
            f=sum((b**(L-j)*rt.force(n+j,W) for j in range(1,L+1)),F())
            if rows is not None:
                w,ff=block(rows,n,L,W);assert ff==f
            else:w=f
            z.append(w)
        hist[int((z[0]%1)*grid)][int((z[1]%1)*grid)]+=1
        if rows:
            count=sum(rows[j]["H"]!=rows[j-1]["H"] for j in range(n+1,n+L+1))
            free+=count==0;one+=count<=1
        vals.append(tuple(z))
    for W in range(2):
        assert all(vals[i][W]>vals[i+1][W] for i in range(len(vals)-1))
    return dict(B=B,L=L,exact_winding=rows is not None,grid=hist,free=free,at_most_one=one,
                endpoints=[vals[0],vals[-1]],digest=go.digest(vals))

def stripped(rows):
    chk=0
    for n,r in enumerate(rows[1:],1):
        g=r["G"];H=r["H"];J=H
        for p,_ in go.factor(g):
            while J%p==0:J//=p
        assert math.gcd(J,g)==1 and H%g==0
        assert len({J*m%g for m in range(g)})==g
        chk+=g
    return chk

def shadow(rows,M,last):
    z=cp.nonbirth(rows,M,last,False);out=[];spikes=0
    prev=F();old_edit=F()
    for q in z["rows"]:
        n=q["n"];r=rows[n];H=r["H"];e=q["e"]
        assert (H*e).denominator==1
        assert all((H*(r[W.lower()]+e))%1==H*r[W.lower()]%1 for W in ("P","Q"))
        for W in ("P","Q"):
            assert H*q[W]%1==H*r[W]%1
        old=rows[n-1];k=r["p"]+b*(old["H"]*old["P"]%1)/old["H"]-(H*r["P"]%1)/H
        mod=k+e
        if out and e>old_edit:
            assert e-old_edit>=F(1,3*(2*n-1)*(2*n-3))
            assert mod-prev>0
            spikes+=1
        prev=mod;old_edit=e
        out.append((n,e,k,mod))
    assert spikes>0
    return dict(M=M,last=last,edits=z["edits"],births=z["births"],spikes=spikes,rows=out,A=z["A"])

def lake(n,d,K,terms=6):
    assert n%9==8 and d%9==0
    a=F(1,b**d)
    lo=K*sum((a**j*F(2*n-1,2*n+2*d*j-1) for j in range(1,terms+1)),F())
    hi=lo+K*a**(terms+1)/(1-a)
    verdict="gap" if hi<1 else "overlap" if lo>1 else "unresolved"
    return dict(n=n,d=d,K=K,lo=lo,hi=hi,verdict=verdict)

def capacity():
    d=9;K=b**d;a=F(1,K)
    bound=F(2*d,1)/(a*(1-a))
    n=math.ceil((bound+1)/2);n+= (8-n)%9
    res=[lake(t,d,k) for t in (8,98,1000007,n,n+9) for k in (K-1,K)]
    assert all(z["verdict"]=="gap" for z in res if z["K"]==K-1)
    assert all(z["verdict"]=="overlap" for z in res if z["K"]==K and z["n"]>=n)
    return dict(K=K,cutoff=n,bounds=res)

def run():
    rows=rt.history(420)
    C,ports0=charge_rows(rows)
    births=[birth_induction(H,q,c) for H,q,c in ((3,5,17),(9,3,29),(15,7,-13),(5,1,3))]
    Hodge=[(N,go.digest([hodge(N,x,d) for x in range(N) for d in range(N)])) for N in (5,9,15)]
    currents=actual_current(rows)
    screens=[screen(rows,n,ages) for n in (77,143,279,411) for ages in
             ([(1,"P",0)],[(-2,"P",2),(3,"Q",1)],[(17,"P",3),(-16,"Q",5)])]
    crt=[full_screen(rows,n) for n in (29,79,151,257)]
    shells=[winding_shell(B,L,rows if 2*B+L<=420 else None) for B,L in
            ((96,2),(96,3),(128,4),(256,4),(1024,5),(4096,7))]
    events=[event_bank(N) for N in (1000,10000,50000)]
    shadows=[shadow(rows,M,last) for M,last in ((23,188),(53,263),(98,398))]
    caps=capacity();stripped_count=stripped(rows)
    full=dict(history_digest=go.digest(rows),charges=C,support=ports0,
              birth_induction=births,hodge=Hodge,currents=currents,screens=screens,
              crt=crt,shells=shells,events=events,shadows=shadows,capacity=caps,stripped=stripped_count)
    result=dict(full_sha256=go.digest(full),history_digest=full["history_digest"],
              charge_clocks=len(C),charge_ports=sum(len(v) for p,v in ports0.items()),
              charge_digest=go.digest(C),birth_induction=births,hodge=Hodge,currents=currents,
              screens=[{k:v for k,v in z.items() if k!="ports"}|{"digest":go.digest(z)} for z in screens],
              crt=crt,shells=shells,events=events,shadows=[{k:v for k,v in z.items() if k!="rows"}|{"digest":go.digest(z)} for z in shadows],
              capacity=caps,stripped=stripped_count)
    if "--receipt" in sys.argv:
        out=Path(sys.argv[sys.argv.index("--receipt")+1]);out.mkdir(parents=True,exist_ok=True)
        receipt=gzip.compress(go.encode(full).encode(),mtime=0)
        (out/"receipt.json.gz").write_bytes(receipt)
        result.update(receipt_sha256=hashlib.sha256(receipt).hexdigest(),receipt_bytes=len(receipt))
        (out/"RESULTS.json").write_text(json.dumps(json.loads(go.encode(result)),indent=2)+"\n")
    else:print(go.encode(full if "--full" in sys.argv else result))

if __name__=="__main__":run()
