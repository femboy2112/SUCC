"""CP exact birth screens, short-source jets, threshold supply and shadows."""
import importlib.util
import hashlib
import gzip
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("er",HERE.parent.parent/"2026-12-24"/"principia_exhaustionis_resonantiae"/"probe.py")
er=importlib.util.module_from_spec(sp);sp.loader.exec_module(er)
rt=er.rt;go=er.go;b=16

def birth(rows,n):
    if n<2:return None
    H,old=rows[n]["H"],rows[n-1]["H"]
    if H==old:return None
    q=2*n-1;fac=go.factor(q)
    assert len(fac)==1 and H//old==fac[0][0] and H%q==0
    return fac[0][0],q

def primary(x):
    D=x.denominator
    out=[]
    for ell,s in go.factor(D):
        A=er.mod(s*x,s)
        assert A and math.gcd(A,s)==1
        out.append((ell,s,A))
    I=x-sum((F(A,s) for ell,s,A in out),F())
    assert I.denominator==1
    return int(I),out

def floor_parts(x,q,H,U):
    I,parts=primary(x)
    W=F();ports=[];carry=0
    for ell,s,A in parts:
        d,R=divmod(q*A,s)
        f=F(R,s)
        k=math.floor(W+f)-math.floor(W)
        assert k in (0,1)
        carry+=k;W+=f
        ports.append(dict(ell=ell,s=s,A=A,d=d,R=R,bit=k,residual=W%1))
    gamma=math.floor(W);m=math.floor(H*U)
    assert gamma==carry and (gamma<len(parts) if parts else gamma==0)
    assert m==q*I+sum(z["d"] for z in ports)+gamma
    assert H*U%1==W%1
    # Entire global floor reconstructed, then compare omitted winding only.
    return dict(I=I,ports=ports,gamma=gamma,m=m,beta=m%q,theta=W%1,
                without_gamma=sum(z["d"] for z in ports)%q)

def short_prefix(W,K):return sum((er.a(W,k)/k for k in range(1,K+1)),F())

def birth_record(rows,n):
    p,q=birth(rows,n);r=rows[n];H=r["H"];M=H//q
    out={};annihilations=0;pruned=0
    for W in ("P","Q"):
        U=r[W];x=M*U;d=floor_parts(x,q,H,U)
        d.update(W=W,raw=U,X=x)
        # Independent reconstruction for ALL surviving parts via full ER jets.
        for port in d["ports"]:
            ell,s,A=port["ell"],port["s"],port["A"]
            z=er.compressed(n,ell,W,jets=True)
            aa=er.mod(F(s*M*b**n,z["q"])*z["residue"],s)
            assert aa==A
            if ell!=p and ell>=5:
                assert s==ell
                v=1;unit=M
                while unit%ell==0:v*=ell;unit//=ell
                Qell=v*ell;K=8*n//Qell
                assert 1<=K<=3
                expected=er.mod(unit*b**n*er.chi4(Qell)*short_prefix(er.swap(W,Qell),K),ell)
                assert A==expected
                port.update(crossover=Qell,K=K,chi=er.chi4(Qell),jet=expected)
                pruned+=1
                chi=er.chi4(Qell)
                u,vv=(1-K,K) if chi==1 else (K,1-K)
                # For low crossover ports cancel X's residual; for high also U.
                combo=u*r["P"]+vv*r["Q"]
                assert (M*combo).denominator%ell
                if ell>q:assert combo.denominator%ell
                m=math.floor(H*combo)
                delta=m-u*math.floor(H*r["P"])-vv*math.floor(H*r["Q"])
                assert delta==math.floor(u*(H*r["P"]%1)+vv*(H*r["Q"]%1))
                port.update(combo=[u,vv],combo_floor=m%q,combo_crossing=delta)
                annihilations+=1
            if ell!=p and ell==3:assert s<=9
        out[W]=d
    x=H*r["delta"];D=math.floor(x);eta=x%1
    seam=int(out["Q"]["theta"]+eta>=1)
    assert out["P"]["m"]-out["Q"]["m"]==D+seam
    assert out["P"]["theta"]-out["Q"]["theta"]==eta-seam
    if p>=5:
        want=(F(7,2),F(19,6)) if er.chi4(q)>0 else (-F(19,6),-F(7,2))
        for W,w in zip(("P","Q"),want):assert er.mod(q*r[W],p)==er.mod(w,p)
        assert er.mod(q*r["delta"],p)==pow(3,-1,p)%p
    else:
        want=(6,8) if er.chi4(q)>0 else (1,3)
        assert tuple(er.mod(3*q*r[W],9) for W in ("P","Q"))==want
        assert er.mod(3*q*r["delta"],9)==7
    # All external prime sectors, including zero-valued owner residues and ternary /3 phase.
    sectors={}
    for ell in rt.fo.primes(8*n):
        if ell<=q:continue
        K=8*n//ell;chi=er.chi4(ell);assert 1<=K<=3
        key=f"{K},{chi}";sec=sectors.setdefault(key,dict(K=K,chi=chi,primes=[],P=[],Q=[]))
        sec["primes"].append(ell)
        for W,sgn in (("P",1),("Q",-1)):
            L=M*b**n*F(chi*(2*K-1)+sgn,8*K)
            A=er.mod(L,ell);v=F(A,ell)
            assert (M*r[W]-v).denominator%ell
            d=L.denominator
            correction=(-L.numerator*pow(ell,-1,d))%d if d>1 else 0
            assert (v-L/ell-F(correction,d)).denominator==1
            sec[W].append(dict(ell=ell,A=A,L=L,correction=F(correction,d)))
    return dict(n=n,p=p,q=q,H=H,M=M,rails=out,D=D,eta=eta,seam=seam,
                pruned=pruned,annihilations=annihilations,sectors=sectors)

