"""Exact finite interaction calculus on the marked ES carrier.

All native inputs use unchanged pinned source modules. Rational arithmetic,
or exact rational turns with the inherited outward character evaluator.
"""
from fractions import Fraction as F
from math import floor, factorial
from pathlib import Path
from functools import lru_cache
import importlib.util

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
def donor(name,path):
    sp=importlib.util.spec_from_file_location(name,ROOT/path)
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
E=donor("is_emission","research/2026-12-26/principia_emissionis_spectralis/emission.py")
A=donor("is_attention","research/2026-12-25/principia_attentionis_causalis/attention.py")
C=donor("is_connection","research/2026-12-25/principia_connexionis_observatorum/connection.py")
G=A.G
IO=C.IO
B=E.B
Q=E.Q

def dot(a,b):
    if len(a)!=len(b):raise ValueError("shape")
    return sum((x*y for x,y in zip(a,b)),F())
def tr(a):return [list(x) for x in zip(*a)]
def mm(a,b):return [[dot(r,c) for c in tr(b)] for r in a]
def mv(a,b):return [dot(r,b) for r in a]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def add(a,b):return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def scale(a,s):return [[s*x for x in r] for r in a]
def rank(a):
    a=[list(map(F,r)) for r in a];i=0
    for j in range(len(a[0])):
        k=next((k for k in range(i,len(a)) if a[k][j]),None)
        if k is None:continue
        a[i],a[k]=a[k],a[i];v=a[i][j];a[i]=[x/v for x in a[i]]
        for k in range(i+1,len(a)):
            v=a[k][j];a[k]=[x-v*y for x,y in zip(a[k],a[i])]
        i+=1
        if i==len(a):break
    return i
def inverse(a):return tr([list(E.solve(a,c)) for c in eye(len(a))])

def covariance(p):
    if not p or sum(p)!=1 or min(p)<=0:raise ValueError("positive normalized row including cemetery")
    return [[(p[i] if i==j else F())-p[i]*p[j] for j in range(len(p))] for i in range(len(p))]

def source_chart(J,t):
    """Actual Gamma force is a two-pole difference, not the Duck force.

    J..J+t includes the final future-side pole needed by gamma_force(J+t-1).
    Retain the native initial value separately. Coordinates are coefficient
    interventions at the explicit denominator addresses, not random histories.
    """
    if J<0 or t<1:raise ValueError("window")
    labels=[(n,a,8*n+a,c) for n in range(J,J+t+1) for a,c in E.LANES]
    coeff=[F(c) for _,_,_,c in labels]
    d=[z[2] for z in labels]
    force=[[F((n==J+j)-(n==J+j+1),(B-1)*D)
            for n,a,D,c in labels] for j in range(t)]
    V=[[F()]*len(d)]
    for row in force:V.append([B*x-y for x,y in zip(V[-1],row)])
    history=G.source_history(J,t,F(1,2))
    seed=history["v"][0]
    assert mv(force,coeff)==history["g"]
    assert [B**j*seed+x for j,x in enumerate(mv(V,coeff))]==history["v"]
    # Preserve local Gamma lane signs and final adjacent pole marks explicitly.
    for j,lanes in enumerate(history["lanes"]):
        for k,lane in enumerate(lanes):
            a,c=E.LANES[k]
            assert lane["offset"]+1==a and lane["weight"]==c
            assert lane["force"]==c*(force[j][4*j+k]+force[j][4*(j+1)+k])
    records=[E.lane_record(n,a,J+t+1) for n,a,_,_ in labels]
    return dict(J=J,t=t,labels=labels,denominators=d,coefficients=coeff,
                force=force,V=V,seed=seed,history=history,marks=records,
                seed_raw=A.SOURCE.lifted_orbit(0))

def source_values(chart,coeff,seed=None):
    seed=chart["seed"] if seed is None else F(seed)
    return [B**j*seed+x for j,x in enumerate(mv(chart["V"],coeff))]

