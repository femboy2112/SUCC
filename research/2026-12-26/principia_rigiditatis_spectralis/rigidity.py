"""Carry-preserving quotient and actual primary/Gamma/Talisman bridge.

Exact rational arithmetic or inherited outward character boxes. No claim of
admissible altered BBP inputs or an autonomous physical Hamiltonian.
"""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import importlib.util

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sp=importlib.util.spec_from_file_location("rs_interaction",HERE.parent/"principia_interactionis_spectralis/interaction.py")
I=importlib.util.module_from_spec(sp);sp.loader.exec_module(I)
B,Q=I.B,I.Q
# Walsh basis in the declared increasing native lane order (1,4,5,6).
W=((1,1,1,1),(1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1))
KMIN,KMAX=F(469,512),F(597,512)
DMIN,DMAX=F(32,597),F(480,469)
QLANES=((2,F(4)),(3,F(2)),(4,F(2)),(7,F(-1,2)))

def sub(a,b):return [x-y for x,y in zip(a,b)]
def zeros(n):return [F()]*n
def norm2(a):return sum((x*x for x in a),F())
def energy(H,x):return I.dot(x,I.mv(H,x))

def split(chart,x):
    """4(t+1) exact normalized birth weights; 3 Walsh contrasts per age + origin."""
    t=chart["t"];d=chart["denominators"]
    if len(x)!=len(d):raise ValueError("coefficient shape")
    y=[F(c,D) for c,D in zip(x,d)]
    w=[I.mv(W,y[4*j:4*j+4]) for j in range(t+1)]
    a=[r[0] for r in w];local=[r[1:] for r in w]
    g=[(u-v)/(B-1) for u,v in zip(a,a[1:])];mean=sum(a,F())/(t+1)
    assert g==I.mv(chart["force"],x)
    visible=sum((v-mean)**2 for v in a)/4
    hidden=(sum((norm2(r) for r in local),F())+F(t+1)*mean**2)/4
    assert norm2(y)==hidden+visible
    return dict(normalized=y,walsh=w,aggregate=a,local=local,origin=a[0],
                mean=mean,g=g,quotient_norm2=visible,hidden_norm2=hidden)

def join(chart,g,origin,local):
    t=chart["t"]
    if len(g)!=t or len(local)!=t+1 or any(len(v)!=3 for v in local):
        raise ValueError("full complementary tape required")
    a=[F(origin)]
    for v in g:a.append(a[-1]-(B-1)*v)
    y=[]
    for s,r in zip(a,local):y.extend(z/4 for z in I.mv(I.tr(W),[s]+list(r)))
    return [v*d for v,d in zip(y,chart["denominators"])]

def quotient_section(chart,g):
    """Minimum-norm representative in normalized birth metric, not raw x norm."""
    a=F(sum((chart["t"]-j)*v for j,v in enumerate(g))*(B-1),chart["t"]+1)
    return join(chart,g,a,[zeros(3) for _ in range(chart["t"]+1)])

def visible_maps(t):
    if t<1:raise ValueError("positive window")
    # g = B v_j - v_{j+1}; v_0=0, v=(v_1,...,v_t).
    Fv=[[F(B*(i==j-1)-(i==j)) for i in range(t)] for j in range(t)]
    Vg=I.inverse(Fv)
    # endpoint-relative angle y_j=v_t-v_j, j=0,...,t-1.
    Y=[[F((i==t-1)-(i==j-1)) for i in range(t)] for j in range(t)]
    Yi=I.inverse(Y)
    # z_k=(dP_{J+k}-dP_J)/(B-1), k=0,...,t+1.
    Z=[[F(i+1<k) for i in range(t)] for k in range(t+2)]
    assert [sub(b,a) for a,b in zip(Z,Z[1:])]==[zeros(t)]+I.eye(t)
    return dict(Fv=Fv,Vg=Vg,Y=Y,Yi=Yi,Z=Z)

