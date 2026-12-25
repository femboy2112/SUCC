"""Exact conditional innovation receipts. No sampling of alternate sources as native."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import lru_cache
from importlib.util import spec_from_file_location,module_from_spec
from itertools import product
from math import gcd,lcm,prod
from pathlib import Path
import gzip,hashlib,json
ROOT=Path(__file__).resolve().parent
def load(name,path):
    spec=spec_from_file_location(name,path);m=module_from_spec(spec);spec.loader.exec_module(m);return m
AR=load("ic_ar",ROOT.parent/"principia_ancorae_relativae/probe.py")
RE=load("ic_re",ROOT.parent/"principia_ramificationis_eisensteinianae/probe.py")
TG=RE.TG
def frac(x):return x%1
def floor(x):return x//1
def literal(n):
    h=2*n-1
    P=4*F(1,8*n-7)-2*F(1,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
    Q=4*F(1,8*n-6)+2*F(1,8*n-5)+2*F(1,8*n-4)-F(1,2*(8*n-1))
    EP=lcm(h,4*n-1,8*n-7,8*n-3);EQ=lcm(h,4*n-3,8*n-5,8*n-1);g=lcm(3,h)
    assert gcd(EP,EQ)==g and gcd(P.denominator,Q.denominator)==g//(3 if n%9==8 else 1)
    a,b=EP//g,EQ//g;L=lcm(EP,EQ);s=L*(P-Q);assert s.denominator==1
    gamma=F((int(s)*pow(b,-1,a))%a,EP) if a>1 else F(0)
    assert 0<=gamma<F(1,g)
    assert P-gamma==(3 if n==1 else 0)
    return P,Q,EP,EQ,g,gamma
def shadow(H,g,k=0,c=0):
    T=lcm(H,g);delta=T//H;d=g//delta;coef=T//g
    assert gcd(coef,delta)==1
    counts=Counter();pairs=Counter();shifts=[]
    for u in range(g):
        y=(16*delta*k+c+coef*u)%T
        counts[y%delta]+=1;pairs[(u%delta,u//delta)]+=1;shifts.append(y)
    assert counts==Counter({r:d for r in range(delta)}) and len(pairs)==g and set(pairs.values())=={1}
    assert len(set(shifts))==g
    for u,v in [(g-1,g-1),(delta-1,1),(0,g-1)]:
        r,s=divmod(u,delta)[::-1];r1,s1=divmod(v,delta)[::-1]
        assert ((r+r1)%delta+delta*((s+s1+(r+r1)//delta)%d))==(u+v)%g
    # Cyclic Fourier annihilator: test complete geometric progression by exact residue counts.
    for h in set([0,1,g,T-1,min(T-1,2*g)]):
        r=Counter((h*x)%T for x in shifts)
        if h%g==0:assert len(r)==1
        else:assert len(r)==g//gcd(h,g) and len(set(r.values()))==1
    return dict(H=H,g=g,delta=delta,old=d,k=k,c=c,counts=sorted(counts.items()),shift_coefficient=coef)
def lc(N):
    H=1;k=0;v=F(0);V=F(0);P=F(0);Q=F(0);rows=[]
    for n in range(1,N+1):
        rp,rq,EP,EQ,g,gamma=literal(n)
        T=lcm(H,g);delta=T//H
        y=16*v+H*gamma;m=floor(y);u=frac(y);d=floor(delta*u);vn=frac(delta*u);c=delta*m+d
        z=16*delta*k+c;w,kn=divmod(z,T)
        V=16*V+gamma;P=16*P+rp;Q=16*Q+rq
        assert P-V==3*16**(n-1)
        assert kn==floor(T*frac(P)) and vn==frac(T*frac(P))
        assert d==kn%delta and c==T*(16*v/H+gamma-vn/T)
        assert (m+(d+vn)/delta-H*gamma)/16==v
        assert F(kn+T*w-c,16*delta)==k
        assert abs(F(d,delta)-u)==vn/delta
        # Complete local envelope representatives and source singleton (integer lifts cannot repair).
        allowed=[a for a in range(g) if any(0<=rp+F(a,g)+z<F(1,g) for z in (-4,-3,-2,-1,0,1))]
        assert allowed==[0]
        sh=shadow(H,g,k,c)
        # H massive; reduced local quotient enumeration stays at g.
        rows.append(dict(n=n,rp=rp,rq=rq,EP=EP,EQ=EQ,g=g,gamma=gamma,P=P,Q=Q,null=P-Q,V=V,W=floor(P),phase=frac(P),Hprev=H,H=T,oldk=k,oldv=v,delta=delta,y=y,m=m,u=u,d=d,v=vn,c=c,w=w,k=kn,shadow=sh,allowed=allowed))
        H,k,v=T,kn,vn
    return rows
def ap(k,j,t):
    n=AR.AP.Native(k,j+t)
    r=AR.replay(k,j,n.cut[j],t)
    assert r["ref"]==n.om[j:j+t+1] and r["force"]==n.kicks[j:j+t]
    D=n.om[j].denominator;rows=[]
    for i,f in enumerate(r["force"]):
        old=r["ref"][i];new=r["ref"][i+1];T=lcm(D,f.denominator);R=T//D
        z=int(D*old);z1=int(T*new);Fj=int(T*f)
        assert Qint(D*old)==z and Qint(T*new)==z1 and Qint(T*f)==Fj
        assert z1==16*R*z-Fj and z1%R==(-Fj)%R
        assert F(z1+Fj,16*R)==z and T%new.denominator==0
        # Source-real axis chart transport on exact rational chart with deck lattice moved.
        A=RE.chart(F(1,8));x=(old,F(0));x1=(new,F(0))
        assert RE.mv(A,x1)==RE.sub(RE.scale(16,RE.mv(A,x)),RE.mv(A,(f,F(0))))
        rows.append(dict(j=j+i,J=n.cut[j+i],Jnext=n.cut[j+i+1],old=old,new=new,f=f,lanes=r["lanes"][i],W=n.W[j+i],Wnext=n.W[j+i+1],Gamma=n.gam[j+i],GammaNext=n.gam[j+i+1],signed_w=n.w[j+i],D=D,T=T,R=R,z=z,z1=z1,force_numerator=Fj,d=z1%R,quotient=z1//R,reduced=new.denominator))
        D=T
    return dict(k=k,j=j,t=t,rows=rows)
def Qint(x):
    assert F(x).denominator==1;return int(x)
def debt(rows,q,mark,target):
    counts=defaultdict(Counter)
    for r in rows:counts[mark(r)][target(r)]+=1
    N=len(rows);D=F(0);tv=F(0)
    for a,c in counts.items():
        n=sum(c.values());D+=F(q*sum(v*v for v in c.values()),N*n)-F(n,N)
        tv+=sum(abs(F(c[z],n)-F(1,q)) for z in range(q))*F(n,2*N)
    assert 0<=D<=q-1 and 4*tv*tv<=D
    return dict(debt=D,tv=tv,counts=[[str(a),sorted(c.items())] for a,c in sorted(counts.items(),key=lambda x:str(x[0]))],N=N,q=q)
def conditional_square(rows,A,B,C):
    ac=Counter();bc=Counter();cc=Counter();abc=Counter()
    for r in rows:
        c=C(r);a=(c,A(r));b=(c,B(r))
        cc[c]+=1;ac[a]+=1;bc[b]+=1;abc[a,b]+=1
    res=F(0);ind=F(0);cells=[]
    for a,na in ac.items():
        for b,nb in bc.items():
            if a[0]!=b[0]:continue
            nc=cc[a[0]];nab=abc[a,b]
            # Squared normalized-indicator overlap difference, independent from conditional law computation.
            d=F(nab)-F(na*nb,nc)
            res+=d*d/(na*nb)
            pa,pb,pab=F(na,nc),F(nb,nc),F(nab,nc)
            ind+=(pab-pa*pb)**2/(pa*pb)
            cells.append((a,b,nab,na,nb,nc))
    assert res==ind
    return dict(defect=res,cells=cells)
def controls():
    rows=list(product(range(3),range(5)))
    crt=conditional_square(rows,lambda r:r[0],lambda r:r[1],lambda r:0)
    assert crt["defect"]==0
    bits=list(product(range(2),repeat=2))
    xor=conditional_square(bits,lambda r:r[0],lambda r:r[1],lambda r:r[0]^r[1])
    assert xor["defect"]==2
    blind=debt(rows,5,lambda r:r[0],lambda r:r[1]);full=debt(rows,5,lambda r:r,lambda r:r[1])
    assert blind["debt"]==0 and full["debt"]==4
    xor_joint=debt(bits,4,lambda r:r[0]^r[1],lambda r:2*r[0]+r[1])
    assert xor_joint["debt"]==1
    # uniform comparison of F_3 x F_5 including linear marks: exact image of kernel vs fibre.
    linear=[]
    for a,b in product(range(3),repeat=2):
        bank=list(product(range(3),repeat=2));marks=defaultdict(set)
        for x,y in bank:marks[(a*x+b*y)%3].add(y)
        K=marks[0]
        assert all(len(v)==len(K) for v in marks.values())
        D=debt(bank,3,lambda r:(a*r[0]+b*r[1])%3,lambda r:r[1])
        assert (D["debt"]==0)==(len(K)==3)
        linear.append((a,b,sorted(K),D))
    # Predictable finite lock: two independent signed coin innovations vs known alternating path.
    # With predictable a2=X1 the second innovation remains orthogonal.
    vec=[(x,x*y) for x,y in product((-1,1),repeat=2)]
    assert sum(x*y for x,y in vec)==0 and F(sum((x+y)**2 for x,y in vec),len(vec))==2
    predictable=[(x,x) for x in (-1,1)];assert sum(x*y for x,y in predictable)==2
    # exact correlated characteristic example at theta=pi, X1=X2: marginals zero, joint one.
    factorized=F(sum(x for x,y in predictable),2)*F(sum(y for x,y in predictable),2)
    exact=F(sum(x*y for x,y in predictable),2);assert factorized==0 and exact==1
    return dict(crt=crt,xor=xor,blind=blind,full=full,xor_joint=xor_joint,linear=linear,martingale=vec,known_lock=predictable,correlated_factorization=[factorized,exact])
def empirical(rows):
    # Fixed first-prime bank, no p-power repeats, n>=2. Fixed dyadic bin q=4, separate time holdout.
    first=[r for r in rows if r["n"]>=2 and r["delta"]>1 and 2*r["n"]-1==r["delta"]]
    sample=[];prior=0
    for r in first:
        p=r["delta"];a=floor(4*r["u"]);d=floor(F(4*r["d"],p))
        assert abs(a-d)<=1 or p<4
        sample.append(dict(n=r["n"],p=p,a=a,d=d,prior=prior,u=r["u"],digit=r["d"],distance=r["v"]/p))
        prior=d
    N=rows[-1]["n"];train=[r for r in sample if r["n"]<=N//2];hold=[r for r in sample if r["n"]>N//2]
    assert train and hold
    def metrics(s):return dict(anchor=debt(s,4,lambda r:0,lambda r:r["a"]),digit=debt(s,4,lambda r:0,lambda r:r["d"]),prior=debt(s,4,lambda r:r["prior"],lambda r:r["d"]),full=debt(s,4,lambda r:r["n"],lambda r:r["d"]),bin_disagreements=sum(r["a"]!=r["d"] for r in s))
    count=defaultdict(Counter)
    for r in train:count[r["prior"]][r["d"]]+=1
    def predict(r):
        c=count[r["prior"]];return min(range(4),key=lambda z:(-c[z],z))
    return dict(sample=sample,train=metrics(train),holdout=metrics(hold),train_hits=sum(predict(r)==r["d"] for r in train),holdout_hits=sum(predict(r)==r["d"] for r in hold),train_N=len(train),holdout_N=len(hold),training_table=[[k,sorted(v.items())] for k,v in sorted(count.items())])
def centered(counts,q):
    y=[0]*(16*q)
    for cell,n in counts.items():
        a,V=divmod(cell,q)
        for b in range(16):y[b*q+V]-=n
        y[cell]+=16*n
    return tuple(y)
def vsum(vs,size):return tuple(sum(v[i] for v in vs) for i in range(size))
def vsub(x,y):return tuple(a-b for a,b in zip(x,y))
def inner(x,y):return sum(a*b for a,b in zip(x,y))
def cell(x,q):return floor(16*q*frac(x))
def block_response(rows,lo,hi,q):
    seq=[x for x in rows if lo<=x["n"]<=hi];B=len(seq);size=16*q
    starts=[i for i,r in enumerate(seq) if r["n"]>=2 and r["delta"]==2*r["n"]-1]
    prefix=centered(Counter(cell(r["phase"],q) for r in seq[:starts[0]]),q) if starts else centered(Counter(cell(r["phase"],q) for r in seq),q)
    blocks=[];mus=[];Ms=[]
    for i,j in zip(starts,starts[1:]+[B]):
        r=seq[i];p=r["delta"];d=r["d"];coef=r["Hprev"]%p;assert coef
        bank=seq[i:j];direct=Counter(cell(x["phase"],q) for x in bank)
        allcounts=Counter();selected=None;normsum=0
        for e in range(p):
            a=((e-d)*pow(coef,-1,p))%p
            C=Counter(cell(x["phase"]+F(a*pow(16,x["n"]-r["n"],p)%p,p),q) for x in bank)
            allcounts.update(C);Y=centered(C,q);normsum+=inner(Y,Y)
            if e==d:selected=Y;assert a==0 and C==direct
        # Independent complete translated grid count per clock from interval ceil endpoints.
        check=Counter()
        for x in bank:
            v=x["phase"]
            # p lattice points have the same fractional shift frac(p*v)/p
            offset=frac(p*v)
            for l in range(size):
                # count integers k with p*l/size-offset <= k < p*(l+1)/size-offset
                a=F(p*l,size)-offset;b=F(p*(l+1),size)-offset
                c=-floor(-b)+floor(-a)
                if c:check[l]+=c
        assert allcounts==check
        mu=tuple(F(z,p) for z in centered(allcounts,q));M=vsub(selected,mu)
        assert normsum>=p*inner(mu,mu)
        blocks.append(dict(n=r["n"],end=bank[-1]["n"],p=p,actual_digit=d,coefficient=coef,selected=selected,aggregate_counts=sorted(allcounts.items()),mu=mu,M=M,comparison_centered_energy=F(normsum,p)-inner(mu,mu)))
        mus.append(mu);Ms.append(M)
    # The actual vector is not an expectation. Preserve all cross terms and drift.
    full=centered(Counter(cell(r["phase"],q) for r in seq),q)
    drift=vsum([prefix]+mus,size);innovation=vsum(Ms,size)
    assert vsum([drift,innovation],size)==full
    diag=sum(inner(x,x) for x in Ms)
    cross=sum(2*inner(x,y) for i,x in enumerate(Ms) for y in Ms[i+1:])
    assert inner(innovation,innovation)==diag+cross
    energy=F(q,16*B*B)*inner(full,full)
    parts=[inner(drift,drift),2*inner(drift,innovation),diag,cross]
    assert energy==F(q,16*B*B)*sum(parts)
    return dict(lo=lo,hi=hi,q=q,blocks=blocks,prefix=prefix,drift=drift,innovation=innovation,energy=energy,parts=[F(q,16*B*B)*z for z in parts])
def run():
    rows=lc(192);aps=[ap(k,j,t) for k,j,t in [(1,0,12),(2,8,16),(3,19,12),(4,32,16),(2,57,12),(5,80,16)]]
    return dict(lc=rows,ap=aps,controls=controls(),empirical=empirical(rows),blocks=[block_response(rows,lo,hi,q) for lo,hi in [(1,96),(97,192)] for q in [1,16]])
def ser(x):
    if isinstance(x,F):return str(x)
    raise TypeError(type(x))
def main():
    r=run();raw=json.dumps(r,sort_keys=True,separators=(",",":"),default=ser).encode();data=gzip.compress(raw,mtime=0)
    for p in ROOT.glob("receipt.json.gz.part*"):p.unlink()
    parts=[]
    for i in range(0,len(data),49152):
        b=data[i:i+49152];p=ROOT/("receipt.json.gz.part%02d"%(i//49152));p.write_bytes(b);parts.append(dict(name=p.name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
    manifest=dict(bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),raw_sha256=hashlib.sha256(raw).hexdigest(),parts=parts)
    (ROOT/"RECEIPT_MANIFEST.json").write_text(json.dumps(manifest,indent=2)+"\n")
    e=r["empirical"]
    result=dict(lc_ticks=len(r["lc"]),growth=sum(x["delta"]>1 for x in r["lc"]),first_prime_births=len(e["sample"]),higher_power_growth=sum(x["delta"]>1 and x["n"]>=2 and x["delta"]!=2*x["n"]-1 for x in r["lc"]),ap_windows=len(r["ap"]),ap_ticks=sum(len(x["rows"]) for x in r["ap"]),ap_growth=sum(y["R"]>1 for x in r["ap"] for y in x["rows"]),train_N=e["train_N"],holdout_N=e["holdout_N"],train_hits=e["train_hits"],holdout_hits=e["holdout_hits"],train={k:v["debt"] for k,v in e["train"].items() if isinstance(v,dict)},holdout={k:v["debt"] for k,v in e["holdout"].items() if isinstance(v,dict)},train_bin_disagreements=e["train"]["bin_disagreements"],holdout_bin_disagreements=e["holdout"]["bin_disagreements"],xor_square=r["controls"]["xor"]["defect"],block_energy=[dict(lo=x["lo"],hi=x["hi"],q=x["q"],energy=x["energy"],parts=x["parts"]) for x in r["blocks"]])
    (ROOT/"RESULTS.json").write_text(json.dumps(result,default=ser,indent=2)+"\n");print(json.dumps(result,default=ser))
if __name__=="__main__":main()
