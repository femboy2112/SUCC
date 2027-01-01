"""Native bipolar endpoint apertures and real/2-adic rail compatibility.

All statements about the real limit on escape are conditional on infinite
nonrepeat. Finite static countermodels are explicitly not native paths.
"""
from fractions import Fraction as F
from math import prod
from observational_succ.talisman_causal_admittance import (
    primitive_admittance, admittance_zappa, harmonic_tail,
)
from observational_succ.talisman_causal_impedance import cylinder_tower
from observational_succ.talisman_causal_machine import (
    gamma_word, cylinder, check_word, odd_arrow, nat_address,
)


def vp(z,p):
    z=F(z)
    if z==0 or p not in (2,3):raise ValueError("nonzero rational and p=2,3")
    def count(n):
        n=abs(n);k=0
        while n%p==0:n//=p;k+=1
        return k
    return count(z.numerator)-count(z.denominator)


def local_product(z):
    """Exact incomplete (infinity,2,3) product; zero kept separate."""
    z=F(z)
    if not z:return dict(value=z,v2=None,v3=None,norm2=None,norm3=None,primitive=None)
    a,b=vp(z,2),vp(z,3)
    n2,n3=F(2)**(-a),F(3)**(-b)
    return dict(value=z,v2=a,v3=b,norm2=n2,norm3=n3,primitive=abs(z)*n2*n3)


def bipolar_word(word,origin=None):
    """Canonical positive dyadic source / odd ternary endpoint fibers.
    Same rank k on both sides; full Gamma carries and source digits kept.
    """
    w=tuple(word);T=cylinder_tower(w,origin);states=None if origin is None else check_word(origin,w)
    r=s=P=H=1;C=0;rows=[]
    for i,(a,b) in enumerate(zip(w,T["rows"])):
        r0,s0,P0,H0=r,s,P,H
        P,H,C=b["P"],b["H"],b["C"];r=b["residue"];d=b["digit"]
        s,rem=divmod(H*r+C,P)
        assert rem==0 and 0<r<2*P and 0<s<2*H and s%2==1
        # Odd lift of canonical ternary residue (including H=1 base).
        residue=C*pow(P,-1,H)%H
        odd_lift=residue if residue%2 else residue+H
        assert odd_lift==s and (P*s-C)//H==r
        assert r==r0+2*P0*d and 2**a*s==3*s0+1+2*H*d
        row=dict(mark=nat_address((48,i)),parent=b,clock=i+1,letter=a,
                 P=P,H=H,C=C,source_residue=r,target_residue=s,
                 target_modulus=2*H,ternary_residue=residue,source_digit=d,
                 prior_target=s0,ternary_carry=2*H*d,
                 normalized_gap=F(s,H)-F(r,P))
        assert row["normalized_gap"]==F(C,P*H)
        if states is not None:
            x,y=states[0],states[i+1];q=(y-s)//(2*H)
            assert y==s+2*H*q and q==b["quotient"]==x//(2*P)==y//(2*H)
            row.update(source=x,target=y,rank=q,source_exhausted=q==0,target_exhausted=q==0)
        rows.append(row)
    return dict(tower=T,rows=tuple(rows),source_residue=r,target_residue=s,
                source_modulus=2*P,target_modulus=2*H,origin=origin,
                target=None if states is None else states[-1])


