"""Native marked accelerated quotient, carry horizon and equal-clock exclusion."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict,Counter
from itertools import combinations
from math import comb
import sys,json,random,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'principia_polorum_virtualium'))
import poles as vp
rc=vp.rc;cc=vp.cc

def decompose(x):
    y,a=cc.step(x);a0,_=vp.chart(y,0);k=(a-a0)//2
    assert vp.rail(y,k)==x
    return y,k

def compose(y,k):return vp.rail(y,k)

def cutoff_count(B,y):
    a0,_=vp.chart(y,0);r=(3*B+1)//(2**a0*y)
    return (r.bit_length()+1)//2 if r else 0

def mark(w):
    n,A,C,*_=cc.mark(w);return n,A,C

def boundary(y,n,A,C):
    if y<=0 or y%2!=1:raise ValueError('positive odd terminal')
    w=cc.decode(n,A,C)
    if mark(w)!=(n,A,C):raise ValueError('illegal carry')
    p=2**A;h=3**n;u=p*y-C
    if u<=0 or u%h or (u//h)%2!=1:raise ValueError('illegal boundary')
    x=u//h;ww,xs=cc.itinerary(x,n)
    if ww!=w or xs[-1]!=y:raise ValueError('boundary replay')
    return x,w,xs

def prefix(C,n,A,b):
    """All interior cumulative depths strictly below b, from the low carry alone."""
    if n<1 or A<n or b<1:raise ValueError('nonempty chronology, positive aperture')
    C=C%2**b;s=0;out=[]
    for j in range(n-1):
        m=2**(b-s);d=(C-3**(n-1-j))%m
        if d==0:break
        a=cc.valuation(d)
        if a<1:raise ValueError('nonpositive gap')
        s+=a;out.append(a);C=d//2**a
    return tuple(out)

def multiplicity(n,A,b,pre):
    r=len(pre)
    if r==n-1:return 1
    return comb(A-b,n-r-1) if A-b>=n-r-1 else 0

def compositions(A,n):
    for cuts in combinations(range(1,A),n-1):
        pts=(0,)+cuts+(A,)
        yield tuple(b-a for a,b in zip(pts,pts[1:]))

def dp_bank(N,K):
    # state=(sum exponent, C mod 3**n); value=(multiplicity,max C,max word).
    rows=[{(0,0):(1,0,())}]
    for n in range(1,N+1):
        M=3**n;out={}
        for (s,r),(count,C,w) in rows[-1].items():
            c=3*C+2**s;z=(3*r+2**s)%M
            assert z==c%M
            for a in range(1,K-s+1):
                key=(s+a,z);old=out.get(key)
                if old is None:out[key]=(count,c,w+(a,))
                elif c>old[1]:out[key]=(count+old[0],c,w+(a,))
                else:out[key]=(count+old[0],old[1],old[2])
        rows.append(out)
    return rows

def brute_bank(N,K):
    rows=[{(0,0):(1,0,())}]
    for n in range(1,N+1):
        d={}
        for A in range(n,K+1):
            for w in compositions(A,n):
                _,_,C=mark(w);key=(A,C%3**n)
                count,best,word=d.get(key,(0,-1,()))
                d[key]=(count+1,C,w) if C>best else (count+1,best,word)
        rows.append(d)
    return rows

def merge(w,bank,q):
    n,A,C=mark(w);count,D,v=bank[n][A,C%3**n]
    x,dx,y,dy=cc.lattice(w);x+=dx*q;y+=dy*q
    z,_,_=boundary(y,n,A,D)
    assert (x-z)*3**n==D-C and z<=x
    return dict(w=w,v=v,A=A,C=C,D=D,count=count,x=x,z=z,y=y,q=q)

def density(rows,K):
    results=[]
    for n,row in enumerate(rows[1:],1):
        occupied=Counter(A for A,r in row)
        counts=Counter()
        for (A,r),(m,C,v) in row.items():counts[A]+=m
        assert all(counts[A]==comb(A-1,n-1) for A in range(n,K+1))
        known=sum((F(m,2**A) for A,m in counts.items()),F())
        survivors=sum((F(c,2**A) for A,c in occupied.items()),F())
        excluded=known-survivors
        results.append(dict(n=n,cap=K,cells=len(row),covered=str(known),excluded=str(excluded),survivor_upper=str(1-excluded),surviving_in_cap=str(survivors),excluded_float=float(excluded),histories=sum(counts.values()),digest=hashlib.sha256(repr(sorted(row.items())).encode()).hexdigest()))
    return results

def aperture(w,x,R,D,m=3):
    n,A,C=mark(w);y=cc.itinerary(x,n)[1][-1];d=3**m
    if D%d:raise ValueError('unborn aperture')
    # Carry and terminal are independently encoded; no unknown input oracle.
    L=max(C,y,x,1);b=2**max(1,(2*L).bit_length());M=b*d
    recovered=[];masks=[]
    for z in (C,y):
        phase=cc.masked_report(R,z,d);r=int(phase*d)
        assert r==z%d
        z0=(z%b+b*((r-z%b)*pow(b,-1,d)%d))%M
        zz=cc.signed_decode(z0,M,L)
        assert zz==z and cc.masked_report(R,z+d,d)==phase and (z+d)%b!=z%b
        recovered.append(zz);masks.append(str(phase))
    c,v=recovered;z,ww,xs=boundary(v,n,A,c);assert z==x and ww==w
    Q,Y,Z,Fy,Fz=rc.bipolar(x,w)
    P=[2**sum(w[:i]) for i in range(n+1)]
    carry=[mark(w[:i])[2] for i in range(n+1)]
    q=F(1,3);s=F(1,2)
    records={}
    for key,seq in [('carry',carry),('precision',P),('state',xs),('Y',Y),('Z',Z),('Fy',Fy),('Fz',Fz),('Q',Q)]:
        out=cc.order(s,q,seq)
        assert cc.order(-s,q,out)==list(map(F,seq))
        records[key]=[str(a) for a in out]
    for i in range(n+1):
        assert cc.order(1,3,[0]+P[:-1])==carry
    return dict(x=x,y=y,word=w,A=A,C=C,L=L,moduli=(b,d),masks=masks,raw_states=xs,raw_marks=[mark(w[:i]) for i in range(n+1)],gamma=records,cut_seams=[rc.cut_seam(w,i) for i in range(n+1)],pole_rows=[vp.transport(v,4) for v in xs[:-1]])

def quotient_projection(seeds,n):
    # Uniform on initial finite support, exact conditional means on endpoint fibres.
    vals={x:F((x%19)-9,3) for x in seeds}
    parts=[defaultdict(list) for i in range(n+1)]
    for x in seeds:
        for i,y in enumerate(cc.itinerary(x,n)[1]):parts[i][y].append(x)
    energies=[];increments=[];prev=vals
    for i,p in enumerate(parts):
        means={x:sum((vals[z] for z in block),F())/len(block) for block in p.values() for x in block}
        E=sum(v*v for v in means.values())/len(seeds)
        delta=sum((prev[x]-means[x])**2 for x in seeds)/len(seeds)
        if energies:assert energies[-1]-E==delta
        energies.append(E);increments.append(delta);prev=means
    assert len(parts[0])==len(seeds)
    return dict(seeds=len(seeds),fibres=[len(p) for p in parts],energies=list(map(str,energies)),increments=list(map(str,increments)))

def run():
    B=16383;groups=Counter()
    for x in range(1,B+1,2):
        y,k=decompose(x);groups[y]+=1;assert x==compose(y,k)
    assert all(cutoff_count(B,y)==m for y,m in groups.items())
    assert max(groups.values())==cutoff_count(B,1)
    ncheck=0;mutations=0;horizon=0;ambiguous=0
    for n in range(1,6):
        for A in range(n,15):
            ws=list(compositions(A,n));tab=defaultdict(list)
            for w in ws:
                nw,aw,C=mark(w);x,_,y,_=cc.lattice(w)
                assert boundary(y,n,A,C)[0]==x;ncheck+=1
                try:boundary(y+2,n,A,C)
                except ValueError:mutations+=1
                else:raise AssertionError('endpoint mutation must reject')
                for b in range(1,A+1):
                    pr=prefix(C,n,A,b)
                    valid=tuple(w[:sum(sum(w[:i])<b for i in range(1,n))])
                    assert pr==valid
                    tab[b,C%2**b].append((w,pr));horizon+=1
            for (b,res),v in tab.items():
                assert len(set(pr for w,pr in v))==1
                assert multiplicity(n,A,b,v[0][1])==len(v)
                ambiguous+=len(v)>1
    # Two independent enumerators, including held-out larger cap.
    small=dp_bank(6,17);assert small==brute_bank(6,17)
    bank=dp_bank(9,32);results=density(bank,32);proofs=[];checked=0
    rng=random.Random(731019)
    for n in range(1,10):
        for _ in range(180):
            A=rng.randint(n,32);cuts=sorted(rng.sample(range(1,A),n-1));pts=[0]+cuts+[A]
            w=tuple(b-a for a,b in zip(pts,pts[1:]))
            for q in (0,1,2**70+19):
                cert=merge(w,bank,q);checked+=1
                if cert['z']<cert['x'] and len(proofs)<48:proofs.append(cert)
    witness=[merge((2,8),bank,q) for q in (0,1,2**70+19)]
    assert witness[0]['x']==113 and witness[0]['z']==85
    # Matched small fixed-word cohorts plus holdout uniform sources.
    _,R,D,_,lanes=list(cc.talisman_rows(100))[-1]
    masks=[]
    for x in (1,7,15,27,31,85,113,871,6171,837799,2**100+127):
        for n in (2,5,9):
            w,_=cc.itinerary(x,n);masks.append(aperture(w,x,R,D))
    return dict(rail_checks=(B+1)//2,cutoff=B,max_fibre=max(groups.values()),boundary_checks=ncheck,endpoint_mutations=mutations,horizon_checks=horizon,ambiguous_cells=ambiguous,brute_dp_cells=sum(map(len,small)),dp=density(bank,32),merge_checks=checked,witnesses=proofs,diagonal_alias=witness,quotient=quotient_projection(list(range(1,511,2)),12),talisman=dict(row=100,R=str(R),D=D,lanes=[str(a) for a in lanes]),masks=masks)

if __name__=='__main__':print(json.dumps(run(),separators=(',',':')))
