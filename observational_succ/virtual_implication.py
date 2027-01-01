"""IV: exact fixed-carrier commutator coupling of marked virtual complements.

All maps are counterfactual finite coefficient sections of authentic BBP,
not alternate actual causal histories or physical entanglement.
"""
from fractions import Fraction as F
from itertools import combinations
from math import prod
from observational_succ.virtual_termini import (
    SOURCE, OFFSETS, coefficients, moments, force, exact, vecadd, vecsub,
    solve_completion, origin_prefix, marked_rail, residual_bound, residual_echo)
from observational_succ.cucc import Context, CouplingSheet
from observational_succ.talisman_riemann_zappa import (
    frame_current, horizon_atlas, first_split, shell_weight)
from observational_succ.talisman_origin_rigidity import raw_word
from observational_succ.talisman_transcendence import conductor_tower
from observational_succ.talisman_chronological import verify_tower

PARENT="5640604fb84809861f0f5277914678681ac5b620"
ZERO=(F(0),)*4
I=tuple(tuple(F(i==j) for j in range(4)) for i in range(4))


def dot(a,b):
    return sum((x*y for x,y in zip(a,b)),F(0))


def mv(A,x):
    return tuple(dot(row,x) for row in A)


def mm(A,B):
    return tuple(tuple(dot(row,col) for col in zip(*B)) for row in A)


def sub(A,B):
    return tuple(vecsub(a,b) for a,b in zip(A,B))


def add(A,B):
    return tuple(vecadd(a,b) for a,b in zip(A,B))


def transpose(A):
    return tuple(zip(*A))


def combo(columns,c):
    return tuple(dot(row,c) for row in zip(*columns)) if columns else ZERO


def reduce_rows(rows,n):
    A=[list(map(exact,row)) for row in rows]
    if not all(len(row)==n for row in A):raise ValueError("matrix width")
    piv=[]
    for i in range(n):
        j=len(piv)
        k=next((k for k in range(j,len(A)) if A[k][i]),None)
        if k is None:continue
        A[j],A[k]=A[k],A[j]
        p=A[j][i];A[j]=[x/p for x in A[j]]
        for k in range(len(A)):
            if k!=j and A[k][i]:
                c=A[k][i];A[k]=[x-c*y for x,y in zip(A[k],A[j])]
        piv.append(i)
    return tuple(map(tuple,A)),tuple(piv)


def rank(rows,n):
    return len(reduce_rows(rows,n)[1])


def nullspace(rows,n):
    A,p=reduce_rows(rows,n);out=[]
    for j in range(n):
        if j in p:continue
        v=[F(0)]*n;v[j]=F(1)
        for i,k in enumerate(p):v[k]=-A[i][j]
        out.append(tuple(v))
    return tuple(out)


def moment_rows(q):
    return tuple(tuple(F(s**j) for s in OFFSETS) for j in range(q))


def chart(hidden,pivots):
    """Canonical hard mask with explicit Vandermonde pivot choice.

    Lagrange K column on a dropped free slot is its residual moment
    interpolant. Independent elimination verifies every column.
    """
    h=tuple(sorted(hidden));p=tuple(sorted(pivots));q=len(p)
    if (len(set(h))!=len(h) or len(set(p))!=q or not set(p)<=set(h)
            or any(type(i) is not int or i not in range(4) for i in h+p)):
        raise ValueError("hidden/pivot slots")
    free=tuple(i for i in h if i not in p)
    columns=[]
    for j in range(4):
        k=list(ZERO)
        if j in free:
            k[j]=F(1)
            for t in p:
                k[t]=-prod(F(OFFSETS[j]-OFFSETS[u],OFFSETS[t]-OFFSETS[u])
                           for u in p if u!=t)
        columns.append(tuple(k))
    K=transpose(columns);P=sub(I,K)
    for j,e in enumerate(I):
        independent=solve_completion({t:(F(0) if t in free else e[t])
                                      for t in range(4) if t not in p},moments(e,q))
        assert mv(P,e)==independent["particular"]
    assert mm(P,P)==P and mm(K,K)==K and mm(P,K)==mm(K,P)==tuple((ZERO,)*4)
    assert all(not any(moments(col,q)) for col in columns)
    return dict(hidden=h,pivots=p,free=free,q=q,P=P,K=K)


