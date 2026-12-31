"""Two centered rails, authentic CUCC carry, sharp local primitive coercivity.

The full integer cofactor observations below are not finite residues.
Global fixed-origin budget / nontrivial cycle exclusion remain open.
"""
from fractions import Fraction as F
from math import gcd, lcm, prod
from collections import Counter, defaultdict
from observational_succ.talisman_spectral_relaxation import (
    centered_edge, native_relaxation, vacuum_rz, v2, vp3, odd_arrow, nat_address,
)
from observational_succ.talisman_vacuum_coercivity import harmonic_lanes, log2_interval

def split(z):
    if z==0:return None
    if type(z) is not int or z<0:raise ValueError("nonnegative integer rail")
    b=v2(z);d=vp3(z);u=z//(2**b*3**d)
    assert gcd(u,6)==1 and z==2**b*3**d*u
    return (b,d,u)

def rail_state(x):
    odd_arrow(x)
    A=split(x-1);B=split(x+1)
    if A is not None:
        b,d,u=A;p,q,v=B
        assert min(b,p)==1 and max(b,p)>=2 and min(d,q)==0 and gcd(u,v)==1
        assert 2**p*3**q*v-2**b*3**d*u==2
    return dict(x=x,minus=A,plus=B,primitive_max=max(A[2] if A else 0,B[2]))

def resonance(z,a,sign,Z):
    """Signed ternary cancellation witness; None is zero, never v_p(0)."""
    if sign not in (-1,1):raise ValueError("rail sign")
    C=4-2**a if sign==-1 else 2**a-2
    assert 2**a*Z==3*z+C
    if z==0:
        return dict(source=z,target=Z,carry=C,case="zero_source",target_depth=None if Z==0 else vp3(Z))
    d=vp3(z)
    if C==0:
        assert Z>0 and vp3(Z)==d+1
        return dict(source=z,target=Z,carry=C,case="homogeneous",base=d+1,target_depth=d+1)
    m=vp3(C);k=min(d+1,m)
    L=3*z//3**k;R=C//3**k;w=L+R
    assert w*3**k==2**a*Z
    extra=None if w==0 else vp3(w);D=None if Z==0 else vp3(Z)
    assert D==(None if extra is None else k+extra)
    if d+1!=m:assert extra==0
    return dict(source=z,target=Z,carry=C,source_depth=d,carry_depth=m,
                base=k,left=L,right=R,signed_sum=w,extra=extra,target_depth=D,
                case="merger" if w==0 else "resonance" if d+1==m else "separated")