def receiver(chart,s):
    """The actual normalized compatibility receiver's source Fisher pullback.

    Angle has piecewise-affine Green kernel. Native self-endpoint is constant
    even at a seam. Other seams are rejected rather than differentiating them.
    """
    t=chart["t"];v=chart["history"]["v"];V=chart["V"];r=A.row(v,t,s)
    delta=[v[t]-x for x in v];p=r["p"];C0=covariance(p)
    chamber=[];raw=[[F()]*len(V[0])];L=[raw[0][:]]
    for j,x in enumerate(delta):
        D=[a-b for a,b in zip(V[t],V[j])]
        cell=floor(B*x);dist=min(x-F(cell,B),F(cell+1,B)-x)
        if not dist and any(D):raise ValueError("moving Green seam")
        slope=F(2*(cell%B)+1,B)-1
        if not any(D):slope=F()
        k=r["tilt"][j+1];a=[slope*y for y in D]
        raw.append(a);L.append([y/k for y in a])
        chamber.append(dict(j=j,raw_angle=x,cell=cell,margin=dist,slope=slope,difference=D))
    H=mm(tr(L),mm(C0,L));dP=mm(C0,L);mu=mv(tr(L),p)
    # log Z Hessian within affine cell, unlike Fisher H.
    curvature=[[-x*y for y in mu] for x in mu]
    assert rank(H)==rank(L)==t
    return dict(shape=s,row=r,C=C0,raw_derivative=raw,L=L,H=H,dP=dP,
                logZ_hessian=curvature,mean_log_derivative=mu,chamber=chamber)

def exact_step(chart,R,direction,eps):
    """Independent nonlinear row evaluated on genuinely perturbed raw values."""
    eps=F(eps);coeff=[a+eps*b for a,b in zip(chart["coefficients"],direction)]
    for cell in R["chamber"]:
        dx=eps*dot(cell["difference"],direction)
        if dx and abs(dx)>=cell["margin"]:raise ValueError("leaves Green chamber")
    p=R["row"]["p"];new=A.row(source_values(chart,coeff),chart["t"],R["shape"])
    h=mv(R["L"],direction)
    expected=A.secant(p,h,eps)
    assert new["p"]==expected
    assert [b-a for a,b in zip(p,new["p"])]==[eps*x/(1+eps*dot(p,h)) for x in mv(R["dP"],direction)]
    return new

def gamma_matrix(s,q,n):
    if n<1:raise ValueError("aperture")
    c=G.coefficients(s,n)
    return [[c[i-j]*q**(i-j) if i>=j else F() for j in range(n)] for i in range(n)]

def lane_gamma(s,q,labels):
    n=len(labels)
    return [[G.coefficients(s,k-l+1)[-1]*q**(k-l) if k>=l and a==b else F()
             for l,b,_,_ in labels] for k,a,_,_ in labels]

def congruence(H,T):return mm(tr(T),mm(H,T))
def comm(A0,H):return [[(a-b)*x for b,x in zip(A0,r)] for a,r in zip(A0,H)]
def bands(d,H):
    return [(k,[[x if a-b==k else F() for b,x in zip(d,r)] for a,r in zip(d,H)])
            for k in sorted({a-b for a in d for b in d})]

def resolvent(d,H,z,w):
    return dot([F(1,z+a) for a in d],mv(H,[F(1,w+a) for a in d]))

def moments(d,H,first=0):
    V=[[F(a)**k for a in d] for k in range(first,first+len(d))]
    return mm(V,mm(H,tr(V)))
def recover(d,M,first=0):
    if len(set(d))!=len(d) or any(a==0 for a in d):raise ValueError("explicit mark needed for repeated/zero address")
    V=[[F(a)**k for a in d] for k in range(first,first+len(d))]
    W=inverse(V);return mm(W,mm(M,tr(W)))

def lag_gamma(s,q,H,which):
    """Finite nilpotent age shifts: two independent axes OR one shared age."""
    n=len(H);T=gamma_matrix(s,q,n)
    if which=="left":return mm(T,H)
    if which=="right":return mm(H,tr(T))
    if which=="common":
        c=G.coefficients(s,n)
        return [[sum((c[k]*q**k*H[i-k][j-k] for k in range(min(i,j)+1)),F())
                 for j in range(n)] for i in range(n)]
    raise ValueError("axis")