def all_charts(q):
    if type(q) is not int or not 0<=q<=4:raise ValueError("moment rank")
    return tuple(chart(h,p) for hsize in range(q,5) for h in combinations(range(4),hsize)
                 for p in combinations(h,q))


def joint_blind_image(C, reports, domain):
    """Basis E=im(C|domain) intersect ker(reports), with explicit preimages."""
    image=tuple(mv(C,v) for v in domain)
    if not image:return dict(basis=(),lifts=(),image_basis=(),image_lifts=())
    _,piv=reduce_rows(transpose(image),len(image))
    basis=tuple(image[i] for i in piv);lifts=tuple(domain[i] for i in piv)
    if not basis:return dict(basis=(),lifts=(),image_basis=(),image_lifts=())
    rows=tuple(tuple(dot(row,b) for b in basis) for row in reports)
    ns=nullspace(rows,len(basis))
    E=tuple(combo(basis,z) for z in ns);pre=tuple(combo(lifts,z) for z in ns)
    assert all(mv(C,x)==y and not any(mv(reports,y)) for x,y in zip(pre,E))
    return dict(basis=E,lifts=pre,image_basis=basis,image_lifts=lifts)


def contact_basis(E,bank):
    """Greedy exact contact basis; entire bank must separate E."""
    E=tuple(coefficients(e) for e in E);bank=tuple(bank);d=len(E)
    if (len(set(bank))!=len(bank) or any(type(n) is not int or n<1 for n in bank)
            or rank(transpose(E),d)!=d):
        raise ValueError("distinct paid clocks and independent image basis required")
    chosen=[];rows=[];journal=[]
    for n in bank:
        row=tuple(force(e,n) for e in E)
        new=rank(rows+[row],d)
        if new>len(rows):rows.append(row);chosen.append(n)
        journal.append((n,row,new))
    if len(rows)!=d:raise ValueError("contact bank does not separate declared image")
    # A concrete ambiguity under the proper prefix of chosen contacts.
    miss=nullspace(rows[:-1],d) if d else ()
    return dict(bank=bank,chosen=tuple(chosen),rows=tuple(rows),journal=tuple(journal),
                missed_coordinates=miss,missed_outputs=tuple(combo(E,z) for z in miss))


