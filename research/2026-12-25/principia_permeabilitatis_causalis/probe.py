"""Exact native permeability probes: comparison fibres and selected history stay distinct."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec
import hashlib, json, sys
if hasattr(sys, "set_int_max_str_digits"): sys.set_int_max_str_digits(0)
ROOT = Path(__file__).resolve().parent
def load(name, path):
    spec=spec_from_file_location(name,path)
    mod=module_from_spec(spec);spec.loader.exec_module(mod);return mod
CR=load("pc_cr",ROOT.parent/"principia_circulationis_relativae/probe.py")
IC=CR.IC
def floor(x): return F(x)//1
def enc(x):
    if isinstance(x,F): return [x.numerator,x.denominator]
    if isinstance(x,dict): return {str(k):enc(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)): return [enc(v) for v in x]
    return x
def canonical(x): return json.dumps(enc(x),sort_keys=True,separators=(",",":")).encode()
def sha(x): return hashlib.sha256(canonical(x)).hexdigest()
def divisors(n): return [m for m in range(1,n+1) if n%m==0]
def fibre(H,g,m,offset=0):
    T=lcm(H,g);d=T//H;a=T//g
    assert g%m==0 and gcd(a,d)==1
    C=defaultdict(Counter)
    for u in range(g): C[u%m][(offset+a*u)%d]+=1
    h=gcd(m,d);R=d//h;mult=g//lcm(m,d)
    for z,c in C.items():
        assert set(c)=={x for x in range(d) if (x-offset-a*z)%h==0}
        assert len(c)==R and set(c.values())=={mult}
    return dict(H=H,g=g,m=m,delta=d,offset=offset,R=R,mult=mult,marks=len(C),
                capture1=F(1,R),capture5=min(F(1),F(5,R)))
def adaptive_tree(H,g):
    # Choose second query from first outcome, not from unseen u.
    d=lcm(H,g)//H;a=lcm(H,g)//g;ds=divisors(g)
    first=ds[min(1,len(ds)-1)];leaves=defaultdict(list)
    for u in range(g):
        z=u%first;second=ds[(z+1)%len(ds)]
        leaves[(first,z,second,u%second)].append(u)
    capture=F(0)
    for (m,z,n,w),us in leaves.items():
        ell=lcm(m,n);assert len(us)==g//ell
        c=Counter((a*u)%d for u in us)
        assert len(c)==d//gcd(ell,d) and len(set(c.values()))==1
        capture+=F(len(us),g*len(c))
    assert capture<=min(F(1),F(len(leaves),d))
    return dict(H=H,g=g,delta=d,leaves=len(leaves),capture1=capture)
def aperture(delta,I,shift):
    """Half-open old-residual interval, exact integer floor before reducing mod delta."""
    lo,hi=I;assert 0<=lo<hi<=1
    a=delta*(16*lo+shift);b=delta*(16*hi+shift)
    first=floor(a);last=CR.ceil(b)-1
    K=min(delta,last-first+1)
    assert K>=min(delta,16*delta*(hi-lo))
    return dict(delta=delta,I=I,shift=shift,first=first,last=last,K=K)
def grid(p,q):
    # Exact uniform comparison birth-grid bin law, floor(q*d/p).
    return tuple(F(((a+1)*p+q-1)//q-(a*p+q-1)//q,p) for a in range(q))
def metrics(rows,q,M,R=2):
    """rows: (clock, mark, target, comparison prime); declared finite measure."""
    assert rows and 0<=M<=q and R>=0
    counts=defaultdict(Counter);by=defaultdict(list)
    for j,w,a,p in rows:
        assert 0<=a<q and p>0
        counts[w][a]+=1;by[w].append((j,a,p))
    N=len(rows);W=len(by)
    support=F(sum(sum(sorted(c.values(),reverse=True)[:M]) for c in counts.values()),N)
    collision=sum(F(sum(v*v for v in c.values()),N*sum(c.values())) for c in counts.values())
    debt=q*collision-1
    alpha=F(M,q)
    assert support<=1 and support>=alpha and (support-alpha)**2<=alpha*(1-alpha)*debt
    assert support**2<=M*collision
    diag=F((q-1)*W,N);near=F(0);far=F(0)
    cdiag=F(0);cnear=F(0);cfar=F(0);drift=F(0);mixed=F(0)
    for w,rs in by.items():
        n=len(rs);weight=F(q,N*n);u=F(1,q)
        ys=[];gs=[]
        for j,a,p in rs:
            nu=grid(p,q)
            assert sum(nu)==1 and max(abs(t-u) for t in nu)<=F(1,p)
            ys.append(tuple(F(int(k==a))-nu[k] for k in range(q)))
            gs.append(tuple(t-u for t in nu))
        dot=lambda x,y:sum(a*b for a,b in zip(x,y))
        sy=tuple(map(sum,zip(*ys)));sg=tuple(map(sum,zip(*gs)))
        drift+=weight*dot(sg,sg);mixed+=2*weight*dot(sy,sg)
        for i,(j,a,p) in enumerate(rs):
            cdiag+=weight*dot(ys[i],ys[i])
            for k in range(i):
                t,b,_=rs[k];v=2*weight*(int(a==b)-u);cv=2*weight*dot(ys[i],ys[k])
                if abs(j-t)<=R:near+=v;cnear+=cv
                else:far+=v;cfar+=cv
    assert diag+near+far==debt and abs(near)<=F(2*q*R*W,N)
    assert cdiag+cnear+cfar+drift+mixed==debt
    assert drift<=F(q*q,min(p for _,_,_,p in rows)**2)
    assert mixed*mixed<=4*drift*(cdiag+cnear+cfar)
    return dict(N=N,W=W,q=q,M=M,R=R,oracle_support=support,collision=collision,debt=debt,
                diag=diag,near=near,far=far,centered_diag=cdiag,centered_near=cnear,
                centered_far=cfar,grid_drift=drift,mixed=mixed,
                counts=[[str(w), sorted(c.items())] for w,c in sorted(counts.items(),key=lambda kv:str(kv[0]))])
def fit(train,hold,q,M):
    c=defaultdict(Counter)
    for _,w,a,_ in train:c[w][a]+=1
    banks={w:tuple(sorted(range(q),key=lambda a:(-v[a],a))[:M]) for w,v in c.items()}
    default=tuple(range(M));hits=sum(a in banks.get(w,default) for _,w,a,_ in hold)
    return dict(hits=hits,N=len(hold),rate=F(hits,len(hold)),
                banks=[[str(w),b] for w,b in sorted(banks.items(),key=lambda kv:str(kv[0]))],
                unseen=sum(w not in banks for _,w,_,_ in hold),unseen_fallback=default)
def periodic_limit(digits,start,K):
    """Upper envelope over any autonomous K-state deterministic one-address machine.
    Even state/description chosen with hindsight; finite right censoring explicit.
    """
    tail=digits[start:];best=(-1,None,None)
    for h in range(K):
        for p in range(1,K-h+1):
            stop=min(h+p,len(tail))
            while stop<len(tail) and tail[stop]==tail[h+(stop-h)%p]:stop+=1
            if stop>best[0]:best=(stop,h,p)
    stop,h,p=best
    return dict(start=start,K=K,match=stop,preperiod=h,period=p,
                censored=stop==len(tail),mismatch=digits[start+stop] if stop<len(tail) else None)
def periodic_limit_reference(digits,start,K):
    s=digits[start:]
    # Independent prefix consistency via constraints at lag p.
    for length in range(len(s),-1,-1):
        if any(all(s[i]==s[i-p] for i in range(h+p,length))
               for h in range(K) for p in range(1,K-h+1)):
            return length
    raise AssertionError
def source(N=256,extra_digits=64):
    source=IC.lc(N)
    D=N+extra_digits
    B=CR.bbp_bank(D+24)[-1]["B"];G=CR.geo_bank(2*D+64)[-1]["G"]
    assert CR.overlap(B,G)
    digits=[];w=[];prev=0;birth=[];checks=[]
    for r in source:
        n=r["n"];H=r["H"];g=r["g"];d=r["delta"]
        # Every field, including raw signed difference, carry, winding and shadow, committed.
        checks.append(sha(r))
        # independently certified true radix-16 digit, not truncated P.
        Wb=CR.floor_cert(CR.scale(B,16**(n-1)));Wg=CR.floor_cert(CR.scale(G,16**(n-1)))
        db=CR.floor_cert(CR.scale(B,16**n));dg=CR.floor_cert(CR.scale(G,16**n))
        assert None not in (Wb,Wg,db,dg) and Wb==Wg and db==dg
        digit=db-16*Wb;assert 0<=digit<16
        digits.append(digit);w.append(Wb-r["W"]);assert w[-1] in (0,1)
        assert r["k"]%d==r["d"] and r["allowed"]==[0]
        if d>1:
            kind="first" if n>1 and 2*n-1==d else ("seed" if n==1 else "power")
            # Prior readouts only; prime p is the declared current transport modulus, not a mark.
            b=dict(n=n,p=d,kind=kind,target=r["d"],prior=prev,
                   coarse=floor(4*r["oldv"]),deck3=r["oldk"]%3)
            birth.append(b);prev=floor(F(4*r["d"],d))
    for n in range(N+1,D+1):
        W=CR.floor_cert(CR.scale(B,16**(n-1)));V=CR.floor_cert(CR.scale(B,16**n))
        assert W is not None and V is not None
        assert W==CR.floor_cert(CR.scale(G,16**(n-1))) and V==CR.floor_cert(CR.scale(G,16**n))
        assert 0<=V-16*W<16
        digits.append(V-16*W)
    return source,digits,w,birth,checks
def data():
    src,digits,wind,birth,checks=source()
    # Comparison fibres are exhaustive at native birth/plateau clocks; sample all genuine divisors.
    fibres=[]
    for r in src:
        for m in divisors(r["g"]):
            fibres.append(fibre(r["Hprev"],r["g"],m,r["c"]))
    # retain exact raw source via deterministic reversible replay and per-clock digest.
    tables=[]
    for kind in ("first","power","all"):
        bs=[r for r in birth if (r["kind"]==kind or kind=="all") and r["kind"]!="seed"]
        for q in (4,16,64):
            for markname,mark in (("blind",lambda r:0),("anchor4",lambda r:r["coarse"]),
                                  ("prior4",lambda r:r["prior"]),("anchor4_deck3",lambda r:(r["coarse"],r["deck3"])),
                                  ("identity_control",lambda r:r["n"])):
                rows=[(r["n"],mark(r),r["target"]*q//r["p"],r["p"]) for r in bs]
                tr=[r for r in rows if r[0]<=128];ho=[r for r in rows if r[0]>128]
                for subset,s in (("train",tr),("holdout",ho)):
                    if s:tables.append(dict(kind=kind,mark=markname,split=subset,
                         metric=metrics(s,q,1),trained=fit(tr,ho,q,1) if tr and ho and subset=="holdout" else None))
    apertures=[]
    for r in src:
        if r["delta"]>1:
            for b in (2,4,6,8,12):
                D=2**b;z=floor(D*r["oldv"])
                case=aperture(r["delta"],(F(z,D),F(z+1,D)),r["Hprev"]*r["gamma"])
                actual=r["d"];lo,hi=case["first"],case["last"]
                assert CR.ceil(F(lo-actual,r["delta"]))<=floor(F(hi-actual,r["delta"]))
                apertures.append(dict(n=r["n"],bits=b,count=case["K"],first=lo,last=hi,actual=actual))
    clocks=[]
    for K in (1,2,4,8,16,32):
        for j in range(0,224):
            r=periodic_limit(digits,j,K)
            if j%17==0 and K<=8:assert r["match"]==periodic_limit_reference(digits,j,K)
            clocks.append(r)
    # Capture-bound calibration, maximally biased and exactly uniform, primary leakage and adaptive query.
    unif=[(i,0,i%4,4) for i in range(16)]
    point=[(i,0,1,4) for i in range(16)]
    controls=dict(uniform=metrics(unif,4,1),point=metrics(point,4,1),
        first_birth=fibre(15,21,3),repeated_power=fibre(9,27,3),
        adaptive=[adaptive_tree(H,g) for H,g in [(1,15),(9,27),(15,21),(45,105),(9,9)]])
    assert controls["uniform"]["debt"]==0 and controls["point"]["debt"]==3
    assert controls["first_birth"]["R"]==7 and controls["repeated_power"]["R"]==1
    # source countermodel: same full finite glyphs followed by predictable constant tail.
    # Finite receipts never settle infinite behavior.
    summary=dict(N=len(src),completed_digits=len(digits),births=Counter(r["kind"] for r in birth),fibre_cases=len(fibres),aperture_cases=len(apertures),
        digit_sha=sha(digits),raw_source_sha=sha(checks),kappa_counts=Counter(wind),metrics_count=len(tables),
        periodic=[dict(K=K,maximum=max(r["match"] for r in clocks if r["K"]==K),
                       censored=sum(r["censored"] for r in clocks if r["K"]==K),
                       starts=sum(r["K"]==K for r in clocks)) for K in (1,2,4,8,16,32)],
        holdout=[dict(kind=r["kind"],q=r["metric"]["q"],mark=r["mark"],N=r["metric"]["N"],
                      W=r["metric"]["W"],oracle=r["metric"]["oracle_support"],debt=r["metric"]["debt"],
                      trained=r["trained"]["rate"] if r["trained"] else None)
                 for r in tables if r["split"]=="holdout" and r["kind"]=="first" and r["metric"]["q"]==16])
    receipt=dict(source_row_sha256=checks,hex_digits="".join(format(a,"x") for a in digits),kappa=wind,
                 births=birth,fibre_sha256=sha(fibres),fibre_count=len(fibres),
                 tables=tables,apertures=apertures,periodic=clocks,controls=controls)
    return summary,receipt
def main():
    summary,receipt=data()
    # Deterministic compact receipt; raw fields are reconstructed by IC.lc and hashed per clock.
    raw=canonical(receipt)
    import gzip
    z=gzip.compress(raw,mtime=0)
    chunk=48000
    parts=[]
    for i,st in enumerate(range(0,len(z),chunk)):
        name=f"receipt.json.gz.part{i:02d}";b=z[st:st+chunk];(ROOT/name).write_bytes(b)
        parts.append(dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
    manifest=dict(parts=parts,raw_sha256=hashlib.sha256(raw).hexdigest(),gzip_sha256=hashlib.sha256(z).hexdigest(),
                  bytes=len(z),source_replay="IC.lc(256), canonical full-row SHA256; no source alternatives authenticated")
    (ROOT/"RECEIPT_MANIFEST.json").write_text(json.dumps(manifest,indent=2)+"\n")
    (ROOT/"RESULTS.json").write_text(json.dumps(enc(summary),indent=2)+"\n")
    print(json.dumps(enc(summary),indent=2))
if __name__=="__main__":main()