def quotient_receiver(chart,R):
    t=chart["t"];maps=visible_maps(t)
    p=R["row"]["p"];op=p[1:-1];anchor=p[0]+p[-1]
    C=[[R["C"][i+1][j+1] for j in range(t)] for i in range(t)]
    Ci=[[F(i==j,op[i])+1/anchor for j in range(t)] for i in range(t)]
    assert I.mm(C,Ci)==I.eye(t)
    a=[r["slope"]/R["row"]["tilt"][j+1] for j,r in enumerate(R["chamber"][:-1])]
    assert all(DMIN<=abs(v)<=DMAX for v in a)
    L=[[v*x for x in row] for v,row in zip(a,maps["Y"])]
    Li=I.mm(maps["Yi"],[[F(i==j,a[i]) for j in range(t)] for i in range(t)])
    Hv=I.congruence(C,L);Hvi=I.mm(Li,I.mm(Ci,I.tr(Li)))
    assert I.mm(Hv,Hvi)==I.eye(t)
    X=chart["V"][1:];assert I.congruence(Hv,X)==R["H"]
    # Exact probability tangent inverse with both anchor slots carried.
    # h_i = dp_i/p_i - sum_anchor(dp)/p_anchor.
    return dict(maps=maps,p=p,observed_p=op,anchor=anchor,C=C,Ci=Ci,
                slope_over_tilt=a,L=L,Li=Li,Hv=Hv,Hvi=Hvi,
                lower_age=(1-Q)**R["shape"]*KMIN/KMAX*DMIN**2,
                upper_v=2*DMAX**2)

def invert_tangent(q,dp):
    if len(dp)!=len(q["p"]) or sum(dp)!=0:raise ValueError("probability tangent")
    if dp[0]/q["p"][0]!=dp[-1]/q["p"][-1]:
        raise ValueError("inconsistent frozen anchors")
    common=(dp[0]+dp[-1])/q["anchor"]
    h=[v/p-common for v,p in zip(dp[1:-1],q["observed_p"])]
    return I.mv(q["Li"],h)

def invert_row(chart,R,new):
    """Exact finite same-cell inverse via odds against the cemetery."""
    p=new["p"];prior=R["row"]["prior"];r=R["row"];t=chart["t"]
    if len(p)!=len(prior) or min(p)<=0 or sum(p)!=1:raise ValueError("row")
    k=[p[j+1]*prior[0]/(p[0]*prior[j+1]) for j in range(t+1)]
    if k[-1]!=r["tilt"][-1]:raise ValueError("self anchor mismatch")
    y=[]
    for j,c in enumerate(R["chamber"][:-1]):
        dy=(k[j]-r["tilt"][j+1])/c["slope"]
        actual=c["raw_angle"]+dy
        if not F(c["cell"],B)<actual<F(c["cell"]+1,B):
            raise ValueError("leaves declared chamber")
        y.append(dy)
    return I.mv(visible_maps(t)["Yi"],y)

def normalized_gamma(chart,x,s,q=Q):
    """Gamma on normalized birth weights, with explicit initial-sum boundary."""
    z=split(chart,x);t=chart["t"];M=I.gamma_matrix(s,q,t+1)
    w=I.mm(M,z["walsh"])
    g_temporal=I.mv(I.gamma_matrix(s,q,t),z["g"])
    coeff=I.G.coefficients(s,t+1)
    boundary=[-F(z["origin"],B-1)*coeff[j+1]*q**(j+1) for j in range(t)]
    g=[v+b for v,b in zip(g_temporal,boundary)]
    a=[v[0] for v in w];assert g==[(u-v)/(B-1) for u,v in zip(a,a[1:])]
    out=join(chart,g,a[0],[r[1:] for r in w])
    return dict(output=out,g=g,boundary=boundary,walsh=w,origin=a[0],incoming=z)

def raw_gamma(chart,x,s,q=Q):
    """Original coefficient Gamma: every denominator ratio mixes Walsh channels."""
    z=split(chart,x);t=chart["t"];d=chart["denominators"]
    coeff=I.G.coefficients(s,t+1);out=[zeros(4) for _ in range(t+1)];tape=[]
    for j in range(t+1):
        for l in range(j+1):
            ratios=[F(d[4*l+k],d[4*j+k]) for k in range(4)]
            M=[[sum(F(W[u][k]*W[v][k],4)*ratios[k] for k in range(4))
                for v in range(4)] for u in range(4)]
            w=coeff[j-l]*q**(j-l)
            f=[w*x for x in I.mv(M,z["walsh"][l])]
            out[j]=[a+b for a,b in zip(out[j],f)]
            tape.append(dict(source=l,target=j,ratios=ratios,mixer=M,weight=w,output=f))
    a=[r[0] for r in out];g=[(u-v)/(B-1) for u,v in zip(a,a[1:])]
    result=join(chart,g,a[0],[r[1:] for r in out])
    assert result==I.mv(I.lane_gamma(s,q,chart["labels"]),x)
    return dict(output=result,g=g,walsh=out,tape=tape)

def q_lane_tape(n):
    """Q force n+1; overlap offset 4 is the opposite native signed P tap."""
    out=[]
    for a,c in QLANES:
        d=8*n+a
        # preserve coefficient numerator and full denominator even for half tap
        mark=I.E.CRT.crt_fraction(c.numerator,c.denominator*d)
        out.append(dict(n=n,offset=a,denominator=d,coefficient=c,force=c/d,CRT=mark))
    return out

