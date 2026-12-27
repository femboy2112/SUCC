"""Exact zero-origin chronological compensation and finite fiber instruments.

No randomly assigned source, no numerical pi input; the finite candidate
counting instruments are separate from the selected geometric audit.
"""
import hashlib
import importlib.util
import json
import math
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT))
if hasattr(sys,"set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)
sp=importlib.util.spec_from_file_location("pc",HERE.parent/"principia_capacitatis_complementariae"/"probe.py")
pc=importlib.util.module_from_spec(sp)
sp.loader.exec_module(pc)
pa,cs,b=pc.pa,pc.cs,16
from observational_succ.duck_bbp import forcing,tail_interval


def packet(J,primes):
    p1=[p for p in primes if p>5 and p%4==1 and 2*(J+1)<p<=8*J]
    p3=[p for p in primes if p>5 and p%4==3 and 3*p>8*J+6 and p<=4*J]
    return {**{p:F(1,4*p) for p in p1},**{p:F(-1,8*p) for p in p3}}


def signed_marks(J,bank):
    marks=[]
    for p,x in sorted(bank.items()):
        if p%4==1:
            t,c=pa.birth(p)
        else:
            t,c=(p+1)//4,F(-1,2)
        c=F(c)
        raw=c.numerator*pow(c.denominator,-1,p)*pow(pow(b,t,p),-1,p)%p
        simplified=pow(4,-1,p) if p%4==1 else -pow(8,-1,p)%p
        assert raw==simplified and t<=J
        marks.append((p,t,c,raw,x))
    return marks


def native(B,k):
    assert B>=128 and k>=1
    m=b**k-1
    cuts=pa.cut_schedule(B,k)
    J0,J1=cuts[B],cuts[-1]
    primes=pa.primes(8*J1+6)
    geo=pc.circle(4*B+2*B.bit_length()+16)
    gl,gh=geo["normalized"]
    assert m*b**(2*B)*(gh-gl)<F(1,B*B)
    # Raw envelope and dyadic primary are upstream modular inputs.
    # All real direct BBP prefix sums are audited only AFTER reconstruction.
    L=1
    selected={}
    for J in range(1,J1+1):
        L=math.lcm(L,8*J-7,2*J-1,8*J-3,4*J-1)
        if J<J0: continue
        rawL=math.lcm(L,15*(8*J+1),15*(2*J+1),15*(8*J+5),15*(4*J+3))
        bank=packet(J,primes)
        P=math.prod(bank)
        E=rawL//P
        assert rawL==P*E and math.gcd(P,E)==1
        marks=signed_marks(J,bank)
        dyadic=pc.dyadic(J)
        base=(dyadic+sum((F(z[3],z[0]) for z in marks),F()))%1
        delta=forcing(J+1)/F(15*b**J)
        c1,c2=cs.correction(J)
        screen=[gl+delta*max(F(),c1-c2),gh+delta*min(F(1),c1)]
        indices=pc.lattice_interval(*screen,base,E)
        assert indices[0]==indices[1]
        value=base+F(indices[0],E)
        S=sum(bank.values(),F())
        C=value-S
        for p,_,_,r,_ in marks:
            assert C.denominator%p and pa.primary(value,p)==r
        selected[J]=dict(J=J,L=rawL,P=P,E=E,bank=bank,marks=marks,base=base,
                         dyadic=dyadic,delta=delta,gamma=[c1,c2],screen=screen,
                         index=indices[0],raw=value,S=S,C=C)
    # Separate literal zero-source replay and independent deep enclosure.
    A=F()
    lanes=[]
    for J in range(1,J1+2):
        raw=[F(w,8*(J-1)+off) for off,w in ((1,4),(4,-2),(5,-1),(6,-1))]
        assert sum(raw)==forcing(J)
        A+=sum(raw)/b**J
        lanes.append(raw)
        if J in selected:
            assert A+selected[J]["delta"]==selected[J]["raw"]
    aa,az=tail_interval(0,2*B+2*B.bit_length()+24)
    assert gl<=aa<=az<=gh
    rows=[]
    for j in range(B,2*B):
        z=selected[cuts[j]]
        rawx=m*b**j*z["raw"]
        rawu=m*b**j*z["S"]
        rawv=m*b**j*z["C"]
        assert rawu+rawv==rawx
        a0,a1=m*b**j*(z["raw"]-gh),m*b**j*(z["raw"]-gl)
        assert 0<=a0<=a1<F(1024,B)
        gamma1,gamma2=z["gamma"]
        lo=z["raw"]-z["delta"]*min(F(1),gamma1)
        hi=z["raw"]-z["delta"]*max(F(),gamma1-gamma2)
        assert lo<=aa<=az<=hi
        rho=F(1,cs.power_floor(B)[1])
        flags=[]; gflags=[]
        for i in range(B,j):
            q=m*(b**j-b**i)
            c,p=cs.contacts(q*lo,q*hi,rho)
            gc,gp=cs.contacts(q*gl,q*gh,rho)
            assert c<=gc<=gp<=p
            flags.append("1" if c else "?" if p else "0")
            gflags.append("1" if gc else "?" if gp else "0")
        rows.append(dict(j=j,J=cuts[j],raw=rawx,primary=rawu,complement=rawv,
                         winding=[cs.floor(x) for x in (rawx,rawu,rawv)],
                         geometric_defect=[a0,a1],flags="".join(flags),
                         geometry_flags="".join(gflags)))
    edges=[]; event_debt=F(); total_debt=F(); switch_count=0
    for x,y in zip(rows,rows[1:]):
        J,Jp=x["J"],y["J"]
        A0,A1=selected[J],selected[Jp]
        incoming=sorted(set(A1["bank"])-set(A0["bank"]))
        outgoing=sorted(set(A0["bank"])-set(A1["bank"]))
        Dp=y["primary"]-b*x["primary"]
        Dc=y["complement"]-b*x["complement"]
        D=y["raw"]-b*x["raw"]
        assert Jp-J in (0,1)
        g=(forcing(J+1)-forcing(J+2))/15 if Jp>J else F()
        literal=-m*b**(x["j"]-J)*g
        assert Dp==m*b**y["j"]*(sum((A1["bank"][p] for p in incoming),F())-
                                      sum((A0["bank"][p] for p in outgoing),F()))
        assert Dp+Dc==D==literal
        # Exact integer transport of the selected residual index.
        Gstep=math.gcd(A0["E"],A1["E"])
        a,c=A0["E"]//Gstep,A1["E"]//Gstep
        index_carry=Gstep*a*c*(-g/b**(J+1)-A1["base"]+A0["base"])
        assert index_carry.denominator==1
        assert a*A1["index"]-c*A0["index"]==index_carry
        assert (index_carry+c*A0["index"])/a==A1["index"]
        assert (-c*A0["index"]-index_carry).denominator==1
        assert int(-c*A0["index"]-index_carry)%a==0
        assert -F(1024,B)<=D<=0
        event=bool(incoming or outgoing)
        if event:
            switch_count+=1
            event_debt-=D
        else:
            assert Dp==0
        total_debt-=D
        edges.append(dict(j=x["j"],J=J,Jnext=Jp,incoming=incoming,outgoing=outgoing,
                          primary_impulse=Dp,complement_impulse=Dc,net=D,
                          gamma=g,event=event,index_gcd=Gstep,index_carry=index_carry))
    assert event_debt<=F(1024*switch_count,B)
    assert total_debt<=1024
    terminal=selected[J1]
    E=terminal["E"]
    # Gamma-preserving common report shifts across ALL actual cuts.
    G=math.gcd(*(r["E"] for r in selected.values()))
    persistent_primes=[p for p in primes if p>5 and
                       ((p%4==1 and p<=2*(J0+1)) or
                        (p%4==3 and 3*p<=8*J0+6))]
    low_product=math.prod(persistent_primes)
    assert G%low_product==0 and selected[J0]["E"]%G==0
    # All common shifts are (1/G)Z; the entry geometry selects zero.
    src=selected[J0]
    c1,c2=src["gamma"]
    l=src["raw"]-src["delta"]*min(F(1),c1)
    u=src["raw"]-src["delta"]*max(F(),c1-c2)
    common_indices=pc.lattice_interval(gl-u,gh-l,F(),G)
    assert common_indices==[0,0]
    half=(B+1)//2
    common_alias=[alias_certificate(G,m,h,half) for h in (1,2,7,16)]
    assert all(z["pair_distinct"] and z["moment_order"]>=half for z in common_alias)
    # Harmonic multiplier and chronology start merely permute/repeat the
    # residual grid; do not infer cancellation at its selected index.
    alias=[alias_certificate(E,m,h,B) for h in (1,2,7,16)]
    for cert in alias:
        assert cert["single_distinct"] and cert["pair_distinct"] and cert["moment_order"]>=B
    ranks={key:math.prod(1+sum(c!="0" for c in row[key]) for row in rows)
           for key in ("flags","geometry_flags")}
    # A small actual short-window control: all packet-stable windows obey
    # the exact pulled-back signed force identity, retaining plateau cut.
    local=[]
    ell=max(1,cs.power_floor(B)[0]-1)
    for pos in range(len(rows)-ell):
        path=edges[pos:pos+ell]
        if any(z["event"] for z in path): continue
        left,right=rows[pos],rows[pos+ell]
        force=sum((b**(ell-1-t)*z["net"] for t,z in enumerate(path)),F())
        assert right["primary"]==b**ell*left["primary"]
        assert right["complement"]-b**ell*left["complement"]==force
        assert abs(force)<=F(1024*(b**ell-1),B*(b-1))
        local.append((left["j"],right["j"],force))
    ranks["certain"]=math.prod(1+row["flags"].count("1") for row in rows)
    ranks["geometry_certain"]=math.prod(1+row["geometry_flags"].count("1") for row in rows)
    # Certified geometry-only word depth; no claims if a seam is unresolved.
    L,M=cs.power_floor(B)
    Q=b*M
    grid_words=[]
    for i in range(B,2*B):
        l=cs.floor(Q*m*b**i*gl);h=cs.floor(Q*m*b**i*gh)
        grid_words.append([l%Q,h%Q])
    return dict(B=B,k=k,cuts=cuts[B:],geometry=geo,source_deep=[aa,az],literal_lanes=lanes,
                references=list(selected.values()),rows=rows,edges=edges,
                switch_count=switch_count,event_debt=event_debt,total_debt=total_debt,
                terminal_residual=E,alias=alias,ranks=ranks,Q=Q,grid_words=grid_words,local=local,local_length=ell,
                common_residual=G,common_persistent_primes=persistent_primes,
                common_low_product=low_product,common_entry_indices=common_indices,common_alias=common_alias)


def alias_certificate(E,m,h,B,radix=b):
    D=E//math.gcd(E,m*h)
    powers=[radix**i for i in range(B)]
    pair=[y-x for j,y in enumerate(powers) for x in powers[:j]]
    L=0
    while radix**L<=B: L+=1
    return dict(h=h,D=D,single_distinct=len({x%D for x in powers})==B,
                pair_distinct=len({x%D for x in pair})==len(pair),pairs=len(pair),
                moment_order=(D-1)//(2*powers[-1]),
                cylinder_depth=B-1+L,
                # Exact cylinder depth bound computed without a float.
                max_frequency=powers[-1])


def exact_moment(freq,r,D=None):
    """Integer Fourier coefficient of |sum e(f*x)|^(2r), direct convolution."""
    C=Counter({0:1})
    for _ in range(r):
        N=Counter()
        for a,c in C.items():
            for f in freq:
                N[(a+f)%D if D else a+f]+=c
        C=N
    return sum(c*c for c in C.values())


def toy():
    # Calibrate exact Haar/lattice identity, and conductor alias mutation.
    powers=[1,2,4,8,16,32]
    pairs=[y-x for j,y in enumerate(powers) for x in powers[:j]]
    D=521
    cert=[]
    for kind,freq in (("single",powers),("pair",pairs)):
        for r in (1,2,3,4):
            a=exact_moment(freq,r)
            c=exact_moment(freq,r,D)
            assert a==c
            cert.append(dict(kind=kind,r=r,haar=a,lattice=c))
    wrong=exact_moment(powers,1,3)
    assert wrong>exact_moment(powers,1)
    # Exact non-overlap cylinder count on a small alphabet at two origins.
    radix=2; B=8; L=3; Q=radix**L; depth=B-1+L; K=radix**depth
    E=2053
    def hit(x):
        words=[cs.floor(Q*(radix**i*x%1)) for i in range(B)]
        # one small cohort's high multiplicity event
        return max(Counter(words[::L]).values())>=2
    cylinders=[a for a in range(K) if hit(F(a,K))]
    samples=[]
    for offset in (F(),F(7,19)):
        count=sum(hit((offset+F(t,E))%1) for t in range(E))
        assert count<=len(cylinders)*(E//K+1)
        samples.append(dict(offset=offset,count=count))
    return dict(moment=cert,alias_mutation=wrong,coherent_index_zero=[len(powers),len(pairs)],cylinder_count=len(cylinders),depth=depth,E=E,
                sample_counts=samples)


def encode(obj):
    # Fraction dictionary keys are never used; integer bank keys stringify.
    return json.dumps(obj,default=str,sort_keys=True,separators=(",",":"))


def digest(obj):
    return hashlib.sha256(encode(obj).encode()).hexdigest()


def compact(full):
    """Losslessly replayable factorization from literal lanes and exact cuts.
    The full raw receipt is deterministic; hashes certify all expanded fields.
    No complementary phase has been replaced by a digest as an input:
    B_J, S_J and C_J are rational functions of the saved source and packet.
    """
    out=dict(scope=full["scope"],native=[],toy=full["toy"],full_sha256=digest(full))
    for d in full["native"]:
        z={k:v for k,v in d.items() if k not in ("references","rows","edges")}
        z["reference_indices"]=[dict(J=r["J"],E=r["E"],index=r["index"],
                                      packet=sorted(r["bank"]),sha256=digest(r)) for r in d["references"]]
        z["rows"]=[dict(j=r["j"],J=r["J"],flags=r["flags"],geometry_flags=r["geometry_flags"],
                         sha256=digest(r)) for r in d["rows"]]
        z["edges"]=[{**{k:v for k,v in r.items()
                         if k not in ("primary_impulse","complement_impulse","index_carry","index_gcd")},
                      "sha256":digest(r)} for r in d["edges"]]
        sample={0,len(d["references"])//2,len(d["references"])-1}
        z["raw_reference_anchors"]=[r for i,r in enumerate(d["references"]) if i in sample]
        sample={0,len(d["rows"])//2,len(d["rows"])-1}
        z["raw_row_anchors"]=[r for i,r in enumerate(d["rows"]) if i in sample]
        z["raw_edge_anchors"]=[r for i,r in enumerate(d["edges"]) if i in sample]
        z["full_sha256"]=digest(d)
        out["native"].append(z)
    return out


def run():
    return dict(scope="actual calibrated zero-origin transport and distinct finite fiber counting controls",
                native=[native(B,k) for B,k in ((128,1),(256,2),(193,3))],toy=toy())


if __name__=="__main__":
    data=run()
    print(encode(data if "--full" in sys.argv else compact(data)))