def phase_graph(vertices,h,q=Q):
    """Common midpoint receiver of BOTH actual P,Q rails, all finite edges.

    Matrix entries are exact sums of Laurent characters (coefficient, turn),
    unreduced turns retained. Evaluation intervals are a separate readout, not
    equality in a free group ring. Clock n is not a BBP denominator.
    """
    if len(vertices)<2 or not h or not 0<q<1:raise ValueError("aperture")
    n=len(vertices);M=[[[] for _ in range(n)] for _ in range(n)];edges=[]
    for i,a in enumerate(vertices):
        assert a["mid"]==(a["P"]+a["Q"])/2 and a["delta"]==a["P"]-a["Q"]
        for j,b in enumerate(vertices[i+1:],i+1):
            lag=b["n"]-a["n"]
            if lag<=0:raise ValueError("ordered clocks")
            w=q**lag/lag
            t=h*(b["delta"]-a["delta"])/2
            for k in (i,j):M[k][k].append((2*w,F()))
            M[i][j].extend([(-w,t),(-w,-t)])
            M[j][i].extend([(-w,-t),(-w,t)])
            edges.append(dict(i=i,j=j,clock=(a["n"],b["n"]),weight=w,turn=t,
                              P=h*(b["P"]-a["P"]),Q=h*(b["Q"]-a["Q"]),
                              midpoint=h*(b["mid"]-a["mid"]),
                              holonomy=2*t,integer_winding=floor(2*t)))
    gap=any(e["holonomy"].denominator!=1 for e in edges)
    return dict(h=h,q=q,labels=[v["n"] for v in vertices],M=M,edges=edges,
                positive_definite=gap,vertices=vertices)

def graph_box(graph,amplitudes):
    """Quadratic form by the matrix, independently enclosed vs direct edges."""
    I,D=IO.I,IO.D
    H=graph["M"];boxes=[]
    for i,r in enumerate(H):
        for j,terms in enumerate(r):
            a,b=amplitudes[i],amplitudes[j]
            f=I.mul(IO.cbox((a[0],-a[1])),IO.cbox(b))
            for c,t in terms:boxes.append(D.scale(I.mul(f,I.unit(t)),c))
    z=I.sum_boxes(boxes)
    assert z[2]<=0<=z[3]
    return F(z[0],D.S),F(z[1],D.S)

def edge_box(graph,bank,amplitudes):
    direct=(F(),F());checks=[]
    for e in graph["edges"]:
        i,j=e["i"],e["j"];a,b=e["clock"]
        r=IO.source_edge(bank,a,b,graph["h"],amplitudes[i],amplitudes[j])
        direct=IO.pair_add(direct,tuple(e["weight"]*x for x in r["direct"]))
        checks.append(r)
    return direct,checks

def paired_receiver(H):
    """J-compatible realification of a REAL symmetric interaction matrix."""
    Z=scale(H,0)
    return [a+b for a,b in zip(H,Z)]+[a+b for a,b in zip(Z,H)]
def Jmatrix(n):
    I=eye(n);Z=scale(I,0)
    return [a+b for a,b in zip(Z,scale(I,-1))]+[a+b for a,b in zip(I,Z)]
def cayley(H,tau):
    """Declared auxiliary finite unitary step, not physical chronology."""
    D=mm(Jmatrix(len(H)),paired_receiver(H))
    I=eye(len(D));T=scale(D,F(tau,2))
    return mm(inverse(add(I,scale(T,-1))),add(I,T))

@lru_cache(None)
def actual_graph(end,start,h):
    """Full twin marks retained; graph uses actual parent source vertices."""
    if not 1<=start<end:raise ValueError("window")
    twin=E.twin_enrichment(end,min(8,end))
    v=twin["vertices"]
    graph=phase_graph(v[start:],h)
    w=[(F((-1)**i,i+1),F(i,2*i+3)) for i in range(end-start+1)]
    a=graph_box(graph,w);b,edges=edge_box(graph,v[1:],w)
    assert IO.overlaps(a,b)
    return dict(twin=twin,graph=graph,amplitudes=w,matrix_interval=a,edge_interval=b,edge_checks=edges)

def common_path_emission(v,start,d,h,s,affine=False,initial=F()):
    """Ordered log-Gamma path generating law, with every inherited path.

    Transfer a positive jump r on either rail with weight q^r/(2r).
    Semidirect affine transport is retained rather than localized to phase.
    """
    paths=C.path_bank(v,start,d,h,F(s),affine,initial)
    coefficient=G.coefficients(s,d+1)[d]*Q**d
    raw=[]
    for p in paths:
        w=Q**d*F(s)**len(p["length"])/factorial(len(p["length"]))
        for r in p["length"]:w/=2*r
        assert w==coefficient*p["weight"]
        raw.append((p["turns"],w))
    totals={}
    for turn,w in raw:totals[turn]=totals.get(turn,F())+w
    assert sorted((k,v/coefficient) for k,v in totals.items())==C.dynamic_bridge(v,start,d,h,s,affine,initial)
    assert sum(totals.values())==coefficient
    return dict(start=start,lag=d,h=h,shape=F(s),affine=affine,initial=initial,
                coefficient=coefficient,paths=paths,raw_weights=raw,emission=sorted(totals.items()))

