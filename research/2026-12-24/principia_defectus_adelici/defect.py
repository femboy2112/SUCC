"""Exact cross-place compensation on the chronological BBP/Gamma diagonal."""
from fractions import Fraction as F
from collections import Counter, defaultdict
from functools import lru_cache
from math import ceil, floor, gcd, lcm, prod, isqrt
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("defect_ra",HERE.parent/"principia_reciprocitatis_adelicae/reciprocity.py")
RA=importlib.util.module_from_spec(sp);sp.loader.exec_module(RA)
DS,DG,V,C,B=RA.DS,RA.DG,RA.V,RA.V.C,RA.B

def collatz(x,t):
    if type(x) is not int or type(t) is not int or t<0:raise ValueError("integer/length")
    y=x;w=[];c=0;s=0
    for j in range(t):
        e=y%2;w.append(e);y=(3**e*y+e)//2
        c=3**e*c+e*2**j;s+=e
    assert 2**t*y==3**s*x+c
    return dict(x=x,y=y,word=w,s=s,C=c,t=t)

def parity_cylinder(w):
    c=s=0
    for j,e in enumerate(w):
        if e not in (0,1):raise ValueError("bit")
        c=3**e*c+e*2**j;s+=e
    q=2**len(w);z=-c*pow(3**s,-1,q)%q
    assert collatz(z,len(w))["word"]==list(w)
    return z,s,c

