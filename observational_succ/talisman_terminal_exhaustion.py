"""Exact terminal coverage cones, transfer carries and certified growth.

No forward trajectory is required to generate the inverse catalogue.
Residue branching proposals are verified by integer arithmetic only.
"""
from fractions import Fraction as F
from math import comb
from itertools import combinations
from observational_succ.talisman_terminal_borwein import address
from observational_succ.talisman_causal_machine import gamma_word,cylinder

def predecessor_ladder(y,limit):
    if type(y) is not int or y<1 or y%2!=1:raise ValueError("positive odd target")
    if y%3==0:return
    a=2 if y%3==1 else 1
    x=(2**a*y-1)//3
    while x<=limit:
        if x!=1:yield x,a
        x=4*x+1;a+=2

def primitive(z):
    if z==0:return None
    b=d=0
    while z%2==0:z//=2;b+=1
    while z%3==0:z//=3;d+=1
    return (b,d,z)

def root():
    return dict(x=1,y=None,a=None,n=0,A=0,P=1,H=1,C=0,word=(),
                mark=address((55,1,0)))

def prepend(parent,x,a):
    y=parent["x"]
    assert 3*x+1==2**a*y and x>1 and x%2==1
    P=2**a*parent["P"];H=3*parent["H"];C=parent["H"]+2**a*parent["C"]
    assert P==H*x+C
    n=parent["n"]+1;A=parent["A"]+a;w=(a,)+parent["word"]
    # Exact inverse weighted source = (P/H)*terminal − C/H
    assert F(P,H)-F(C,H)==x
    rails=tuple(primitive(z) for z in (x-1,x+1,y-1,y+1))
    ell=max(s[2] for s in rails if s is not None)
    return dict(x=x,y=y,a=a,n=n,A=A,P=P,H=H,C=C,word=w,
                mark=address((55,x,n)),parent=parent["mark"],
                inverse_weight=F(2**a,3)*y-F(1,3),
                rails=rails,pair_max=ell,Y=F(1,ell))

def roof(X,j):
    return (3**j*(X+1))//2**j-1

