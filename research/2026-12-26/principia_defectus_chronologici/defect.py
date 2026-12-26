"""19-adic missing-direction coupling to the absolute Talisman numerator.

Exact affine/CRT certificates only; no claim that a coordinate normalization
forces the genuine selected arithmetic phase to cancel.
"""
from fractions import Fraction as F
from pathlib import Path
from math import floor,lcm
import importlib.util
HERE=Path(__file__).resolve().parent
def load(name,path):
    s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
HC=load("dc_hc",HERE.parent/"principia_horologiorum_coniugatorum/clocks.py")
NC=load("dc_nc",HERE.parent.parent/"2026-12-25"/"principia_navigationis_causalis/navigation.py")
CT=HC.CT; T=HC.T; P=HC.P; p=19; b=16

def mod19(x,k=1):
    if k<1:raise ValueError("positive depth")
    x=F(x);q=19**k
    if x.denominator%19==0:raise ValueError("not 19-integral: combine all primary carry first")
    return x.numerator*pow(x.denominator,-1,q)%q

def absolute_clock(c):
    """Integer carry -> ten-clock residue, sign and unwrapped twenty-winding."""
    if not isinstance(c,int):raise ValueError("integer carry")
    W,r20=divmod(c,20);sigma,r=divmod(r20,10)
    e,f=r%2,r%5
    assert (5*e+6*f)%10==r
    d=(W+10*sigma+r)%19
    assert d==c%19
    return dict(c=c,wind20=W,sign=sigma,clock10=r,binary=e,quinary=f,defect_injection=d)

def field_code(d):
    """Zero plus two nine-cycles: radix 16 preserves the nonzero sign class."""
    d%=19
    if not d:return dict(value=0,zero=True)
    sigma=0 if pow(d,9,19)==1 else 1
    j=next(k for k in range(9) if ((-1)**sigma*pow(16,k,19))%19==d)
    trits,w=HC.balanced_trits(j,2)
    e=(4*j+9*sigma)%18
    assert pow(2,e,19)==d
    return dict(value=d,zero=False,sign=sigma,cycle9=j,balanced_trits=trits,
                ternary_winding=w,scalar18=e,norm17_transfer_power=e)

def defect_point(n,C,k=1):
    """Exact finite coordinates in the HC-02 splitting, not an arbitrary elliptic point fit.

    X=nP+[C]Q, where Q is canonically log([19]P)/19 in the formal group.
    The formal coordinate is normalized by log(Q); no curve point is constructed
    by pretending that C is an ordinary rational scalar multiplication.
    """
    c=mod19(C,k);q=19**k;u=(n+c)%q;a=n%19
    assert (u-a)%19==c%19
    return dict(torsion19=a,formal19_depth=k,formal19=u,defect=(u-a)%19,
                correction=c,clock=field_code(c))

def port_mark(row,W,p):
    if p in (17,19):return row["marks"][p][W]
    a=row["parent"]
    if p==13:return a["marks13"][W]
    return a["parent"]["marks"][p][W]

def charge19(U,D):
    """p^D U mod p^(D+1), its actual next p-adic digit (absolute)."""
    a=T.primary(U,19,D); C=U-F(a,19**D)
    full=mod19(19**D*U,D+1)
    assert full==a+19**D*mod19(C)
    return dict(depth=D,charge=a,next_digit=mod19(C),full_residue=full,complement=C)

def numerator_defect(H,m,theta,parts,k=1):
    """NC-01/RNU-01 absolute numerator with p-local CRT subtraction BEFORE division."""
    v=CT.val(H,19);u=H//19**v
    numerator=F(m)+theta-H*sum(parts,F())
    cancelled=numerator/19**v
    value=mod19(cancelled,k)*pow(u,-1,19**k)%19**k
    assert value==mod19(numerator/H,k)
    return dict(H=H,H_depth=v,H_unit=u,absolute_numerator=m,theta=theta,
                subtracted=numerator,cancelled=cancelled,defect=value)