def signed_character_receiver(p,u,v,conjugate=False):
    """Native shared-age off-diagonal receiver as an exact character tape.

    u and v are the two observed payloads. The cemetery carries mass but
    contributes no payload. Keep all ordered terms, including cancellations.
    """
    if len(u)!=len(v) or len(p)!=len(u)+1:raise ValueError("marks")
    C0=covariance(p)
    terms=[(C0[i+1][j+1],(-a if conjugate else a)+b,i,j)
           for i,a in enumerate(u) for j,b in enumerate(v)]
    D=A.D;I=A.I
    z=I.sum_boxes([D.scale(I.unit(t),c) for c,t,_,_ in terms])
    if not conjugate:
        expected=A.phasor_cross(p,u,v)["intersection"]
        D.intersect(z,expected)
    else:expected=None
    return dict(p=p,C=C0,primary=u,complement=v,conjugate=conjugate,
                terms=terms,interval=z,parent_interval=expected)

@lru_cache(None)
def selected_receiver(params,s):
    # Use the actual selected Talisman/prime-complement cell, not synthetic phases.
    cell=A.cell(params,s)
    records=[]
    for j,r in enumerate(cell["rows"]):
        p=r["row"]["p"];u=cell["primary"][:j+1];v=cell["complement"][:j+1]
        records.append(dict(row=j,ordinary=signed_character_receiver(p,u,v),
                            hermitian=signed_character_receiver(p,u,v,True)))
    return dict(cell=cell,records=records)

def cayley_pair(d,H,t,u):
    """Exact Gaussian-rational Hermitian two-sided J*0 germ."""
    add,mul,scale=E.gauss_add,E.gauss_mul,E.gauss_scale
    result=(F(),F())
    a=[E.cayley_zero(k,t) for k in d];b=[E.cayley_zero(k,u) for k in d]
    for i,r in enumerate(H):
        for j,c in enumerate(r):
            result=add(result,scale(mul((a[i][0],-a[i][1]),b[j]),c))
    return result

def mixed_jet(d,H,k,l):
    if min(k,l)<1:return (F(),F())
    z=sum((a**k*x*b**l for a,r in zip(d,H) for b,x in zip(d,r)),F())
    phase=((1,0),(0,1),(-1,0),(0,-1))[(l-k)%4]
    return E.gauss_scale(phase,4*factorial(k)*factorial(l)*z)

def gamma_log(q,n):
    return [[q**(i-j)/(i-j) if i>j else F() for j in range(n)] for i in range(n)]

def exponential_nilpotent(L,s):
    n=len(L);R=eye(n);P=eye(n)
    for k in range(1,n):
        P=mm(P,L);R=add(R,scale(P,F(s)**k/factorial(k)))
    return R

def rational_gap(graph):
    """Certified rational spectral gap on the finite common midpoint chart.

    For any nontrivial holonomy x, 2w(1-|cos(pi*x)|)
    >= w sin(pi*x)^2 >= 4w dist(x,Z)^2.
    One mismatched edge anchors the remaining complete-graph vertices.
    """
    n=len(graph["labels"]);weights={}
    for e in graph["edges"]:
        i,j=e["i"],e["j"];weights[i,j]=weights[j,i]=e["weight"]
    candidates=[]
    for e in graph["edges"]:
        x=e["holonomy"]%1;d=min(x,1-x)
        if not d:continue
        lam=4*e["weight"]*d*d
        for i in (e["i"],e["j"]):
            inv=F(2*n-1)/lam+2*sum((1/weights[i,k] for k in range(n) if k!=i),F())
            candidates.append(dict(anchor=i,edge=e["clock"],distance=d,local=lam,lower=1/inv))
    return dict(lower=max((x["lower"] for x in candidates),default=F()),candidates=candidates)

def graph_moment_channels(graph):
    """Two-axis inverse works on exact unwrapped character coefficients too.

    Keep original ordered edge and character tape; equal-turn coefficients in
    this auxiliary channel may aggregate, and character evaluation can alias.
    """
    d=graph["labels"];n=len(d);channels={}
    for i,row in enumerate(graph["M"]):
        for j,terms in enumerate(row):
            for c,t in terms:
                if t not in channels:channels[t]=scale(eye(n),0)
                channels[t][i][j]+=c
    out=[]
    for t,H in sorted(channels.items()):
        M=moments(d,H,1)
        assert recover(d,M,1)==H
        out.append(dict(turn=t,matrix=H,moments=M))
    return out