@lru_cache(None)
def bridge(J,t,h,s):
    """Actual P/Q carrier, including the extra vertex at J+t+1."""
    if J<1 or t<1 or not h:raise ValueError("positive clock/aperture/harmonic")
    chart=I.source_chart(J,t);R=I.receiver(chart,s);U=quotient_receiver(chart,R)
    end=J+t+1;twin=I.E.twin_enrichment(end,min(8,end));v=twin["vertices"];vertices=v[J:end+1]
    assert len(vertices)==t+2
    qmarks=[]
    for j,n in enumerate(range(J,J+t+1)):
        va=vertices[j];vb=vertices[j+1]
        a=I.dot([F(1,d) for d in chart["denominators"][4*j:4*j+4]],chart["coefficients"][4*j:4*j+4])
        assert vb["P"]-B*va["P"]==a
        assert chart["history"]["v"][j]==va["P"]+a/(B-1)==(vb["P"]-va["P"])/(B-1)
        qm=q_lane_tape(n);assert sum(r["force"] for r in qm)==vb["Q"]-B*va["Q"]
        assert qm[2]["force"]==-F(chart["coefficients"][4*j+1],chart["denominators"][4*j+1])
        qmarks.append(qm)
    graph=I.phase_graph(vertices,h)
    return dict(chart=chart,receiver=R,quotient=U,twin=twin,vertices=vertices,q_lane_marks=qmarks,graph=graph)

def bridge_variation(chart,x):
    """Fixed upper-raw anchor, primary seed co-varies by -a0/(B-1)."""
    z=split(chart,x);t=chart["t"];a=z["aggregate"]
    v=[F()]+I.mv(chart["V"][1:],x)
    P=[-a[0]/(B-1)]
    for u in a:P.append(B*P[-1]+u)
    assert [p+u/(B-1) for p,u in zip(P,a)]==v
    assert [(b-a)/(B-1) for a,b in zip(P,P[1:])]==v
    amp=[(p-P[0])/(B-1) for p in P]
    assert amp==I.mv(visible_maps(t)["Z"],v[1:])
    return dict(split=z,v=v,primary=P,primary_anchor=P[0],amplitude=amp)

def bounds(J,h):
    """Uniform-in-width exact constants; J>=1 and late positive cosine."""
    if J<1 or not h:raise ValueError("scope")
    c=1-F(8*h*h,(8*J+1)**2)
    if c<=0:raise ValueError("late phase aperture required")
    R1=Q/(1-Q)**2;R2=Q*(1+Q)/(1-Q)**3
    err=F(h*h,4)*(2*(F(1,J**3)+F(1,2*J**2))*R1+(F(1,J**4)+F(1,3*J**3))*R2)
    return dict(cos_lower=c,kinetic_upper=2*R1,potential_error=err,
                talisman_lower=2*Q*c,talisman_upper=2*R1+err,
                coupled_lower=2*Q*c,coupled_upper=2*R1+err+2*DMAX**2,
                g_lower=2*Q*c/(B+1)**2)

def kinetic(amplitudes):
    return 2*sum((Q**(j-i)/F(j-i)*(u-v)**2
                   for i,u in enumerate(amplitudes) for j,v in enumerate(amplitudes[i+1:],i+1)),F())

def verify_null_bounds(vertices):
    for i,a in enumerate(vertices):
        assert abs(a["delta"])<=F(1,8*a["n"]+1)
        for b in vertices[i+1:]:
            gap=F(1,8*a["n"]+1)-F(1,8*b["n"]+1)
            assert abs(b["delta"]-a["delta"])<=gap
    return True

def coupled_probe(b,x):
    J=b["chart"]["J"];h=b["graph"]["h"];w=bridge_variation(b["chart"],x)
    v=w["v"][1:];a=w["amplitude"];nv=norm2(v);const=bounds(J,h)
    verify_null_bounds(b["vertices"])
    A=[(u,F()) for u in a]
    g=I.graph_box(b["graph"],A);e,edge=I.edge_box(b["graph"],b["twin"]["vertices"][1:],A)
    assert I.IO.overlaps(g,e)
    # Enclosures only need intersect exact theorem intervals, not fit within
    # them; near-zero interval overestimation is not a failed inequality.
    lo=max(g[0],e[0]);hi=min(g[1],e[1])
    f=energy(b["quotient"]["Hv"],v);flat=kinetic(a)
    assert lo<=const["talisman_upper"]*nv and hi>=const["talisman_lower"]*nv
    assert lo<=flat+const["potential_error"]*nv and hi>=flat-const["potential_error"]*nv
    age=I.dot(b["receiver"]["row"]["prior"][1:-1],[y*y for y in I.mv(b["quotient"]["maps"]["Y"],v)])
    assert b["quotient"]["lower_age"]*age<=f<=const["coupled_upper"]*nv
    assert f<=b["quotient"]["upper_v"]*nv
    return dict(variation=w,norm2=nv,Fisher=f,graph_interval=g,raw_edge_interval=e,
                edge_checks=edge,flat=flat,constant=const,age_norm2=age,
                coupled_interval=(lo+f,hi+f))