def edge(x,i=0):
    a,y=odd_arrow(x);A=rail_state(x);B=rail_state(y);raw=centered_edge(x,i)
    z=x+1;Z=y+1;p,q,v=A["plus"];P,D,V=B["plus"]
    r=a+P-p;s=q+1-D;rho=F(2**a*Z,3*z)
    K=-(2**a-2)*y
    assert 2*Z==3*z+K
    assert rho==1+F(2**a-2,3*z)==F(2)**r*F(3)**(-s)*F(V,v)
    assert r>=0 and (r==0)==(a==1)
    if a==1:assert (P,D,V)==(p-1,q+1,v)
    else:assert p==1 and r>=a
    if a%2:
        assert D>=1 and (B["minus"] is None or B["minus"][1]==0)
    else:
        assert D==0 and (B["minus"] is None or B["minus"][1]>=1)
    # a is selected by the actual minus-rail binary depth, never free.
    if A["minus"] is not None:
        b,d,u=A["minus"]
        assert a==(1 if b==1 else 2 if b>=3 else 2+v2(3**(d+1)*u+1))
    fplus=F(1-2**(a-1))*y
    assert Z==F(3,2)*z+fplus and fplus==2*raw["vacuum_drive"]-y
    pair_max=max(A["primitive_max"],B["primitive_max"])
    # Explicit case certificate for sharp two-clock observability.
    if x==1:case="steady"
    else:
        b,d,u=A["minus"];p,q,v=A["plus"]
        if b==1 and d==0:case="minus_exposed";assert u==F(x-1,2)
        elif p==1 and q==0:case="plus_exposed";assert v==F(x+1,2)
        elif b>=2 and d==0:
            if b<=3:case="minus_shallow";assert u>=F(x-1,8)
            else:
                case="minus_next_exposed"
                assert a==2 and B["plus"][:2]==(1,0)
                assert B["plus"][2]>=F(x-1,8)
        elif p>=2 and q==0:
            if p==2:case="plus_shallow";assert v==F(x+1,4)
            else:
                case="plus_next_exposed"
                assert a==1 and B["minus"][:2]==(1,0)
                assert B["minus"][2]>=F(x-1,8)
        else:raise AssertionError("complementary prime depths")
    assert F(x-1,8)<=pair_max<=F(3*(x+1),4)
    out=dict(mark=nat_address((38,i)),clock=i,source=A,target=B,letter=a,minus=raw,
             plus=dict(recharge=r,ternary_loss=s,correction=rho,pp_K=K,force=fplus,
                       pp_recharge=1+P-p,skew=a-1),
             resonance=(resonance(x-1,a,-1,y-1),resonance(x+1,a,1,y+1)),
             pair_max=pair_max,coercive_case=case,live=raw["status"]=="live")
    assert out["plus"]["pp_recharge"]+out["plus"]["skew"]==r
    assert out["plus"]["pp_recharge"]>=0
    if out["live"]:
        rm=raw["recharge"];sm=raw["ternary_loss"];b,d,u=A["minus"];C,E,U=B["minus"]
        # Product rail is a separately derived signed carry, not independent.
        P2=F(2**(2*a)*(y*y-1),9*(x*x-1))
        assert P2==raw["correction"]*rho==F(2)**(rm+r)*F(3)**(-sm-s)*F(U*V,u*v)
        assert 2**(2*a)*(y*y-1)==9*(x*x-1)+6*x+10-2**(2*a)
        out["joint"]=dict(recharge=rm+r,loss=sm+s,correction=P2,
            before=(b+p,d+q,u*v),after=(C+P,E+D,U*V),
            imbalance=(b-p,C-P),signed_difference=rm-r)
    return out

def rail_macro(b,k):
    """User's x=b*2^k-1 -> 2*b*3^(k-1)-1 (b odd, k>=1)."""
    if type(b) is not int or b<1 or b%2==0 or type(k) is not int or k<1:
        raise ValueError("odd mantissa, positive depth")
    x=b*2**k-1;y=x;rows=[]
    for i in range(k-1):
        E=edge(y,i);assert E["letter"]==1 and E["plus"]["recharge"]==0
        y=E["target"]["x"];rows.append(E)
    assert y==2*b*3**(k-1)-1
    if x>1:assert odd_arrow(y)[0]!=1
    return dict(source=x,target=y,mantissa=b,depth=k,turns=k-1,rows=tuple(rows),
                exit=edge(y,k-1))

def native_compensation(x,n):
    T=native_relaxation(x,n);xs=tuple(z+1 for z in T["e"])
    es=tuple(edge(y,i) for i,y in enumerate(xs[:-1]));assert all(z["target"]["x"]==xs[i+1] for i,z in enumerate(es))
    live=tuple(z for z in es if z["live"]);N=len(live)
    rminus=tuple(z["minus"]["recharge"] if z["live"] else 0 for z in es)
    rplus=tuple(z["plus"]["recharge"] if z["live"] else 0 for z in es)
    P=tuple(z["pair_max"] if z["live"] else 0 for z in es)
    C=F(0);qq=F(3,2);gamma=[]
    for i,z in enumerate(es):
        C=qq*C+z["plus"]["force"];f=T["convolution"][i]["raw_gamma"]
        # parent Gamma (clock,state,P,H,C,B), independent affine absolute rail
        j,y,p,h,c,b=f
        assert j==i+1 and y==xs[i+1]
        assert qq**j*(x+1)+C==y+1 and p*(y+1)==h*(x+1)+c+p-h
        gamma.append(dict(mark=nat_address((39,j)),raw=f,plus_force=z["plus"]["force"],driven=C,absolute_plus_carry=c+p-h))
    summary=None
    if N:
        A=live[0]["source"];B=live[-1]["target"];a=sum(z["letter"] for z in live)
        b,d,u=A["minus"];p,q,v=A["plus"];C,E,U=B["minus"];Pp,D,V=B["plus"]
        rm=sum(rminus);rp=sum(rplus)
        assert rm==a+C-b and rp==a+Pp-p
        assert rm+rp>=2*N+3-b-p and rm-rp==(C-Pp)-(b-p)
        assert prod((z["joint"]["correction"] for z in live),start=F(1))==F(2**(2*a)*(B["x"]**2-1),9**N*(x*x-1))
        qprod=prod((F(3*z["source"]["x"]+1,z["source"]["x"]) for z in live),start=F(1))
        v0=F(x*x,2**(b+p));vN=F(B["x"]**2,2**(C+Pp))
        assert 2**(rm+rp)*vN/v0==qprod*qprod
        summary=dict(turns=N,letters=a,recharge=(rm,rp),joint=rm+rp,
                     difference=rm-rp,minimum=2*N+3-b-p,primitive_max=max(P),initial=A,terminal=B,
                     stripped_product=(v0,vN),forcing_product=qprod)
    # Active charge stops before the merging arrow. Raw positive rail still runs.
    return dict(source=T,states=tuple(rail_state(y) for y in xs),edges=es,gamma=tuple(gamma),
                rminus=rminus,rplus=rplus,primitive=P,live_summary=summary,
                first_merger=next((i for i,y in enumerate(xs) if y==1),None))