def terminal_inverse(w,y,m):
    if type(y) is not int or type(m) is not int or m<1:raise ValueError("integer/precision")
    z,s,c=parity_cylinder(w);t=len(w);q=3**s
    n=2**t*y-c
    if n%q:raise ValueError("wrong terminal cylinder")
    return RA.crt(z,2**t,(n//q)%3**m,3**m)

def gamma_collatz(J,r,t,m):
    if J<0 or min(r,t,m)<1:raise ValueError("history/precision")
    v=V.upper_raw(J);u=V.upper_raw(J+r)
    lanes=[dict(J=j,force=DG.S.gamma_force(j),lanes=DG.S.gamma_lanes(j)) for j in range(J,J+r)]
    g=sum((B**(J+r-1-z["J"])*z["force"] for z in lanes),F())
    assert u==B**r*v-g
    D=lcm(v.denominator,u.denominator,*(z["force"].denominator for z in lanes))
    assert D%2
    cleared=(D*v,D*u,D*g)
    assert all(z.denominator==1 for z in cleared)
    X,Y,K=map(int,cleared)
    assert Y==B**r*X-K
    a,b=collatz(X,t),collatz(Y,t)
    assert parity_cylinder(b["word"])[0]==Y%2**t
    assert Y%2**min(t,4*r)==-K%2**min(t,4*r)
    assert terminal_inverse(b["word"],b["y"],m)==Y%(2**t*3**m)
    defect=B**r*(3**b["s"]-3**a["s"])*X-3**b["s"]*K+b["C"]-B**r*a["C"]
    assert defect==2**t*(b["y"]-B**r*a["y"])
    # Same parity word and forced ternary prefix, different next trit.
    alt=collatz(Y+2**t,t)
    assert alt["word"]==b["word"] and alt["y"]-b["y"]==3**b["s"]
    assert terminal_inverse(alt["word"],alt["y"],m)!=terminal_inverse(b["word"],b["y"],m)
    return dict(J=J,r=r,D=D,X=X,Y=Y,K=K,lanes=lanes,initial=a,terminal=b,defect=defect,control=alt)

@lru_cache(None)
def first_j(J,s,k):
    m=B**k-1
    # Critical's own exact threshold; avoid recomputing the partial sum
    # for every binary-search comparison.
    delta=V.S.D.source_tail_budget(J)/B**J
    lo,hi=1,max(J+1,2)
    while m*B**(s+hi)*delta<1:hi*=2
    while lo<hi:
        mid=(lo+hi)//2
        if m*B**(s+mid)*delta<1:lo=mid+1
        else:hi=mid
    q=m*B**(s+lo)
    nxt=V.S.D.source_tail_budget(J+1)/B**(J+1)
    assert q*delta>=1>q*nxt
    return lo

def possible(a,lo,hi,start,width):
    l,u=sorted((a*lo,a*hi))
    return ceil(l-start-width)<=floor(u-start)

def shell(X,s,k,d,r,h):
    if X<8 or min(d,r,k)<1 or s<0 or not h:raise ValueError("shell domain")
    w=X//8;jhi=X+w-1;m=B**k-1
    js={J:first_j(J,s,k) for J in range(X,jhi+r+2)}
    # A single exact source enclosure, no independent selection of endpoints.
    cut=jhi+r+2*((max(js.values()).bit_length()+3)//4)+8
    A,delta=C.aperture(cut)
    packet=DG.prime_packet(X,w-1+r)
    rows=[];blocks=[];excluded=[];last=None
    forces={j:dict(force=DG.S.gamma_force(j),lanes=DG.S.gamma_lanes(j)) for j in range(X,jhi+r)}
    for J in range(X,jhi+1):
        j,jp=js[J],js[J+r];i=J-s-d
        if i<0 or i>=j or i+r>=jp:
            excluded.append(dict(J=J,j=j,next_j=jp,i=i,reason="immature"));last=None;continue
        q=m*(B**(s+j)-B**(s+i));qp=m*(B**(s+jp)-B**(s+i+r))
        u,v=V.upper(J),V.upper(J+r)
        motion=-sum((forces[t]["force"]/B**(t+1) for t in range(J,J+r)),F())
        assert v-u==motion
        ref=h*(qp*v-q*u);a=h*(qp-q)
        assert ref==h*((qp-q)*u+qp*motion)
        box=sorted((a*A-ref,a*(A+delta)-ref))
        row=dict(J=J,j=j,next_j=jp,i=i,q=q,q_next=qp,ref=ref,coef=a,source_correction=box,
                 dyadic=DG.project_primary(ref,2),ternary=DG.project_primary(ref,3),
                 duplicate_rows=list(range(j+1,js[J+1])))
        rows.append(row)
        if jp-j!=r:
            excluded.append(dict(J=J,reason="lag crosses plateau",row=row));last=None;continue
        off=j-J
        if last is None or last!=off:blocks.append(dict(offset=off,rows=[]))
        blocks[-1]["rows"].append(row);last=off
    return dict(X=X,s=s,k=k,d=d,r=r,h=h,cut=cut,source_interval=[A,A+delta],
                rows=rows,blocks=blocks,excluded=excluded,packet=packet,forces=forces)

def measure(bank,block,n2,n3,D):
    if min(n2,n3,D)<1:raise ValueError("precisions/list size")
    Q=2**n2*3**(n3+1);rows=block["rows"];L=len(rows);X=bank["X"]
    start=-F(1,X);width=F(2,X);lo,hi=bank["source_interval"]
    eps=max(abs(x) for row in rows for x in row["source_correction"])
    wide=min(F(1),width+2*eps);left=start-eps
    selected=[possible(z["coef"],lo,hi,start,width) for z in rows]
    K=sum(selected);fibers=defaultdict(list);labels={}
    for j,z in enumerate(rows):
        a=RA.mixed_address(z["J"],n2,n3)
        assert 4*z["J"]>=n2+3+RA.val(a["r"],2)
        label=(a["c"],a["dyadic"],a["ternary"])
        assert RA.mixed_inverse(*label,n2,n3)==z["J"]%Q
        fibers[label].append(j);labels[j]=label
    s,k,d,r,h=[bank[z] for z in ("s","k","d","r","h")]
    C0=h*(B**k-1)*(B**r-1)*(B**(block["offset"]+s+d)-1)
    data=[];lost=[];W=S=miss=coll=cap=primary_peak=F(0);maxres=1
    for pmark in bank["packet"]:
        p=pmark["p"];rho=pmark["residue"]
        ds=DS.order(p);order=ds//gcd(ds,Q);weight=p.bit_length()-1
        marks=[]
        for z in rows:
            primary=C0*rho*pow(B,z["J"]-d,p)%p
            assert DG.project_primary(z["ref"],p)==F(primary,p)
            v=(z["ref"]-F(primary,p))%1
            # Do not omit the exact two local primaries from the complement.
            other=(v-z["dyadic"]-z["ternary"])%1
            assert (F(primary,p)+z["dyadic"]+z["ternary"]+other-z["ref"])%1==0
            marks.append(dict(primary=primary,complement=v,other=other,bin=floor(p*v)))
        row=dict(p=p,order=ds,reduced_order=order,weight=weight,marks=marks)
        if C0%p==0:
            lost.append(row);continue
        nr=min(p,ceil(p*wide)+2);maxres=max(maxres,nr)
        W+=weight;S+=F(weight,order)
        outside=0;listed_cap=0;cnum=F();peak=0
        for label,ix in fibers.items():
            bins=Counter(marks[i]["bin"] for i in ix)
            top=sorted(bins,key=lambda z:(-bins[z],z))[:D]
            outside+=len(ix)-sum(bins[z] for z in top)
            countcap=ceil(F(len(ix),order))
            peak+=max(Counter(marks[i]["primary"] for i in ix).values())
            assert max(Counter(marks[i]["primary"] for i in ix).values())<=countcap
            listed_cap+=D*nr*countcap
            selected_ix=[i for i in ix if selected[i]]
            if selected_ix:
                ct=Counter(marks[i]["primary"] for i in selected_ix)
                cnum+=F(sum(v*v for v in ct.values()),len(selected_ix))
                pairs=defaultdict(set)
                for i in selected_ix:
                    assert (rows[i]["ref"]-left)%1<=wide
                    pairs[marks[i]["bin"]].add(marks[i]["primary"])
                assert all(len(v)<=nr for v in pairs.values())
        assert K<=outside+listed_cap
        miss+=weight*outside;cap+=weight*listed_cap;primary_peak+=weight*peak
        if K:
            assert cnum<=F(L,order)+len(fibers)
            coll+=weight*cnum/K
        row.update(outside=outside,listed_cap=listed_cap,selected_collision=cnum/K if K else None,arc_residues=nr)
        data.append(row)
    sweep=DS.sweep([z["coef"] for z in rows],lo,hi,start,width)
    assert sweep["max_count"]<=K
    result=dict(Q=Q,labels=list(fibers),L=L,possible=K,possible_rows=selected,sweep=sweep,
                epsilon=eps,arc_width=wide,C=C0,lost=lost,surviving=data,W=W)
    if not W:return dict(**result,status="empty surviving packet")
    P=prod(z["p"] for z in lost);assert C0%P==0
    T=max(1,isqrt(int(W)//(4*Q)))
    order_bound=min(W,4*Q*T+W/T)
    assert S<=order_bound
    # source-independent order bound plus actual list and contact-subset bounds
    tau=miss/(W*L);simple=min(F(1),tau+D*maxres*(S/W+F(len(fibers),L)))
    exact=min(F(1),(miss+cap)/(W*L))
    assert F(K,L)<=exact<=simple
    collision=min(F(1),F(L,K)*(S/W+F(len(fibers),L))) if K else None
    if K:assert coll/W<=collision
    assert primary_peak/(W*L)<=min(F(1),S/W+F(len(fibers),L))
    return dict(**result,status="certified",lost_product=P,order_sum=S,order_bound=order_bound,
                tau=tau,exact_contact_cap=exact,contact_cap=simple,collision=coll/W if K else None,
                collision_cap=collision,max_arc_residues=maxres,
                one_mark_peak=primary_peak/(W*L),one_mark_cap=min(F(1),S/W+F(len(fibers),L)))