def pullback_channels(b):
    Z=b["quotient"]["maps"]["Z"];J=b["chart"]["J"];t=b["chart"]["t"]
    d=list(range(J+1,J+t+1));out=[]
    for row in I.graph_moment_channels(b["graph"]):
        T=I.congruence(row["matrix"],Z);M=I.moments(d,T,1)
        assert I.recover(d,M,1)==T
        out.append(dict(turn=row["turn"],matrix=T,moments=M))
    return out

def integral_tape(chart,x):
    """Clear denominators once; actual normalized lattice sits in a sublattice."""
    from math import lcm
    D=lcm(*chart["denominators"])
    y=[F(v*D,d) for v,d in zip(x,chart["denominators"])]
    if any(z.denominator!=1 for z in y):raise ValueError("integral cleared birth chart")
    u=[int(v) for v in y];t=chart["t"];a=[];local=[];walsh=[]
    for j in range(t+1):
        r=u[4*j:4*j+4];a.append(sum(r));local.append(r[:3]);walsh.append(I.mv(W,r))
    grad=[b-c for b,c in zip(a,a[1:])]
    return dict(scale=D,origin=a[0],differences=grad,local=local,walsh=walsh,
                normalized_integer=u,denominator_marks=chart["denominators"])

def integral_join(chart,tape):
    t=chart["t"];a=tape["origin"];U=[]
    if len(tape["local"])!=t+1 or len(tape["differences"])!=t:raise ValueError("missing integral carry")
    for j,r in enumerate(tape["local"]):
        if len(r)!=3:raise ValueError("three local coordinates required")
        U.extend([*r,a-sum(r)])
        if j<t:a-=tape["differences"][j]
    out=[F(v*d,tape["scale"]) for v,d in zip(U,chart["denominators"])]
    return out

def walsh_integral_inverse(w):
    if len(w)!=4 or any(F(x).denominator!=1 for x in w):raise ValueError("integer Walsh")
    y=I.mv(I.tr(W),w)
    if any(F(x,4).denominator!=1 for x in y):raise ValueError("mod-4 Walsh carry mismatch")
    return [int(x/4) if isinstance(x,F) else x//4 for x in y]

def quotient_transport(t,s,q=Q):
    z=visible_maps(t)
    G=I.gamma_matrix(s,q,t);U=I.gamma_matrix(-s,q,t)
    T=I.gamma_matrix(s,q,t+2)
    assert I.mm(G,U)==I.eye(t)
    assert I.mm(z["Fv"],G)==I.mm(G,z["Fv"])
    assert I.mm(z["Z"],G)==I.mm(T,z["Z"])
    return dict(shape=F(s),G=G,inverse=U,integrated=T,
                maps=z)

def coupled_channels(b):
    """Shared quotient address chart: Talisman character channels plus Fisher."""
    J,t=b["chart"]["J"],b["chart"]["t"];d=list(range(J+1,J+t+1))
    rows=pullback_channels(b);seen=False
    for row in rows:
        if not row["turn"]:
            H=I.add(row["matrix"],b["quotient"]["Hv"]);seen=True
            row.update(matrix=H,moments=I.moments(d,H,1))
    if not seen:
        H=b["quotient"]["Hv"];rows.append(dict(turn=F(),matrix=H,moments=I.moments(d,H,1)))
    for row in rows:assert I.recover(d,row["moments"],1)==row["matrix"]
    return rows

def coupled_channel_box(rows,v):
    IO=I.IO
    z=IO.I.sum_boxes([IO.D.scale(IO.I.unit(r["turn"]),energy(r["matrix"],v)) for r in rows])
    assert z[2]<=0<=z[3]
    return F(z[0],IO.D.S),F(z[1],IO.D.S)

def universal_bounds():
    # For J>=|h|>=1. The strict lower is relaxed to a closed constant.
    r1=Q/(1-Q)**2;r2=Q*(1+Q)/(1-Q)**3
    upper=2*r1+(3*r1+F(4,3)*r2)/4+2*DMAX**2
    return dict(v_lower=F(7,64),v_upper=upper,g_lower=F(7,64*(B+1)**2))