def truncated_spectrum(T,K,t=F(9,10),s=2):
    """Bounded primitive capacity observable and exact finite tails."""
    if type(K) is not int or K<1 or type(s) is not int or s<2:raise ValueError("positive cap and exponent>1")
    t=F(t)
    if not 0<t<1:raise ValueError("Abel parameter")
    v=tuple(min(K,z) for z in T["primitive"]);n=len(v)
    h=sum((F(z,i+1) for i,z in enumerate(v)),F(0))
    Z=sum((F(z,(i+1)**s) for i,z in enumerate(v)),F(0))
    A=(1-t)*sum((z*t**i for i,z in enumerate(v)),F(0))
    eps=F(0) if T["first_merger"] is not None else K*t**n
    zeps=F(0) if T["first_merger"] is not None else F(K,(s-1)*n**(s-1))
    return dict(K=K,values=v,harmonic=h,abel=(A,A+eps),dirichlet=(Z,Z+zeps),s=s,t=t)

def report(x,M):
    if type(M) is not int or M<6 or M%6:raise ValueError("aperture multiple of six")
    A=rail_state(x)
    return tuple(None if z is None else (z[0],z[1],z[2]%M) for z in (A["minus"],A["plus"]))

def join_reports(A,B,M):
    """Compatible exact depths + primitive residues; full CRT fibre."""
    if type(M) is not int or M<6 or M%6:raise ValueError("aperture multiple of six")
    def decode(z,sgn):
        if z is None:raise ValueError("positive rail")
        b,d,u=z
        if any(type(t) is not int for t in z) or b<1 or d<0 or not 0<=u<M or gcd(u,6)!=1:
            raise ValueError("malformed residue")
        q=2**b*3**d;return (q*u-sgn)%(q*M),q*M
    if A is None:
        if B!=(1,0,1%M):raise ValueError("incompatible zero marker")
        return dict(terminal=True,residue=1,modulus=None)
    r,L=decode(A,-1);s,R=decode(B,1);g=gcd(L,R)
    if (s-r)%g:raise ValueError("incompatible reports")
    z=(r+L*((s-r)//g*pow(L//g,-1,R//g)%(R//g)))%lcm(L,R)
    return dict(terminal=False,residue=z,modulus=lcm(L,R),marginals=((r,L),(s,R)),gcd=g)

def alias(x,n,M,k=1):
    """Exact live finite cofactor/depth and valuation-word alias."""
    if type(k) is not int or k<1:raise ValueError("positive scale")
    T=native_compensation(x,n)
    if T["first_merger"] is not None:raise ValueError("live word required")
    states=T["states"];A=sum(z["letter"] for z in T["edges"])
    b=max(q[0] for z in states for q in (z["minus"],z["plus"]))
    d=max(q[1] for z in states for q in (z["minus"],z["plus"]))
    step=2**(A+b+1)*3**(d+1)*M
    S=native_compensation(x+k*step,n)
    assert tuple(z["letter"] for z in T["edges"])==tuple(z["letter"] for z in S["edges"])
    assert all(report(u["x"],M)==report(v["x"],M) for u,v in zip(states,S["states"]))
    return dict(origin=x,alias=x+k*step,step=step,modulus=M,history=T,lifted=S)

def joint_zappa(T,M):
    """Exact marked refinement of two reports; retain marginal/joint debt."""
    xs=T["states"];n=len(xs)-1;marks=tuple(nat_address((40,i)) for i in range(n))
    reports=tuple(report(z["x"],M) for z in xs);joined=tuple(join_reports(*z,M) for z in reports)
    for a,z in zip(xs,joined):
        assert a["x"]==1 if z["terminal"] else a["x"]%z["modulus"]==z["residue"]
    raw=vacuum_rz(T["source"]["e"],T["source"]["f"],v2(M),vp3(M))
    pairs=[];lag=defaultdict(lambda:[0,0,0]);excl=defaultdict(lambda:[0,0,0])
    buckets=[]
    for lane in (0,1,2):
        seq=tuple(z if lane==2 else z[lane] for z in reports)
        a=Counter(seq[:-1]);b=Counter(seq[1:])
        buckets.append((sum(v*v for v in a.values()),sum(v*v for v in b.values())))
    for i,m in enumerate(marks):
        for j,k in enumerate(marks):
            if i==j:continue
            h=j-i;old=tuple(int(reports[i][l]==reports[j][l]) for l in (0,1))
            new=tuple(int(reports[i+1][l]==reports[j+1][l]) for l in (0,1))
            old+= (old[0]*old[1],);new+=(new[0]*new[1],);D=tuple(y-x for x,y in zip(old,new))
            for l in range(3):
                lag[h][l]+=D[l]
                if abs(h)==1:excl[h][l]+=D[l]
            base=raw["pairs"][len(pairs)]
            assert base[2]==h and max(old)<=base[6] and max(new)<=base[7]
            pairs.append(dict(marks=(m,k),lag=h,old=old,new=new,current=D,excluded=abs(h)==1,base=base))
    for l in range(3):
        assert buckets[l][1]-buckets[l][0]==sum(v[l] for v in lag.values())
    assert all(buckets[2][j]<=min(buckets[0][j],buckets[1][j]) for j in (0,1))
    spectra={s:tuple(sum((F(v[l],abs(h)**s) for h,v in lag.items()),F(0)) for l in range(3)) for s in (0,1,2)}
    excluded={s:tuple(sum((F(v[l],abs(h)**s) for h,v in excl.items()),F(0)) for l in range(3)) for s in (0,1,2)}
    remaining={s:tuple(a-b for a,b in zip(spectra[s],excluded[s])) for s in spectra}
    return dict(base=raw,marks=marks,reports=reports,joined=joined,pairs=tuple(pairs),
                collisions=tuple(buckets),purity=tuple(tuple(F(v,n*n) for v in z) for z in buckets),
                debt=tuple(tuple(buckets[l][j]-buckets[2][j] for j in (0,1)) for l in (0,1)),
                lag=tuple(sorted((h,tuple(v)) for h,v in lag.items())),
                spectrum=spectra,excluded=excluded,remaining=remaining)

def resonance_family(k,sign):
    if type(k) is not int or k<2 or sign not in (-1,1):raise ValueError("depth and sign")
    x=5+32*3**(k-1) if sign==-1 else 16*3**(k-1)-3
    E=edge(x);j=E["resonance"][0 if sign==-1 else 1]
    assert E["letter"]==(4 if sign==-1 else 3)
    assert j["source_depth"]==0 and j["carry_depth"]==1 and j["target_depth"]==k and j["extra"]==k-1
    return E


def primitive_hitting(T,basin):
    """Sufficient hitting test from exact full cofactor pair, never residues."""
    from observational_succ.talisman_spectral_relaxation import hitting_certificate
    U=T["source"];hitting_certificate(U["e"],U["f"],basin) # full finite trace validation
    H=basin["bound"];G=H+1 if H%2 else H
    hits=tuple(z["clock"] for z in T["edges"] if 8*z["pair_max"]<G)
    assert all(U["e"][i]<G for i in hits)
    return dict(bound=H,gap=G,cutoff=(G-1)//8,certificate=bool(hits),clocks=hits)