def transport(rows,n,m,k,W):
    def lift(n):return math.floor(rows[n]["H"]*rows[n][W]),rows[n]["H"]*rows[n][W]%1
    def step(n,m,theta):
        L=b**(m-n)*rows[m]["H"]//rows[n]["H"]
        s=rows[m]["H"]*sum((b**(m-j)*rows[j][W.lower()] for j in range(n+1,m+1)),F())
        t=L*theta+s;return L,math.floor(t),t%1,s
    a,theta=lift(n)
    L,c,r,s=step(n,m,theta);assert lift(m)==(L*a+c,r)
    L2,c2,r2,s2=step(m,k,r)
    L3,c3,r3,s3=step(n,k,theta)
    assert L3==L*L2 and s3==L2*s+s2 and c3==L2*c+c2 and r3==r2
    assert lift(k)==(L3*a+c3,r3)
    return dict(n=n,m=m,k=k,W=W,L=L,c=c,r=r,L2=L2,c2=c2,r2=r2,L3=L3,c3=c3)

def macro(rows,B):
    ps=[p for p in rt.fo.primes(11*B//10) if p>=B and p>7]
    data=[(p,rows[(p+1)//2-1]["H"]*b**((p+1)//2)//4) for p in ps]
    classes={s:[ell for ell in rt.fo.primes(4*B) if ell>3*B and er.chi4(ell)==s] for s in (1,-1)}
    assert len(data)>1
    J=math.ceil(math.sqrt(len(data)))
    lo=data[0][1].bit_length();hi=data[-1][1].bit_length()
    width=math.ceil((hi-lo+1)/J)
    blocks={}
    for p,v in data:blocks.setdefault((v.bit_length()-lo)//width,[]).append((p,v))
    total=[F(),F(),F()];pairs=0;aliases=[0,0]
    records=[]
    for sig,ells in classes.items():
        assert ells
        c=[F(),F(),F()]
        for z in blocks.values():
            for ell in ells:
                a=[sig*v%ell for p,v in z]
                y=[p*v0%ell for (p,v),v0 in zip(z,a)]
                report=[B*(p*v0//ell)//p for (p,v),v0 in zip(z,a)]
                def collision(v):
                    return F(sum(v.count(w)**2 for w in set(v)),len(v)**2)
                ca,cy,cb=map(collision,(a,y,report))
                assert cb<=9*ca and ca<=2*cb
                for i,w in enumerate((ca,cy,cb)):c[i]+=w*F(len(z),len(data)*len(ells))
                for i,(p,v) in enumerate(z):
                    for j,(p2,v2) in enumerate(z[i+1:],i+1):
                        assert v2%v==0
                        r=v2//v
                        assert (a[i]==a[j])==((r-1)%ell==0)
                        assert (y[i]==y[j])==((p2*r-p)%ell==0)
                        pairs+=1;aliases[0]+=a[i]==a[j];aliases[1]+=y[i]==y[j]
                records.append(dict(sig=sig,ell=ell,ps=[p for p,v in z],a=a,y=y,report=report))
        for i in range(3):total[i]+=c[i]/2
    return dict(B=B,K=len(ps),J=J,ps=ps,classes=classes,counts={str(j):len(x) for j,x in blocks.items()},
                collision=total,pairs=pairs,aliases=aliases,records=records)

def nonbirth(rows,M,last,growing):
    assert M%15==8
    gap=lambda t:15*max(1,t.bit_length()//2) if growing else 15
    z=er.shadow(rows,M,last,er.target(rows,M),gap);out=[]
    for r in z["rows"]:
        n=r["n"];orig=rows[n];H=orig["H"]
        off=r["P"]-orig["P"];assert off==r["Q"]-orig["Q"]
        assert H%off.denominator==0
        theta={W:H*r[W]%1 for W in ("P","Q")}
        assert all(theta[W]==H*orig[W]%1 for W in ("P","Q"))
        later=min(last,n+5);future=rows[later]["H"]
        assert (future*b**(later-n)*off).denominator==1
        born=birth(rows,n);e=r["e"]
        if r["scheduled"]:assert n%15==8 and not born
        if born:
            p,q=born;assert e==0
            for W in ("P","Q"):
                assert math.floor(H*r[W])%p==math.floor(H*orig[W])%p
                if p==3:assert er.mod(3*q*r[W],9)==er.mod(3*q*orig[W],9)
                else:assert er.mod(q*r[W],p)==er.mod(q*orig[W],p)
            # Both anchors unchanged incl previous, so one-step carry unchanged.
            H0=rows[n-1]["H"];L=b*H//H0
            for W in ("P","Q"):
                original=math.floor(L*(H0*rows[n-1][W]%1)+H*orig[W.lower()])
                shadow=math.floor(L*(H0*rows[n-1][W]%1)+H*(orig[W.lower()]+e))
                assert original==shadow
        out.append(dict(n=n,e=e,off=off,birth=born,P=r["P"],Q=r["Q"],D=r["D"],theta=theta))
    assert (b**last*z["A"]).denominator==1
    return dict(M=M,last=last,A=z["A"],growing=growing,births=sum(x["birth"] is not None for x in out),
                edits=sum(x["e"]!=0 for x in out),rows=out)

def threshold(s,q):
    d=[q*(a+1)//s-q*a//s for a in range(s)]
    assert sum(d)==q
    assert max(d)-min(d)<=1
    if s>q:assert [a for a,x in enumerate(d) if x]==[math.ceil(F(j*s,q))-1 for j in range(1,q+1)]
    for i in range(s):
        for L in (1,3,s//2,s,s+2):
            assert abs(F(sum(d[(i+j)%s] for j in range(L)))-F(q*L,s))<1
    return dict(s=s,q=q,d=d)

def dft_control(p,ell):
    # Exact geometric exponent identity, no floating phase evaluation.
    cnt=0
    for h in (1,p//2,p-1):
        for k in range(ell):
            al=F(h,p);d=(h-k)*pow(p,-1,ell)%ell
            for a in range(ell):
                y=p*a%ell
                assert (F(h*(p*a//ell),p)-F(k*a,ell)-F(y,ell)*(d-al)).denominator==1
                cnt+=1
    return dict(p=p,ell=ell,checks=cnt)

def tiny_anchor(n,H,W):
    """All-clock compressed normalized anchor; no accumulated raw input."""
    assert n>=3
    parts=[];signature=[]
    for ell in rt.fo.primes(8*n):
        if ell==2:continue
        m=0;unit=H
        while unit%ell==0:m+=1;unit//=ell
        Q=ell**(m+1)
        if Q>8*n:continue
        K=8*n//Q
        if ell==3 and 3*Q<=8*n:
            a=m+2
            assert K==3 and 8*n<9*Q
            den=9;v=(4,6) if a%2==0 else (3,5)
            raw=v[W=="Q"]
        else:
            assert 1<=K<=3 and K<ell
            den=ell;raw=er.chi4(Q)*short_prefix(er.swap(W,Q),K)
        residue=er.mod(unit*pow(b,n,den)*raw,den)
        parts.append((ell,den,residue))
        signature.append((ell,Q,K,den))
    return sum((F(a,d) for ell,d,a in parts),F())%1,signature,parts

def tiny_history(last,reference=None):
    """Recover full integer winding and cofactor from tiny anchors + literal force."""
    oldH=1;old={W:dict(theta=F(),m=0,k=0) for W in ("P","Q")}
    oldsig=None;out=[]
    for n in range(1,last+1):
        H=math.lcm(oldH,3,2*n-1);L=b*H//oldH;rails={}
        signature=None
        # Structural events: changes in primary crossover support/depth.
        if n>=3:
            for W in ("P","Q"):
                theta,sig,parts=tiny_anchor(n,H,W)
                if signature is not None:assert signature==sig
                signature=sig
                rails[W]=dict(theta=theta,parts=parts)
        else:
            for W in ("P","Q"):
                theta=(L*old[W]["theta"]+H*rt.force(n,W))%1
                rails[W]=dict(theta=theta,parts=[])
        plateau=n>=4 and H==oldH and signature==oldsig
        # Enumerate ordinary/higher prime event forms independently of tiny table.
        events=[]
        for q in range(8*n-7,8*n+1):
            for k in (1,2,3):
                if q%k:continue
                power=q//k
                if power<=2 or power%2==0:continue
                fs=go.factor(power)
                if len(fs)==1:events.append((k,power,fs[0][0]))
        if H!=oldH and n>=2:events.append((4,2*n-1,go.factor(2*n-1)[0][0]))
        for W in ("P","Q"):
            z=rails[W];theta=z["theta"];r=rt.force(n,W)
            carry=L*old[W]["theta"]+H*r-theta
            assert carry.denominator==1
            c=int(carry);m=L*old[W]["m"]+c;k=(L*old[W]["k"]+c)%H
            assert k==m%H
            if plateau:
                assert theta==b*old[W]["theta"]%1
                assert (H*r).denominator==1 and c-H*r==math.floor(b*old[W]["theta"])
            if n>=3 and len(events)==1 and events[0][1]==events[0][2]:
                j,p,_=events[0]
                if j==4:
                    assert theta==p*b*old[W]["theta"]%1
                    offset=er.mod(F(oldH,2)*(-1 if W=="P" else 1),p)
                    assert k%p==(math.floor(p*b*old[W]["theta"])+offset)%p
                    digit=math.floor(b*old[W]["theta"]);branch=(k-offset)%p
                    assert old[W]["theta"]==F(p*digit+branch+theta,p*b)
                else:
                    change=short_prefix(er.swap(W,p),j)-short_prefix(er.swap(W,p),j-1)
                    pulse=H*b**n*er.chi4(p)*change/p
                    assert theta==(b*old[W]["theta"]+pulse)%1
            if reference is not None:
                ref=reference[n];assert H==ref["H"] and H*ref[W]==m+theta
                if W=="P":
                    assert k==ref["k"]
                    if n>=2:assert c==ref["c"]
            z.update(m=m,k=k,c=c,innovation=(H*r)%1)
        if n>=3 and not events:
            assert all(rails[W]["innovation"]==0 for W in ("P","Q"))
        if n>=3 and len(events)==1 and events[0][1]==events[0][2]:
            assert not (rails["P"]["innovation"] and rails["Q"]["innovation"])
            if events[0][0]==4:assert all(rails[W]["innovation"]==0 for W in ("P","Q"))
        out.append(dict(n=n,H=H,plateau=plateau,events=events,rails=rails))
        oldH,old,oldsig=H,rails,signature
    return out

def run():
    rows=rt.history(420)
    tiny=tiny_history(420,rows)
    births=[birth_record(rows,n) for n in range(3,421) if birth(rows,n)]
    transports=[transport(rows,n,m,k,W) for n,m,k in ((3,5,12),(29,57,103),(99,155,251),(211,276,407)) for W in ("P","Q")]
    macros=[macro(rows,B) for B in (300,400,701)]
    shadows=[nonbirth(rows,M,last,g) for M,last,g in ((8,158,False),(53,263,True),(98,398,True))]
    th=[threshold(s,q) for s,q in ((29,7),(45,13),(17,49),(29,29))]
    dfs=[dft_control(p,ell) for p,ell in ((7,29),(11,37),(13,45),(17,49))]
    full=dict(history_digest=go.digest(rows),births=births,transports=transports,macros=macros,
              shadows=shadows,thresholds=th,dfts=dfs,tiny=tiny)
    result=dict(full_sha256=go.digest(full),history_digest=full["history_digest"],
                births=[dict(n=z["n"],p=z["p"],q=z["q"],seam=z["seam"],pruned=z["pruned"],
                             annihilations=z["annihilations"],sha256=go.digest(z),
                             rails={W:{k:v for k,v in d.items() if k not in ("ports","raw","X","m","I")}
                                    for W,d in z["rails"].items()}) for z in births],
                anchors=[births[i] for i in (0,len(births)//2,len(births)-1)],
                transports=transports,
                macros=macros,
                shadows=[dict(M=z["M"],last=z["last"],A=z["A"],growing=z["growing"],births=z["births"],edits=z["edits"],
                              sha256=go.digest(z),offsets=[(x["n"],x["e"],x["off"],x["birth"]) for x in z["rows"]]) for z in shadows],
                thresholds=th,dfts=dfs,tiny_sha256=go.digest(tiny),
                tiny_clocks=[tiny[i] for i in (2,15,63,127,255,419)])
    if "--receipt" in sys.argv:
        out=Path(sys.argv[sys.argv.index("--receipt")+1]);out.mkdir(parents=True,exist_ok=True)
        # retain compact exact receipt plus all birth data replayable --raw-birth.
        data=gzip.compress(go.encode(result).encode(),mtime=0)
        (out/"receipt.json.gz").write_bytes(data)
        compact=dict(full_sha256=result["full_sha256"],receipt_sha256=hashlib.sha256(data).hexdigest(),
                     receipt_bytes=len(data),history_digest=full["history_digest"],birth_count=len(births),
                     rail_count=2*len(births),winding_mutations=sum(d["beta"]!=d["without_gamma"] for z in births for d in z["rails"].values()),
                     pruned=sum(x["pruned"] for x in births),annihilations=sum(x["annihilations"] for x in births),
                     macros=[{k:v for k,v in x.items() if k not in ("records","ps","classes")} for x in macros],
                     shadows=[{k:v for k,v in x.items() if k!="offsets"} for x in result["shadows"]],
                     dfts=dfs,tiny_sha256=go.digest(tiny),tiny_clocks=len(tiny),
                     plateau=sum(x["plateau"] for x in tiny),
                     double_innovations=sum(bool(x["rails"]["P"]["innovation"] and x["rails"]["Q"]["innovation"]) for x in tiny),
                     isolated_prime_events=sum(len(x["events"])==1 and x["events"][0][1]==x["events"][0][2] for x in tiny),
                     ternary_two_layers=sum(any(d==9 for ell,d,a in x["rails"]["P"]["parts"]) for x in tiny))
        (out/"RESULTS.json").write_text(json.dumps(json.loads(go.encode(compact)),indent=2)+"\n")
    else:print(go.encode(full if "--full" in sys.argv else result))

if __name__=="__main__":
    if "--raw-birth" in sys.argv:
        n=int(sys.argv[sys.argv.index("--raw-birth")+1]);print(go.encode(birth_record(rt.history(n),n)))
    elif "--raw-history" in sys.argv:
        print(go.encode(rt.history(int(sys.argv[sys.argv.index("--raw-history")+1]))))
    elif "--raw-tiny" in sys.argv:
        print(go.encode(tiny_history(int(sys.argv[sys.argv.index("--raw-tiny")+1]))))
    else:run()