def adelic_history(x,n):
    """Native rail motion, exact local products and linear compatibility."""
    A=primitive_admittance(x,n);B=A["source"]["source"]["source"]
    word=A["source"]["source"]["gamma"]["word"]
    FIB=bipolar_word(word,x);rows=[];tot=[F(0),F(0)];abs_tot=[F(0),F(0)]
    for i,(r,e,fib) in enumerate(zip(A["rows"],B["edges"],FIB["rows"])):
        q,Q=r["scale"],r["next_scale"];a=r["parent"]["letter"];W,V=r["normalized_height"],r["next_height"]
        S=V-x;S_local=local_product(S);W_local=local_product(V)
        assert S==F(fib["C"],fib["H"]) and vp(S,2)==0 and vp(S,3)==-(i+1)
        assert W_local["v2"]==vp(Q,2) and W_local["v3"]==-(i+1)
        assert W_local["primitive"]==r["parent"]["target"]
        rails=[];targets=[];delta=[]
        for s,key,j in ((-1,"minus",0),(1,"plus",1)):
            u=local_product(r["rails"][j]);v=local_product(r["next_rails"][j])
            old=e["source"][key];new=e["target"][key]
            if old is None:assert u["primitive"] is None
            else:
                assert u["primitive"]==old[2] and u["v2"]==vp(q,2)+old[0] and u["v3"]==old[1]-i
            if new is None:assert v["primitive"] is None
            else:
                assert v["primitive"]==new[2] and v["v2"]==vp(Q,2)+new[0] and v["v3"]==new[1]-(i+1)
            d=local_product(r["signed_transport"][j]);carry=4-2**a if s==-1 else 2**a-2
            assert d["value"]==F(carry,3)*q==v["value"]-u["value"]
            if carry:
                assert d["v2"]==vp(q,2)+vp(carry,2) and d["v2"]>=i+1
                assert d["v3"]==vp(carry,3)-(i+1) and d["primitive"]==local_product(carry)["primitive"]
                if a>=3:
                    b=a-2 if s==-1 else a-1
                    depth=0 if b%2 else 1+vp(b//2,3)
                    assert vp(carry,3)==depth
            tot[j]+=d["value"];abs_tot[j]+=abs(d["value"])
            rails.append(u);targets.append(v);delta.append(d)
        sym=tot[0]+tot[1];anti=tot[1]-tot[0]
        assert sym==2*S and anti==2*(Q-1)
        assert tuple(tot)==(S-(Q-1),S+(Q-1))
        rows.append(dict(mark=nat_address((49,i)),parent=r,source_fiber=fib,
                         gamma_partial=S_local,normalized_height=W_local,
                         old_rails=tuple(rails),new_rails=tuple(targets),signed_increments=tuple(delta),
                         cumulative=tuple(tot),absolute=tuple(abs_tot),symmetric=sym,antisymmetric=anti,
                         antisymmetric_residual=2*Q,common_mode=V))
    return dict(native=A,fibers=FIB,rows=tuple(rows),sums=tuple(tot),absolute=tuple(abs_tot),
                distinct_length=A["distinct_length"],harmonic_cap=harmonic_tail())


def static_adelic_model(x,W,start,n):
    """Rational-grid countermodel: matches per-clock CRT/rank/local products,
    positivity, monotone real W→W*, 2-adic W→0; FAILS native +1 recurrence.
    A_i=i. Caller chooses sufficiently late starting cut.
    """
    W=F(W);odd_arrow(x)
    if W<=x or type(start) is not int or start<1 or type(n) is not int or n<1:raise ValueError("W>x, start>=1,n>=1")
    out=[];prev=None
    for i in range(start,start+n):
        P,H=2**i,3**i;q=F(P,H)
        y=(W/q-12)//1
        while y%6 not in (1,5):y-=1
        w=q*y;C=P*y-H*x
        if y<3 or w<=x or x>=2*P or y>=2*H:raise ValueError("start too early")
        assert 12*q<=W-w<16*q and C>0 and C%2==1 and C%3!=0
        assert (P-C)*pow(H,-1,2*P)%(2*P)==x
        rr=C*pow(P,-1,H)%H;assert (rr if rr%2 else rr+H)==y
        loc=local_product(w);assert loc["v2"]==i and loc["v3"]==-i and loc["primitive"]==y
        d=None
        if prev is not None:
            d=C-3*prev["C"]-prev["P"]
            assert w-prev["height"]>prev["scale"]/3 and d>0
        row=dict(mark=nat_address((50,i)),clock=i,source=x,endpoint=y,P=P,H=H,C=C,
                 height=w,scale=q,real_error=W-w,local=loc,source_rank=0,target_rank=0,
                 gamma_recurrence_defect=d,rails=(local_product(q*(y-1)),local_product(q*(y+1))))
        out.append(row);prev=row
    return dict(origin=x,limit=W,start=start,rows=tuple(out),native=False)


def sparse_convergent_language(n):
    """Genuine compatible finite Gamma words, not one fixed positive source.
    At powers of two choose 2 or 3 excluding canonical source's next;
    otherwise 1. Markers raise canonical r without destroying summability.
    """
    if type(n) is not int or n<1:raise ValueError("positive length")
    r=s=P=H=1;C=0;w=[];out=[]
    for i in range(1,n+1):
        marker=(i&(i-1))==0
        a=next(z for z in (2,3) if z!=odd_arrow(s)[0]) if marker else 1
        p0=P;oldr=r;C=3*C+P;P*=2**a;H*=3
        r=(P-C)*pow(H,-1,2*P)%(2*P);s=(H*r+C)//P
        assert r>=oldr and (not marker or r>oldr)
        assert 0<s<2*H and s%2
        q=F(P,H);assert q<=4*i*i*F(2,3)**i
        w.append(a);out.append(dict(mark=nat_address((51,i)),clock=i,marker=marker,letter=a,
                                    source=r,previous_source=oldr,target=s,scale=q,P=P,H=H,C=C))
    T=bipolar_word(w);assert T["source_residue"]==r and T["target_residue"]==s
    assert check_word(r,w)[-1]==s
    return dict(word=tuple(w),tower=T,rows=tuple(out),real_partial=F(C,H),
                marker_count=sum(z["marker"] for z in out),real_tail_cap=sparse_tail_bound(n))


def signed_rail_zappa(A,M):
    """Marked signed increment product kernel; exact diagonal/symmetric debt.
    Frozen arrow weights; inherited primitive RZ transport is retained.
    """
    Z=admittance_zappa(A["native"],M);rows=A["rows"];out=[]
    weights=tuple(tuple(d["value"] for d in r["signed_increments"]) for r in rows)
    index={m:i for i,m in enumerate(Z["native"]["native"]["native"]["marks"])}
    labels=((0,0),(0,1),(1,0),(1,1))
    L={s:{k:[[F(0)]*3 for _ in labels] for k in ("before","after","current","absolute",
       "excluded","within","cross","coarse","roof_debt")} for s in (0,1,2)}
    off=[F(0)]*4;diag=tuple(sum((w[a]*w[b] for w in weights),F(0)) for a,b in labels)
    for z in Z["events"]:
        p=z["parent"]["parent"];pair=p["pair"];i,j=(index[m] for m in pair["marks"])
        h=p["raw_lag"];g=p["block_lag"];mat=tuple(weights[i][a]*weights[j][b] for a,b in labels)
        out.append(dict(parent=z,product=mat,locals=tuple(local_product(v) for v in mat)))
        for l,v in enumerate(mat):
            off[l]+=v
            for s,B in L.items():
                raw=v/abs(h)**s
                if raw:assert vp(raw,2)>=i+j+2-s*(abs(h).bit_length()-1)
                for lane,k in enumerate(pair["current"]):
                    b=raw*pair["old"][lane];a=raw*pair["new"][lane];d=raw*k
                    assert a-b==d
                    B["before"][l][lane]+=b;B["after"][l][lane]+=a;B["current"][l][lane]+=d
                    B["absolute"][l][lane]+=abs(d);B[p["kind"]][l][lane]+=d
                    if pair["excluded"]:B["excluded"][l][lane]+=d
                    if g:
                        c=v*k/abs(g)**s;B["coarse"][l][lane]+=c;B["roof_debt"][l][lane]+=d-c
    sums=A["sums"];outer=tuple(sums[a]*sums[b] for a,b in labels)
    assert tuple(a+b for a,b in zip(off,diag))==outer
    for s,B in L.items():
        for l,(a,b) in enumerate(labels):
            for k in range(3):
                assert B["current"][l][k]==B["after"][l][k]-B["before"][l][k]
                assert B["current"][l][k]==B["within"][l][k]+B["cross"][l][k]==B["within"][l][k]+B["coarse"][l][k]+B["roof_debt"][l][k]
                assert B["absolute"][l][k]<=A["absolute"][a]*A["absolute"][b]
    return dict(native=Z,events=tuple(out),spectra=L,labels=labels,off=tuple(off),diagonal=diag,
                outer=outer,antisymmetric_square=outer[0]-outer[1]-outer[2]+outer[3])


def sparse_tail_bound(n):
    """Bound on real Gamma sum from clock n of sparse marker word."""
    if type(n) is not int or n<1:raise ValueError("positive tail clock")
    return F(4,3)*F(2,3)**n*(3*n*n+12*n+30)


def polynomial_channel(A,terms):
    """Finite polynomial transport on normalized negative/positive rails.
    Diagonal restriction is exact; no assumption about W-infty algebraicity.
    """
    terms=tuple((a,b,F(c)) for a,b,c in terms)
    if any(type(a) is not int or type(b) is not int or a<0 or b<0 for a,b,c in terms):
        raise ValueError("nonnegative integer exponents")
    diag={}
    for a,b,c in terms:diag[a+b]=diag.get(a+b,F(0))+c
    diag={k:c for k,c in diag.items() if c}
    def f(u,v):
        return sum((c*u**a*v**b for a,b,c in terms),F(0))
    rows=[]
    for r in A["rows"]:
        old=f(*(z["value"] for z in r["old_rails"]));new=f(*(z["value"] for z in r["new_rails"]))
        rows.append(dict(parent=r["mark"],before=old,after=new,delta=new-old))
    total=sum((r["delta"] for r in rows),F(0))
    assert total==rows[-1]["after"]-rows[0]["before"]
    return dict(terms=terms,diagonal=diag,universal_compatible=all(k==0 for k in diag),
                rows=tuple(rows),sum=total)