def force_digit(x,r):
    return floor(b*x+r)

def completion_digit(n,U,Uold,SRC=NC.SRC):
    """Outward rational tail bounds, continued until both integer floors certified."""
    # n>=1 and Uold=U_(n-1), origin included. Positive analytic tail exact cap.
    for L in (4,8,16,32,64,128):
        l,h=SRC.tail_interval(n,L);lo,hi=SRC.tail_interval(n-1,L+1)
        s0=floor(Uold+lo);s1=floor(Uold+hi);t0=floor(U+l);t1=floor(U+h)
        if s0==s1 and t0==t1:
            digit=t0-16*s0
            assert 0<=digit<16
            return dict(digit=digit,terms=L,current_tail=(l,h),previous_tail=(lo,hi),
                        seam=t0-floor(U),old_seam=s0-floor(Uold))
    return dict(digit=None,reason="tail bounds do not yet certify floor; preserve ambiguity")

def journal(N,k=1):
    rows,null,births,vertices,ledger=HC.quintuple_ledger(N)
    nc=NC.journal(N);out=[]
    previous={W:dict(C=F(),ang=F(),w=0,absdef=0,angdef=0,U=F()) for W in ("P","Q")}
    for n,row in enumerate(ledger,1):
        assert nc[n]["raw"]==vertices[n]["P"]
        H=nc[n]["H"];rec={}
        for W in ("P","Q"):
            U=vertices[n][W];old=previous[W];w=floor(U);x=U-w
            marks={p:port_mark(row,W,p) for p in P}
            # Old 5/11 register depth on parent is in per-rail record.
            parts=[];forceparts=[];carries=[]
            for p,z in marks.items():
                q=p**z["depth"]
                parts.append(F(z["charge"],q))
                forceparts.append(F(z["force_numerator"],q))
                cc=z.get("integer_carry",z.get("local_integer_carry"))
                assert isinstance(cc,int)
                carries.append(cc)
            C=row["complement"][W];ang=C-w
            assert U==C+sum(parts,F())
            r=U-b*old["U"];s=r-sum(forceparts,F());c=sum(carries)
            assert C==b*old["C"]+s+c
            assert all(T.depth(s,p)==0 for p in P)
            v=w-b*old["w"];assert v==force_digit(old["U"]%1,r)
            assert ang==b*old["ang"]+s+c-v
            da=mod19(C,k);dp=mod19(ang,k);q=19**k
            assert da==(b*old["absdef"]+mod19(s,k)+c)%q
            assert dp==(b*old["angdef"]+mod19(s,k)+c-v)%q
            reconstructed=(b*old["angdef"]+mod19(s,k)+c-dp)%q
            # P BBP late positive force <1; v∈0..16. Q kept literal without assuming that bound.
            if W=="P" and 0<=r<1:
                assert 0<=v<=16 and reconstructed==v
            m=floor(H*U);theta=H*U-m;kk=m%H
            if W=="P":assert (m,theta,kk)==(nc[n]["m"],nc[n]["theta"],nc[n]["k"])
            A=numerator_defect(H,m,theta,parts,k);J=numerator_defect(H,kk,theta,parts,k)
            assert (A["defect"],J["defect"])==(da,dp)
            one=charge19(U,marks[19]["depth"])
            assert da==mod19(one["complement"]-sum((part for p,part in zip(P,parts) if p!=19),F()),k)
            assert (da-dp)%q==w%q
            de=dict(n=n,W=W,U=U,H=H,parts=parts,forceparts=forceparts,carries=carries,raw_force=r,
                    integral_force=s,C=C,angular_C=ang,winding=w,transition=v,
                    transition_residue=reconstructed,absolute=A,angular=J,
                    absolute_point=defect_point(n,C,k),angular_point=defect_point(n,ang,k),
                    single19=one,clock_carries=[absolute_clock(c0) for c0 in carries],
                    total_clock=absolute_clock(c))
            if W=="P":
                t=completion_digit(n,U,old["U"])
                if t["digit"] is not None:assert t["digit"]==v+t["seam"]-b*t["old_seam"]
                de["analytic_transition"]=t
                if t["digit"] is not None:
                    cd=(dp-t["seam"])%q;oldcd=(old["angdef"]-t["old_seam"])%q
                    assert (16*oldcd+mod19(s,k)+c-cd)%q==t["digit"]
                    de["completed_defect"]=cd
                    de["completed_point"]=defect_point(n,ang-t["seam"],k)
            rec[W]=de
            previous[W]=dict(C=C,ang=ang,w=w,absdef=da,angdef=dp,U=U)
        out.append(dict(n=n,records=rec,marks=row,clock48=n%48,clock10=n%10))
    return dict(rows=rows,null=null,births=births,vertices=vertices,ledger=out)

