"""ER: exact literal ports, periodic annihilators, shadows and frozen chart.

Finite phase means use the inherited directed Taylor instrument. The
asymptotic estimates are separate paper proofs, not fitted to these data.
"""
import importlib.util
import gzip
import hashlib
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("rt",HERE.parent/"principia_resonantiae_talismanis"/"probe.py")
rt=importlib.util.module_from_spec(sp);sp.loader.exec_module(rt)
go=rt.go
b=16

def order(p):
    assert p>2
    t=p-1
    for q,_ in go.factor(p-1):
        while t%q==0 and pow(b,t//q,p)==1:t//=q
    assert pow(b,t,p)==1
    return t

def primary_port(B,p):
    assert 6*B<p<8*B
    # Independently scan literal unreduced denominator lanes.
    hits=[(W,j,c,D) for j in range(1,3*B//2) for W in ("P","Q")
          for c,D in rt.lanes(j,W) if D%p==0]
    assert len(hits)==1
    W,j,c,D=hits[0]
    assert j<=B and D in (p,2*p)
    coeff=c*pow(D//p,-1,p)%p
    assert coeff
    expected={1:("P",4),3:("Q",2),5:("P",-1),7:("Q",-pow(2,-1,p))}
    assert expected[p%8][0]==W and expected[p%8][1]%p==coeff
    return dict(p=p,W=W,j=j,c=c,D=D,coeff=coeff,T=order(p))

def primary(port,n):
    p=port["p"]
    return F(port["coeff"]*pow(b,n-port["j"],p)%p,p)

def check_port(rows,port,B):
    p,W=port["p"],port["W"]; other="Q" if W=="P" else "P"
    samples=[]
    for n in range(B,3*B//2):
        r=rows[n];u=primary(port,n)
        sign=1 if W=="P" else -1
        free=r["delta"]-sign*u
        anchor=(r["H"]*r[W]%1)/r["H"]
        cofactor=r[W]%1-anchor
        fine=anchor-u
        assert r["H"]%p and r[other].denominator%p
        assert (r[W]-u).denominator%p and free.denominator%p
        assert fine.denominator%p and r["H"]%cofactor.denominator==0
        assert F(0)<=anchor<F(1,r["H"])
        assert u+fine==anchor and sign*u+free==r["delta"]
        samples.append(dict(n=n,u=u,signed_null_remainder=free,
                            anchor=anchor,anchor_remainder=fine,cofactor=cofactor,
                            raw_P=r["P"],raw_Q=r["Q"]))
    return samples

def greedy(ports,B):
    pending={(i,j) for i in range(B,3*B//2) for j in range(i+1,3*B//2)}
    initial=len(pending);chosen=[];counts=[initial]
    while pending:
        port=min(ports,key=lambda x:sum((j-i)%x["T"]==0 for i,j in pending))
        keep={(i,j) for i,j in pending if (j-i)%port["T"]==0}
        if len(keep)==len(pending):break
        chosen.append(port["p"]);pending=keep;counts.append(len(pending))
    return dict(chosen=chosen,unresolved=len(pending),counts=counts)

def gate(ports,B,D):
    out=[]
    for p in ports:
        rel=p["T"]//math.gcd(p["T"],D)
        assert pow(b,D*rel,p["p"])==1
        for k in range(1,min(rel,10)):
            assert pow(b,D*k,p["p"])!=1
        out.append((p["p"],p["T"],rel))
    return dict(D=D,relative_orders=out)

def target(rows,M):
    g=rows[M]["G"]
    shift=1
    while b**shift<=g:shift+=1
    den=b**(M+shift)
    lo=(rows[M]["P"]+F(1,g))/b**M
    hi=(rows[M]["P"]+F(2,g))/b**M
    x=F(math.ceil(lo*den),den)
    assert lo<=x<hi
    return x

def shadow(rows,M,last,A,gap):
    P,Q=rows[M]["P"],rows[M]["Q"]
    D=b**M*A-P
    assert F(1,rows[M]["G"])<=D<F(2,rows[M]["G"])
    t=M;cut=t+gap(t);out=[]
    for n in range(M+1,last+1):
        r=rows[n];raw=b*D-r["p"];e=F()
        if n==cut:
            E=F(math.floor(r["G"]*raw)-1,r["G"])
            # independently evaluate the entire scheduled crossing
            s=b**(n-t)*(out[t-M-1]["D"] if t>M else b**M*A-rows[M]["P"])
            s-=sum((b**(n-j)*rows[j]["p"] for j in range(t+1,n+1)),F())
            assert raw==s
            e=E
            assert F(1,r["G"])<=raw-e<F(2,r["G"])
            t=n;cut=n+gap(n)
        D=raw-e;P=b*P+r["p"]+e;Q=b*Q+r["q"]+e
        assert e>=0 and r["p"]+e>0 and r["q"]+e>0
        assert r["p"].denominator%(r["p"]+e).denominator==0
        assert r["q"].denominator%(r["q"]+e).denominator==0
        assert P-Q==r["delta"] and b**n*A-P==D
        assert r["H"]%(P-r["P"]).denominator==0
        assert P-r["P"]==Q-r["Q"]
        out.append(dict(n=n,e=e,D=D,P=P,Q=Q,scheduled=t==n))
    return dict(M=M,A=A,rows=out)

def birth_digits(rows):
    out=[]
    for n in range(2,len(rows)):
        old,r=rows[n-1],rows[n]
        p=2*n-1
        if p<=3 or any(p%d==0 for d in range(2,math.isqrt(p)+1)):continue
        assert r["H"]==p*old["H"]
        x=b*old["H"]*old["a"]+old["H"]*r["gamma"]
        digit=math.floor(p*(x%1))
        assert digit==r["k"]%p
        # Independent literal raw primary formula, not the cofactor digit.
        P,Q=r["P"]*p,r["Q"]*p
        assert P.denominator%p and Q.denominator%p
        mod=lambda z:z.numerator*pow(z.denominator,-1,p)%p
        assert p<=7 or mod(P-Q)==pow(3,-1,p)%p
        if p>7:
            want=(F(7,2),F(19,6)) if p%4==1 else (-F(19,6),-F(7,2))
            assert (mod(P),mod(Q))==tuple(mod(z) for z in want)
        out.append(dict(n=n,p=p,digit=digit,raw_pP=mod(P),raw_pQ=mod(Q),x=x%1))
    return out

def frozen(rows,B,last,W):
    M=rows[B]["H"];K=math.floor(M*(rows[B][W]%1))
    error=rows[B][W]%1-F(K,M);out=[]
    raw=F(K,M)
    for n in range(B,last+1):
        if n>B:
            f=rows[n][W.lower()]
            rounded=math.floor(M*f)
            raw=b*raw+F(rounded,M);K=(b*K+rounded)%M
            error=b*error+f-F(rounded,M)
        assert raw%1==F(K,M)
        assert (rows[n][W]-raw-error).denominator==1
        bound=(F(b**(n-B)) + F(b**(n-B)-1,b-1))/M
        assert F(0)<=error<bound
        out.append(dict(n=n,K=K,error=error,bound=bound))
    return out

def differences(M):
    pairs=[(i,j) for i in range(2*M) for j in range(2*M) if i!=j]
    labels=[0]*(2*M);vecs=[tuple(labels)]
    for i,j in pairs:
        v=labels.copy();v[i]-=1;v[j]+=1;vecs.append(tuple(v))
    assert len(set(vecs))==len(vecs)
    # Check exact uniqueness of pair differences encoded in both rails.
    codes=[tuple(sum(v[w*M+k]*b**k for k in range(M)) for w in range(2)) for v in vecs]
    assert len(set(codes))==len(vecs)
    return dict(M=M,count=len(vecs),codes=codes)

def means(phases):
    r=go.mean_character([go.point(x) for x in phases])
    return {k:go.outward(v) for k,v in r.items() if k!="error"}

def chi2(q):return (-1)**((q*q-1)//8)
def chi4(q):return (-1)**((q-1)//2)
def tau(q):return F(chi2(q),2**((q-1)//2))
def swap(W,q):return ("Q" if W=="P" else "P") if chi4(q)<0 else W
def a(W,m):
    c={"P":{1:4,4:-2,5:-1,6:-1},"Q":{2:4,3:2,4:2,7:F(-1,2)}}[W].get(m%8,0)
    return F(c,b**((m+7)//8))

def mod(x,M):
    x=F(x);return x.numerator*pow(x.denominator,-1,M)%M

def compressed(N,p,W,mutate=False,jets=False):
    q=p;d=1
    while q*p<=8*N:q*=p;d+=1
    v=0;levels=[]
    for j in range(1,d+1):
        qj=p**j;K=8*N//qj
        twist=1 if mutate else mod(tau(qj),q)
        assert twist%p==1
        def power(k):
            if not jets:return pow(twist,k,q)
            return sum(math.comb(k,l)*pow(twist-1,l,q) for l in range(min(k,j-1)+1))%q
        subtotal=sum(power(k)*mod(a(swap(W,qj),k)/k,q)
                     for k in range(1,K+1) if k%p)%q
        v=(v+p**(d-j)*chi4(qj)*subtotal)%q
        levels.append(dict(qj=qj,K=K,twist=twist,subtotal=subtotal))
    return dict(N=N,p=p,W=W,q=q,d=d,residue=v,levels=levels)

def compression_checks(rows):
    for q in (1,3,5,7,9,15,21,25,35,49,77):
        for W in ("P","Q"):
            for m in range(1,33):
                assert a(W,q*m)==chi4(q)*tau(q)**m*a(swap(W,q),m)
        for r in (3,5,7,9):
            assert tau(q*r)==tau(q)**r*tau(r)==tau(r)**q*tau(q)
    out=[];mutations=0
    for N in (8,31,97,251):
        for p in (3,5,7,11,17,19,31,47,71):
            if p>8*N:continue
            for W in ("P","Q"):
                z=compressed(N,p,W)
                raw=mod(z["q"]*rows[N][W]/b**N,z["q"])
                assert raw==z["residue"]==compressed(N,p,W,jets=True)["residue"]
                if compressed(N,p,W,True)["residue"]!=raw:mutations+=1
                out.append(z)
    assert mutations>0
    return dict(checks=out,rejected_no_twist=mutations)

def run():
    rows=rt.history(384)
    banks=[]
    for B in (64,128,251):
        ports=[primary_port(B,p) for p in rt.fo.primes(8*B) if p>6*B and p<8*B]
        checks=[check_port(rows,p,B) for p in ports]
        # retain directed phases at first/middle/last protected primes
        phase=[]
        for i in (0,len(ports)//2,len(ports)-1):
            p=ports[i];z=checks[i]
            phase.append(dict(p=p["p"],primary=means([r["u"] for r in z]),
                              null_product=means([rows[r["n"]]["delta"] for r in z]),
                              anchor_product=means([r["anchor"] for r in z]),
                              raw_anchors=[z[0],z[-1]]))
        banks.append(dict(B=B,ports=ports,greedy=greedy(ports,B),
                          gates=[gate(ports,B,D) for D in (1,6,24,61)],
                          all_rows_sha256=go.digest(checks),phases=phase))
    shadows=[]
    for M,d in ((8,1),(19,3),(31,8),(97,0)):
        gap=(lambda n,d=d:d) if d else (lambda n:max(1,n.bit_length()//2))
        z=shadow(rows,M,M+180,target(rows,M),gap)
        shadows.append(dict(M=M,d=d,A=z["A"],sha256=go.digest(z),
                            corrections=[(r["n"],r["e"],r["D"],r["scheduled"]) for r in z["rows"]],
                            first=z["rows"][0],last=z["rows"][-1]))
    births=birth_digits(rows)
    fr=[dict(B=B,W=W,rows=frozen(rows,B,3*B//2,W)) for B in (64,128,251) for W in ("P","Q")]
    full=dict(history_digest=go.digest(rows),ports=banks,shadows=shadows,births=births,
              frozen=fr,compression=compression_checks(rows),difference_vectors=[differences(x) for x in (1,2,4,8)])
    # Compact canonical witness: source/history/winding and every exact row can replay.
    result=dict(full_sha256=go.digest(full),ports=banks,shadows=shadows,compression=full["compression"],
                births=[dict(n=x["n"],p=x["p"],digit=x["digit"],raw_pP=x["raw_pP"],raw_pQ=x["raw_pQ"]) for x in births],
                frozen=[dict(B=x["B"],W=x["W"],sha256=go.digest(x),last=x["rows"][-1]) for x in fr],
                difference_vectors=[dict(M=x["M"],count=x["count"],sha256=go.digest(x)) for x in full["difference_vectors"]])
    if "--receipt" in sys.argv:
        out=Path(sys.argv[sys.argv.index("--receipt")+1]);out.mkdir(parents=True,exist_ok=True)
        data=gzip.compress(go.encode(result).encode(),mtime=0)
        (out/"receipt.json.gz").write_bytes(data)
        compact=dict(full_sha256=result["full_sha256"],receipt_sha256=hashlib.sha256(data).hexdigest(),
                     receipt_bytes=len(data),history_digest=full["history_digest"],
                     compression_checks=len(full["compression"]["checks"]),
                     rejected_no_twist=full["compression"]["rejected_no_twist"],
                     birth_count=len(births),difference_vectors=result["difference_vectors"],
                     shadows=[dict(M=x["M"],d=x["d"],A=x["A"],sha256=x["sha256"],
                                   edits=sum(e!=0 for n,e,D,sc in x["corrections"])) for x in shadows],
                     ports=[dict(B=x["B"],count=len(x["ports"]),greedy=x["greedy"],all_rows_sha256=x["all_rows_sha256"],
                                 phases=[{k:v for k,v in y.items() if k!="raw_anchors"} for y in x["phases"]]) for x in banks],
                     frozen=[dict(B=x["B"],W=x["W"],sha256=x["sha256"]) for x in result["frozen"]])
        (out/"RESULTS.json").write_text(json.dumps(json.loads(go.encode(compact)),indent=2)+"\n")
    else:
        print(go.encode(full if "--full" in sys.argv else result))

if __name__=="__main__":
    if "--raw-port" in sys.argv:
        i=sys.argv.index("--raw-port");B,p=map(int,sys.argv[i+1:i+3])
        print(go.encode(check_port(rt.history(3*B//2),primary_port(B,p),B)))
    elif "--raw-history" in sys.argv:
        print(go.encode(rt.history(int(sys.argv[sys.argv.index("--raw-history")+1]))))
    else:run()