def interaction(A,B):
    """Ordered composition AB means A after B; source marked, not reset."""
    if A!=chart(A["hidden"],A["pivots"]) or B!=chart(B["hidden"],B["pivots"]):
        raise ValueError("unauthenticated chart")
    if A["q"]!=B["q"]:raise ValueError("common boundary moment family required")
    q=A["q"];P,Q=A["P"],B["P"];K,L=A["K"],B["K"]
    AB,BA=mm(P,Q),mm(Q,P);KL,LK=mm(K,L),mm(L,K)
    C=sub(AB,BA)
    assert C==sub(KL,LK)
    D=sub(P,Q);S=sub(add(P,Q),I);C2=mm(C,C);D2=mm(D,D)
    assert mm(D,S)==C and mm(S,D)==sub(BA,AB)
    assert C2==sub(mm(D2,D2),D2)
    assert mm(C2,P)==mm(P,C2) and mm(C2,Q)==mm(Q,C2)
    assert mm(P,C)==mm(mm(P,Q),K)
    assert mm(Q,C)==sub(tuple((ZERO,)*4),mm(mm(Q,P),L))
    assert not any(any(moments(v,q)) for v in transpose(C))
    cap=tuple(sorted(set(A["hidden"])&set(B["hidden"])))
    cup=tuple(sorted(set(A["hidden"])|set(B["hidden"])))
    pivcup=tuple(sorted(set(A["pivots"])|set(B["pivots"])))
    pivcap=tuple(sorted(set(A["pivots"])&set(B["pivots"])))
    joint_support=tuple(i for i in pivcup if i in cap)
    upper=max(0,len(pivcup)-q)
    joint_upper=max(0,len(joint_support)-q)
    assert rank(C,4)<=upper
    if A["hidden"]==B["hidden"]:
        assert rank(C,4)==upper and C2==(ZERO,)*4
    assert all(all(c[i]==0 for i in range(4) if i not in pivcup) for c in transpose(C))
    J=P+Q;N=nullspace(J,4);V=nullspace(moment_rows(q),4)
    assert len(N)==max(0,len(cap)-q)
    assert all(not any(mv(C,n)) and all(n[i]==0 for i in range(4) if i not in cap) for n in N)
    assert all(all(c[i]==0 for i in range(4) if i not in cup) for c in transpose(C))
    full=joint_blind_image(C,J,I);fixed=joint_blind_image(C,J,V)
    assert len(full["basis"])<=joint_upper and len(fixed["basis"])<=joint_upper
    assert all(all(c[i]==0 for i in range(4) if i not in joint_support) for c in full["basis"])
    bank=(2,7,19,43)[:joint_upper]
    contacts=contact_basis(fixed["basis"],bank)
    ambiguity=tuple(combo(fixed["lifts"],v) for v in contacts["missed_coordinates"])
    assert all(mv(C,x)==y for x,y in zip(ambiguity,contacts["missed_outputs"]))
    x=SOURCE;pa,pb=mv(P,x),mv(Q,x);ab,ba=mv(AB,x),mv(BA,x);c=mv(C,x)
    ka,kb=mv(K,x),mv(L,x);kab,kba=mv(KL,x),mv(LK,x)
    rab=(kb,mv(K,pb));rba=(ka,mv(L,pa))
    assert c==vecsub(ab,ba)==vecsub(kab,kba)
    assert vecadd(ab,vecadd(*rab))==x==vecadd(ba,vecadd(*rba))
    assert vecsub(vecadd(*rba),vecadd(*rab))==c
    assert c==vecsub(mv(P,pb),mv(Q,pa))
    seen=mv(J,c)
    # Exact source identification of a commutator is a distinct question
    # from visibility of its output under the two re-applied reports.
    return dict(A=A,B=B,AB=AB,BA=BA,KL=KL,LK=LK,C=C,C2=C2,
                cap=cap,cup=cup,pivcup=pivcup,pivcap=pivcap,joint_support=joint_support,
                rank_upper=upper,joint_upper=joint_upper,N=N,V=V,full=full,fixed=fixed,contacts=contacts,
                ambiguity_lifts=ambiguity,pa=pa,pb=pb,ab=ab,ba=ba,c=c,ka=ka,kb=kb,
                kab=kab,kba=kba,route_ab_drop=rab,route_ba_drop=rba,seen=seen,
                operator_rank=rank(C,4),fixed_rank=len(fixed["image_basis"]),
                jointly_blind_output=bool(any(c) and not any(seen)),
                directional=(any(any(row) for row in KL),any(any(row) for row in LK)),
                first_moment=residual_bound(c)["q"])