def same_force_compare(U,shift):
    """One late suffix comparison; primary labels unchanged when shift is p-integral."""
    if not all(T.depth(shift,p)==0 for p in P):raise ValueError("shift changes primary bank")
    absolute=mod19(shift);wd=floor(U+shift)-floor(U)
    return dict(shift=shift,absolute_difference=absolute,winding_difference=wd,
                angular_difference=mod19(shift-wd),phase_difference=(U+shift)%1-U%1)

def foreign_restart(B=96,clock=12,k=1):
    """One same-force altered ancestor preserving k absolute 19 digits at ALL suffix rows."""
    s=B;N=2*B+20
    M=lcm(*(d for n in range(1,s+1) for d in (2*n-1,4*n-1,8*n-7,8*n-3)))
    Q=M
    for p in set(P)|{2,3}:
        while Q%p==0:Q//=p
    # Multiple of 19^k and odd; spacing 2*19^k.
    unit=19**k;raw=NC.journal(N);G=raw[N]["raw"]*F(16)**(s-N)
    beta=F(1,16**clock-1)
    z=floor(Q*(beta-G)/unit)
    if z%2==0:z-=1
    delta=F(z*unit,Q)
    assert delta.numerator%2 and mod19(delta,k)==0 and abs(beta-G-delta)<F(2*unit,Q)
    cap=NC.SRC.forcing(N+1)/15
    error=F(2*unit*16**(B-1),Q)+cap*F(16)**(2*B-1-N)
    # Full native primary and defect differences use only the difference of raw rails.
    differ=[];prior=None
    for n in range(s,2*B):
        shift=16**(n-s)*delta;U=raw[n]["raw"];d=same_force_compare(U,shift)
        assert mod19(shift,k)==0 and all(T.depth(shift,p)==0 for p in P)
        d["angular_difference_k"]=mod19(shift-d["winding_difference"],k)
        assert d["absolute_difference"]==0
        if prior:
            dv=d["winding_difference"]-16*prior["winding_difference"]
            if d["angular_difference"]==prior["angular_difference"]==0:
                assert dv==0
            assert abs(dv)<=16
        d["n"]=n
        differ.append(d);prior=d
    assert (delta/16).denominator%2==0
    return dict(B=B,k=k,clock=clock,Q_bits=Q.bit_length(),delta=delta,error=error,
                lower=HC.CC.periodic_counter(clock)["coefficient_modulus_lower"],
                absolute_matches=B,angular_matches=sum(d["angular_difference_k"]==0 for d in differ),
                predecessor_rejected=True,differences=differ)

def required_depth(L):
    if L<1:raise ValueError("positive block")
    k=1
    while 19**k<16**L:k+=1
    return k

