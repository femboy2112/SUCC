"""Exact finite native observer induction; no fitted digits, floats or physical units.

All report statistics use the uniform COMPLETE recurrent-clock period,
not a statistical assumption about the real BBP endpoint.
"""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import json

P = 17
MOD = P**2
HALF = MOD**2


def census(raw=True):
    """Two independent lane grammars; labels refer to X(n), before tick n+1."""
    q = MOD
    x = 0
    a, b = Counter(), Counter()
    # Raw original four poles, or their odd-denominator reduction.
    lanes = ((Q(4),8,7),(Q(-2),8,4),(Q(-1),8,3),(Q(-1),8,2)) if raw else (
             (Q(4),8,7),(Q(-1,2),2,1),(Q(-1),8,3),(Q(-1,2),4,1))
    mid = None
    for n in range(2*HALF):
        (b if n%2 else a)[x] += 1
        if n == HALF:
            mid = x
        f = 0
        for c,k,j in lanes:
            d = k*(n+1)-j
            if d % q == 0 and d % (q*P) != 0:
                f += c.numerator*pow(c.denominator*16*(d//q),-1,q)
        x = (16*x+f)%q
    return a,b,mid,x


def coarsen(c,mod):
    out=Counter()
    for k,v in c.items():
        out[k%mod]+=v
    return out


def geometry(a,b,prior=Q(1,2)):
    """Binary likelihood family: fixed conditional histograms; variable prior."""
    prior=Q(prior)
    if not 0<prior<1 or sum(a.values())!=sum(b.values()) or not sum(a.values()):
        raise ValueError("require positive prior and equal positive conditional populations")
    if any(v<0 for c in (a,b) for v in c.values()):
        raise ValueError("negative counts")
    total=sum(a.values())
    t=2*prior-1
    gp=1-t*t
    obs=post=tv=mean=Q(0)
    rows=[]
    for k in sorted(set(a)|set(b)):
        A,B=a.get(k,0),b.get(k,0)
        w=prior*Q(A,total)+(1-prior)*Q(B,total)
        if not w:
            continue
        z=(prior*Q(A,total)-(1-prior)*Q(B,total))/w
        h=1-z*z
        obs+=w*(z-t)**2
        post+=w*h
        mean+=w*z
        tv+=Q(abs(A-B),2*total)
        # Balanced-prior boost ratios; null boundary deliberately typed.
        row={"label":k,"even":A,"odd":B,"weight":w,"posterior_bias":z,
             "posterior_metric":h,"relative_rapidity_ratio":Q(A,B) if B else None}
        if A and B:
            row["cosh2"]=Q((A+B)**2,4*A*B)
            row["sinh2"]=Q((A-B)**2,4*A*B)
            row["cosh_sinh"]=Q(A*A-B*B,4*A*B)
            row["electric_over_magnetic"]=Q(A-B,A+B)
        else:
            row["boundary"]="null:+1" if A else "null:-1"
        rows.append(row)
    assert mean==t and obs+post==gp
    return {"m":obs,"posterior_mean_metric":post,"prior_metric":gp,
            "tv":tv,"rows":rows}


def mul(a,b):
    return [[sum((x*y for x,y in zip(row,col)),Q(0)) for col in zip(*b)] for row in a]


def trans(a):
    return list(map(list,zip(*a)))


def sub(a,b):
    return [[x-y for x,y in zip(ar,br)] for ar,br in zip(a,b)]


def commutator(m):
    """Exact matrix in nonorthonormal native basis (P s,(I-P)s)."""
    if not 0<m<1:
        return {"rank":0,"k2":Q(0)}
    p=[[Q(1),Q(0)],[Q(0),Q(0)]]
    q=[[m,1-m],[m,1-m]]
    c=sub(mul(p,q),mul(q,p))
    gram=[[m,Q(0)],[Q(0),1-m]]
    square=mul(c,c)
    k2=m*(1-m)
    assert square==[[-k2,Q(0)],[Q(0),-k2]]
    assert mul(trans(c),gram)==[[-x for x in row] for row in mul(gram,c)]
    assert mul(q,q)==q and mul(trans(q),gram)==mul(gram,q)
    return {"rank":2,"k2":k2,"matrix":c,"gram":gram}


def field_rows(stats):
    """Squared oriented field components in the declared auxiliary 1+2 lift."""
    if stats["prior_metric"]!=1:
        raise ValueError("field ratio identity requires the balanced chronological prior")
    k2=commutator(stats["m"])["k2"]
    out=[]
    for r in stats["rows"]:
        if "cosh2" not in r:  # null: no finite frame, never manufacture infinity*0
            continue
        A,B=r["even"],r["odd"]
        e2=k2*r["sinh2"]
        b2=k2*r["cosh2"]
        eb=k2*r["cosh_sinh"]
        z=r["electric_over_magnetic"]
        assert b2-e2==k2 and eb*eb==e2*b2 and z*z*b2==e2
        if k2:
            assert (1-z*z)*b2==k2
        out.append({"label":r["label"],"E2":e2,"B2":b2,"EB":eb,"ratio":z,
                    "boost_determinant":r["cosh2"]-r["sinh2"],"sign_E":(A>B)-(A<B)})
    return out


def matvec(a,v):
    return [sum((x*y for x,y in zip(row,v)),Q(0)) for row in a]


def boost_exact(lam):
    """Rational null eigenvalue examples; matrix acts on (time,axis1,axis2)."""
    lam=Q(lam)
    if lam<=0:
        raise ValueError("positive null eigenvalue required")
    c=(lam+1/lam)/2
    s=(lam-1/lam)/2
    return [[c,s,Q(0)],[s,c,Q(0)],[Q(0),Q(0),Q(1)]]


def field_congruence(lam):
    L=boost_exact(lam)
    eta=[[Q(1),Q(0),Q(0)],[Q(0),Q(-1),Q(0)],[Q(0),Q(0),Q(-1)]]
    F=[[Q(0),Q(0),Q(0)],[Q(0),Q(0),Q(1)],[Q(0),Q(-1),Q(0)]]
    M=mul(mul(L,F),trans(L))
    assert mul(mul(trans(L),eta),L)==eta
    assert M[0][2]**2-M[1][2]**2==-1
    return M


def direct_cell_projection(a,b):
    """Independent conditional-expectation action on every attained (X,s) cell."""
    N=2*sum(a.values())
    cells={(x,s):c for s,counts in ((1,a),(-1,b)) for x,c in counts.items() if c}
    signs={k:Q(k[1]) for k in cells}
    def ip(f,g):
        return sum((Q(c,N)*f[k]*g[k] for k,c in cells.items()),Q(0))
    def project(f,axis):
        num,den={},Counter()
        for k,c in cells.items():
            idx=k[axis]
            num[idx]=num.get(idx,Q(0))+c*f[k]
            den[idx]+=c
        return {k:num[k[axis]]/den[k[axis]] for k in cells}
    u=project(signs,0)
    v={k:signs[k]-u[k] for k in cells}
    m=ip(u,u)
    assert ip(u,v)==0 and ip(v,v)==1-m
    def C(f):
        pq=project(project(f,1),0)
        qp=project(project(f,0),1)
        return {k:pq[k]-qp[k] for k in cells}
    Cu,Cv=C(u),C(v)
    assert Cu=={k:-m*v[k] for k in cells}
    assert Cv=={k:(1-m)*u[k] for k in cells}
    assert ip(u,Cv)==m*(1-m)
    return {"cells":len(cells),"m":m,"oriented_pair":ip(u,Cv)}


def phase_extension_control(a,b):
    # Same native mark/clock cells, two synthetic complementary phase assignments.
    # Exact dyadic phase seam residual for EVERY possible even-to-odd chosen edge.
    even={k:Q(0) for k,c in a.items() if c}
    pass_odd={k:Q(1,16) for k,c in b.items() if c}
    fail_odd={k:Q(0) for k in pass_odd}
    def differences(odd):
        return sorted(set((y-x-Q(1,16))%1 for x in set(even.values()) for y in set(odd.values())))
    return {"pass_residuals":differences(pass_odd),"fail_residuals":differences(fail_odd),
            "unchanged_mark_m":geometry(a,b)["m"]}


def det(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]


def gm_adjoint(a,m):
    g=[[m,Q(0)],[Q(0),1-m]]
    gi=[[1/m,Q(0)],[Q(0),1/(1-m)]]
    return mul(mul(gi,trans(a)),g)


def filters(m,a,b):
    if not 0<m<1 or a<=0 or b<=0:
        raise ValueError("nondegenerate marked plane, positive filter strengths")
    P=[[Q(1),Q(0)],[Q(0),Q(0)]]
    R=[[m,1-m],[m,1-m]]
    def f(P,a):
        return [[(a-1/a)*P[i][j]+Q(i==j)/a for j in range(2)] for i in range(2)]
    return f(P,a),f(R,b)


def sum_mat(a,b):
    return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]


def spin_geometry(m,a,b):
    a,b=Q(a),Q(b)
    A,B=filters(m,a,b)
    # X represents a positive form in the inherited (u,v) Gram basis.
    X=[[Q(3),1-m],[m,Q(2)]]
    def congr(T,X):
        return mul(mul(T,X),gm_adjoint(T,m))
    Y=congr(mul(A,B),X)
    Z=congr(mul(B,A),X)
    assert gm_adjoint(X,m)==X and det(X)>0
    assert gm_adjoint(Y,m)==Y and gm_adjoint(Z,m)==Z
    assert det(A)==det(B)==1 and det(X)==det(Y)==det(Z)
    C=commutator(m)["matrix"]
    expected=[[(a-1/a)*(b-1/b)*x for x in r] for r in C]
    assert sub(mul(A,B),mul(B,A))==expected
    # Explicit infinitesimal double-congruence commutator equals 4[C,X].
    P=[[Q(1),Q(0)],[Q(0),Q(0)]]
    R=[[m,1-m],[m,1-m]]
    I=[[Q(1),Q(0)],[Q(0),Q(1)]]
    def gen(P): return sub([[2*x for x in row] for row in P],I)
    S,T=gen(P),gen(R)
    def D(S,X): return sum_mat(mul(S,X),mul(X,gm_adjoint(S,m)))
    d=sub(D(S,D(T,X)),D(T,D(S,X)))
    rot=[[4*x for x in r] for r in sub(mul(C,X),mul(X,C))]
    assert d==rot and any(x for r in d for x in r)
    return {"a":a,"b":b,"determinant":det(X),"order_AB":Y,"order_BA":Z,
            "order_differs":Y!=Z,"infinitesimal_rotation":d,
            "isotropic_rotation":sub(mul(C,I),mul(I,C))}


def receipt():
    a,b,mid,end=census(True)
    alt=census(False)
    assert (a,b,mid,end)==alt
    assert pow(16,HALF,MOD)==MOD-1 and mid==68 and end==0
    assert sum(a.values())==sum(b.values())==HALF
    low=geometry(coarsen(a,P),coarsen(b,P))
    high=geometry(a,b)
    m=high["m"]
    assert low["m"]==0 and high["tv"]==Q(170,HALF)
    assert high["tv"]**2 < m < high["tv"] and 0<m<1
    fields=field_rows(high)
    c=commutator(m)
    assert len(fields)==MOD
    assert sum(r["weight"]*f["ratio"] for r,f in zip(high["rows"],fields))==0
    assert sum(r["weight"]*abs(f["ratio"]) for r,f in zip(high["rows"],fields))==high["tv"]
    assert sum(r["weight"]*f["ratio"]**2 for r,f in zip(high["rows"],fields))==m
    # Fresh unequal priors, null and fully informative controls.
    priors={str(p):{k:v for k,v in geometry(a,b,p).items() if k!="rows"}
            for p in (Q(1,13),Q(2,7),Q(9,11),Q(17,19))}
    controls={"null":geometry({0:5},{1:5}),"independent":geometry({0:2,1:3},{0:2,1:3}),
              "partial":geometry({0:4,1:1},{0:1,1:4}),
              "rational_boost":field_congruence(Q(7,3))}
    return {"period":2*HALF,"half_return":mid,"return":end,"identical_lane_censuses":True,
            "coarse_histogram":dict(coarsen(a,P)),"coarse_m":low["m"],"m":m,
            "posterior_metric":high["posterior_mean_metric"],"tv":high["tv"],
            "commutator":c,"nonzero_rapidity_cells":[r for r in high["rows"] if r["even"]!=r["odd"]],
            "nonzero_field_cells":[r for r in fields if r["ratio"]],"other_priors":priors,
            "controls":controls, "native_spin_geometry":spin_geometry(m,Q(5,3),Q(7,4)),
            "direct_cell_projection":direct_cell_projection(a,b), "phase_extension_control":phase_extension_control(a,b)}


def stringify(x):
    if isinstance(x,Q):
        return str(x)
    if isinstance(x,dict):
        return {k:stringify(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):
        return [stringify(v) for v in x]
    return x


if __name__=="__main__":
    print(json.dumps(stringify(receipt()),indent=2,sort_keys=True))