def order_atlas(A,B,start,N,M,cell,lag=0):
    """Fixed source, two destructive routes plus complete restoration, RZ."""
    if type(start) is not int or start<1 or type(N) is not int or N<1:
        raise ValueError("marked clock window")
    if type(M) is not int or M<16 or type(cell) is not int or cell<1 or N%cell:
        raise ValueError("native cell or aperture")
    z=interaction(A,B);end=start+N-1
    T=conductor_tower(end);verify_tower(T)
    states={"source":SOURCE,"A":z["pa"],"B":z["pb"],"AB":z["ab"],"BA":z["ba"],
            "C":z["c"],"KA":z["ka"],"KB":z["kb"],
            "KAKB":z["kab"],"KBKA":z["kba"],
            "ABdrop2":z["route_ab_drop"][1],"BAdrop2":z["route_ba_drop"][1]}
    prefixes={k:origin_prefix(v,end) for k,v in states.items()}
    rails={k:marked_rail(v,start-1,N) for k,v in states.items()}
    rows=[];stages=("source","B","AB","A","BA","C")
    labels={k:[] for k in stages}
    for n in range(start,end+1):
        v={k:p["gamma"][n-1] for k,p in prefixes.items()}
        w={k:int(M*x//1) for k,x in v.items()}
        r={k:M*x-w[k] for k,x in v.items()}
        true=raw_word(n,T[n].D,T[n].scaled,M)
        assert w["source"]==true.quotient and v["source"]==F(T[n].scaled,T[n].D)
        assert v["AB"]-v["BA"]==v["C"]
        assert v["KAKB"]-v["KBKA"]==v["C"]
        seam=int((r["BA"]+r["C"])//1)
        assert seam in (0,1) and w["AB"]-w["BA"]==w["C"]+seam
        paid={}
        for route,drop2,drop1 in (("AB","ABdrop2","KB"),("BA","BAdrop2","KA")):
            assert v[route]+v[drop2]+v[drop1]==v["source"]
            carry=int((r[route]+r[drop2]+r[drop1])//1)
            assert 0<=carry<=2 and w[route]+w[drop2]+w[drop1]+carry==w["source"]
            paid[route]=(drop2,drop1,carry)
        for k in stages:labels[k].append(w[k]%M)
        rows.append(dict(clock=n,values=v,words=w,remainders=r,order_seam=seam,
                         restoration=paid,native=true))
    atlases={k:horizon_atlas(labels[k],cell,M,lag,start=start) for k in stages}
    pairs=tuple((n,m) for n,m,c in atlases["source"].pairs)
    depth=atlases["source"].depth
    # The signed difference of two paths is a closed endpoint identity
    # only after the route-comparison edge is included.
    edges=(("source","B"),("B","AB"),("source","A"),("A","BA"),("BA","AB"))
    currents={}
    for a,b in edges:
        for j in range(depth+1):
            d=lambda k:{n:labels[k][n-start]%2**j for n in range(start,end+1)}
            currents[a,b,j]=frame_current(d(a),d(b),pairs)
    pairrows=[]
    for i,(n,m) in enumerate(pairs):
        gap={k:rows[m-start]["words"][k]-rows[n-start]["words"][k] for k in stages}
        dseam=rows[m-start]["order_seam"]-rows[n-start]["order_seam"]
        assert gap["AB"]-gap["BA"]==gap["C"]+dseam
        cuts={k:first_split(labels[k][n-start],labels[k][m-start],depth) for k in stages}
        shells={k:tuple(shell_weight(c,j,depth) for j in range(1,depth+1)) for k,c in cuts.items()}
        assert all(shells[k][j-1]==2**j*int(gap[k]%2**j==0)-2**(j-1)*int(gap[k]%2**(j-1)==0)
                   for k in stages for j in range(1,depth+1))
        diff=tuple(tuple(2**j*currents[a,b,j][i][-1]-
                         2**(j-1)*currents[a,b,j-1][i][-1] for j in range(1,depth+1))
                   for a,b in edges)
        assert all(d==vecsub(shells[b],shells[a]) for d,(a,b) in zip(diff,edges))
        assert vecsub(vecadd(diff[0],diff[1]),vecadd(diff[2],diff[3]))==diff[4]
        pairrows.append(dict(pair=(n,m),gap=gap,delta_seam=dseam,cuts=cuts,shells=shells,
                             edge_diff=diff,order=diff[-1],
                             current=tuple(tuple(currents[a,b,j][i] for j in range(depth+1))
                                           for a,b in edges)))
    norm=F(2,N*cell)
    net=tuple(norm*sum(x["order"][j] for x in pairrows) for j in range(depth))
    variation=tuple(norm*sum(abs(x["order"][j]) for x in pairrows) for j in range(depth))
    assert net==vecsub(atlases["AB"].signed,atlases["BA"].signed)
    sheet=CouplingSheet(Context("BBP fixed origin",PARENT,str((A["hidden"],A["pivots"],B["hidden"],B["pivots"],M))),
                        tuple((r["clock"],r["words"]["BA"]%M,
                               (r["words"]["C"],r["order_seam"])) for r in rows))
    assert all((s+f[0]+f[1])%M==rows[n-start]["words"]["AB"]%M for n,s,f in sheet.rows)
    return dict(interaction=z,start=start,N=N,M=M,cell=cell,lag=lag,states=states,prefixes=prefixes,
                tower=T,rails=rails,rows=tuple(rows),atlases=atlases,pairs=tuple(pairrows),
                edges=edges,net=net,variation=variation,sheet=sheet)