def word_from_endpoints(x,s,L,k):
    """Exact completed BBP word from two defect endpoints + weighted actual injection."""
    if s<0 or L<1 or s+L>len(x["ledger"]) or 19**k<16**L:raise ValueError("aperture")
    rs=[r["records"]["P"] for r in x["ledger"]]
    q=19**k
    if any("completed_point" not in r or r["completed_point"]["formal19_depth"]<k for r in rs[max(0,s-1):s+L]):raise ValueError("unresolved completion or insufficient report depth")
    start=rs[s-1]["completed_defect"]%q if s else 0
    end=rs[s+L-1]["completed_defect"]%q
    block=rs[s:s+L]
    inject=0;direct=0
    for r in block:
        inject=(16*inject+mod19(r["integral_force"],k)+sum(r["carries"]))%q
        direct=16*direct+r["analytic_transition"]["digit"]
    reconstructed=(pow(16,L,q)*start+inject-end)%q
    assert 0<=direct<16**L and reconstructed==direct
    return dict(start=s,length=L,depth=k,modulus=q,initial=start,terminal=end,transported_injection=inject,
                word=reconstructed,direct=direct)

def raw_cone(x,s,L):
    """Exact set of initial angular phases passing the same raw digit marks."""
    if s<0 or L<1 or s+L>len(x["ledger"]):raise ValueError("aperture")
    lo=F(0);hi=F(1);force=F();digit=0
    for j,record in enumerate(x["ledger"][s:s+L],1):
        z=record["records"]["P"]
        force=16*force+z["raw_force"];digit=16*digit+z["transition"]
        lo=max(lo,F(digit-force,16**j));hi=min(hi,F(digit+1-force,16**j))
    origin=x["vertices"][s]["P"]%1
    assert lo<=origin<hi and hi-lo<=F(1,16**L)
    return dict(start=s,length=L,lo=lo,hi=hi,width=hi-lo,actual=origin)

def word_target(L,k):
    q=19**k;N=16**L;m,r=divmod(N,q)
    return dict(length=L,depth=k,modulus=q,word_count=N,each_base=F(m,N),
                first_r_extra=r,increment=F(1,N))

def comparison_apertures(differences,L,k=1):
    """Every all-matching angular defect block forces phase proximity at its beginning."""
    B=len(differences)
    if not 1<=L<B:raise ValueError("lag scope")
    good=bad=0;max_error=F()
    for i in range(B-L):
        block=differences[i:i+L+1]
        assert all(z["absolute_difference"]==0 for z in block)
        if all(z["angular_difference_k"]%(19**k)==0 for z in block):
            good+=1
            e=abs(block[0]["phase_difference"])
            assert e< F(1,16**L)
            max_error=max(max_error,e)
        else:bad+=1
    errors=sum(z["angular_difference_k"]%(19**k)!=0 for z in differences)
    assert bad<=min(B-L,(L+1)*errors)
    energy_error=F(49,16**(2*L))+4*F(bad+L,B) # h=1, include last L
    return dict(L=L,depth=k,good=good,bad=bad,mismatch=errors,
                max_phase_error=max_error,unit_phase_L2_squared_bound=energy_error)

def seam_control():
    """Synthetic positive seam controls satisfying G'=16G, not native source rows."""
    r=F(1,100);Tnew=F(1,100);Told=(r+Tnew)/16
    out=[]
    for Uold in (F(1599,1600),F(197,3200),F(1,10)):
        Unew=16*Uold+r
        G=16*(Uold+Told);assert G==Unew+Tnew
        v=floor(Unew)-16*floor(Uold)
        prev=floor(Uold+Told)-floor(Uold);nxt=floor(G)-floor(Unew)
        d=floor(G)-16*floor(Uold+Told)
        assert d==v+nxt-16*prev and 0<=d<16
        out.append(dict(Uold=Uold,Unew=Unew,r=r,Told=Told,Tnew=Tnew,raw=v,
                        old_seam=prev,new_seam=nxt,completed=d))
    assert out[0]["raw"]==16 and out[0]["old_seam"]==1
    assert out[1]["new_seam"]==1 and out[1]["old_seam"]==0
    return out