def coverage_cone(X,N,max_nodes=200000,naive=False):
    """Exact inverse cone if complete; naive option is deliberate mutant."""
    if type(X) is not int or X<1 or type(N) is not int or N<0 or max_nodes<1:
        raise ValueError("positive aperture and node cap, nonnegative clock")
    levels=[(root(),)];seen={1};complete=True
    for d in range(1,N+1):
        bound=X if naive else roof(X,N-d)
        next_level=[]
        for u in levels[-1]:
            for x,a in predecessor_ladder(u["x"],bound):
                if len(seen)>=max_nodes:
                    complete=False;break
                assert x not in seen
                seen.add(x);next_level.append(prepend(u,x,a))
            if not complete:break
        levels.append(tuple(next_level))
        if not complete:break
    cover=tuple(sorted(x for x in seen if x<=X))
    missing=tuple(x for x in range(1,X+1,2) if x not in seen)
    total=((X+1)//2)**2;weight=sum(cover)
    assert total==weight+sum(missing)
    return dict(X=X,N=N,complete=complete,naive=naive,roofs=tuple(roof(X,j) for j in range(N+1)),
                levels=tuple(levels),covered=cover,not_yet_certified=missing,
                exact_defect=missing if complete and not naive else None,
                total_weight=total,covered_weight=weight,uncovered_or_unresolved_weight=total-weight)

def exponent_words(n,L,max_nodes=200000):
    """Enumerate first-hit words at exact depth n subject to total A<=L."""
    if n<0 or L<0 or max_nodes<1:raise ValueError("nonnegative depth/budget")
    work=[root()];live={1}
    for d in range(1,n+1):
        out=[]
        for u in work:
            y=u["x"]
            if y%3==0:continue
            for a in range(1,L-u["A"]+1):
                num=2**a*y-1
                if num%3:continue
                x=num//3
                if x==1 or (d<n and x%3==0):continue
                if x in live:raise AssertionError("first-hit duplicate")
                live.add(x)
                if len(live)>max_nodes:raise ValueError("enumeration cap")
                out.append(prepend(u,x,a))
        work=out
    return tuple(work)

def count_envelope(n,L):
    if n<0 or L<0:raise ValueError("nonnegative depth/budget")
    if n==0:return (1,1)
    def stars(K):return comb(K+n,n) if K>=0 else 0
    factor=3*2**(n-1)
    return factor*stars((L-(6*n+2))//6),factor*stars((L-n)//6)

def eligible_residues(y,live=True):
    """A full six-exponent window, before root padding exclusion."""
    r=[]
    for a in range(1,7):
        z=2**a*y-1
        if z%3==0 and (not live or (z//3)%3):
            r.append((a,(z//3)%3))
    return tuple(r)

def cost(a):
    return max(F(4,3),F(2**a,3))

def rational_lower(a,p,q,scale=1000000):
    """floor(scale * cost(a)^(-p/q)) / scale, integer exact."""
    w=cost(a);lo=0;hi=scale+1
    rhs=scale**q*w.denominator**p;factor=w.numerator**p
    while hi-lo>1:
        mid=(hi+lo)//2
        if mid**q*factor<=rhs:lo=mid
        else:hi=mid
    assert lo**q*factor<=rhs<(lo+1)**q*factor
    return lo

def check_growth_certificate(proposal,scale=1000000):
    m=proposal["modulus"];p=proposal["p"];q=proposal["q"];A=proposal["max_a"]
    v={int(k):val for k,val in proposal["weights"].items()}
    if m<3 or not(0<p<q) or A<1 or scale<1:raise ValueError("bad growth chart")
    z=m
    while z%3==0:z//=3
    if z!=1:raise ValueError("bad modulus")
    assert set(v)=={r for r in range(m) if r%3} and all(type(x) is int and x>0 for x in v.values())
    lower={a:rational_lower(a,p,q,scale) for a in range(1,A+1)}
    rows=[]
    for r in range(3*m):
        if r%3==0:continue
        terms=[]
        for a in range(1,A+1):
            z=2**a*r-1
            if z%3:continue
            child=(z//3)%m
            if child%3:
                terms.append((a,child,lower[a]*v[child]))
        slack=sum(t[2] for t in terms)-scale*v[r%m]
        rows.append(dict(lift=r,parent=r%m,terms=tuple(terms),slack=slack))
    minimum=min(r["slack"] for r in rows)
    return dict(valid=minimum>=0,scale=scale,p=p,q=q,modulus=m,max_a=A,
                lower=lower,weights=v,min_slack=minimum,rows=tuple(rows),
                vmax=max(v.values()),start_weight=v[5%m],max_cost=cost(A))

def stopping_line(X,proposal,max_nodes=100000):
    """Finite rational probability flow on a certified inverse subtree."""
    cert=check_growth_certificate(proposal)
    if not cert["valid"]:raise ValueError("uncertified weights")
    Wmax=cert["max_cost"];B=F(X,5)/Wmax
    if B<1:raise ValueError("X below certified threshold")
    m=cert["modulus"];A=cert["max_a"];v=cert["weights"];lower=cert["lower"]
    start=prepend(root(),5,4);stack=[(start,F(1),F(1))];leaves=[];nodes=0;seen=set()
    while stack:
        y,W,prob=stack.pop();nodes+=1
        if nodes>max_nodes:raise ValueError("flow node cap")
        assert y["x"] not in seen;seen.add(y["x"])
        assert y["x"]<=5*W
        if W>B:
            assert W<=B*Wmax and y["x"]<=X
            leaves.append(dict(record=y,cost=W,probability=prob));continue
        branches=[]
        for a in range(1,A+1):
            d=2**a*y["x"]-1
            if d%3:continue
            x=d//3
            if x%3:
                g=lower[a]*v[x%m]
                if g:branches.append((a,x,g))
        norm=sum(g for a,x,g in branches)
        assert norm>=cert["scale"]*v[y["x"]%m]
        for a,x,g in branches:
            stack.append((prepend(y,x,a),W*cost(a),prob*F(g,norm)))
    assert sum(l["probability"] for l in leaves)==1
    # Raise rational leaf probability bound to q, avoiding fractional powers.
    for l in leaves:
        assert l["probability"]**cert["q"]*l["cost"]**cert["p"]<=F(v[l["record"]["x"]%m],v[5%m])**cert["q"]
    N=len(leaves);p,q=cert["p"],cert["q"]
    assert N**q*F(cert["vmax"],cert["start_weight"])**q>=B**p
    return dict(X=X,threshold=B,nodes=nodes,leaves=tuple(leaves),count=N,mass=sum(l["record"]["x"] for l in leaves))

def low_words(m):
    """All k=3m words with total A<=5m; finite sparse exception grammar."""
    if m<0:raise ValueError("nonnegative shell group")
    if m==0:
        G=gamma_word(());return ((G,cylinder(G)),)
    out=[]
    for A in range(3*m,5*m+1):
        for e in combinations(range(1,A),3*m-1):
            E=(0,)+e+(A,)
            G=gamma_word(b-a for a,b in zip(E,E[1:]))
            out.append((G,cylinder(G)))
    return tuple(out)

def low_fraction(m):
    return F(sum(comb(5*m,h) for h in range(3*m,5*m+1)),2**(5*m))

def shell_certificate(j,max_group=3):
    if j<0:raise ValueError("nonnegative shell")
    m=j//5;k=3*m
    if m>max_group:raise ValueError("census cap")
    X=2**(j+1);low=low_words(m)
    found={};cylinder_mass=F(0)
    for G,c in low:
        cylinder_mass+=F(1,G["P"])
        for x in range(c["residue"],X,c["modulus"]):
            if x<2**j:continue
            assert x not in found
            y,rem=divmod(G["H"]*x+G["C"],G["P"])
            assert rem==0
            found[x]=dict(word=G["word"],gamma=(G["P"],G["H"],G["C"]),target=y,descends=y<x)
    assert cylinder_mass==low_fraction(m)
    assert len(found)<=2**j*cylinder_mass
    threshold=2*(F(27,8)**m-1)
    if m:assert threshold<2**j
    candidates=tuple(x for x,s in sorted(found.items()) if not s["descends"])
    return dict(j=j,m=m,k=k,X=X,cylinder_mass=cylinder_mass,low=found,
                exceptional=candidates,high_certified_descent=(X//2-X//4)-len(found) if j>=1 else 0,
                upper_exception=2**j*cylinder_mass,threshold=threshold)

def pullback_snapshot(targets,X):
    """Coefficientwise transfer, including the raw root self-loop."""
    rows=[]
    for y in sorted(set(targets)):
        if y==1 and X>=1:
            rows.append(dict(x=1,y=1,a=2,source_weight=1,
                             scaled_target_weight=F(4,3),vacuum=F(-1,3)))
        for x,a in predecessor_ladder(y,X):
            scaled=F(2**a*y,3);vacuum=F(-1,3)
            assert scaled+vacuum==x
            rows.append(dict(x=x,y=y,a=a,source_weight=x,
                             scaled_target_weight=scaled,vacuum=vacuum))
    origins=tuple(sorted(r["x"] for r in rows))
    assert len(set(origins))==len(origins)
    return dict(X=X,origins=origins,rows=tuple(rows),weight=sum(origins),
                scaled_target_weight=sum(r["scaled_target_weight"] for r in rows),
                vacuum=sum((r["vacuum"] for r in rows),F(0)))
