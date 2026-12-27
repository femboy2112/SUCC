"""Executed-clock tail debt and local residue reads on an authentic Newton history.

No future rail is counted as executed. All finite certificates use integers or
exact fractions; limiting distribution statements are separate paper theorems.
"""
from collections import Counter
from fractions import Fraction as F
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
spec=spec_from_file_location("debiti_observer",
    HERE.parent/"principia_indistinguibilitatis_causalis/observer.py")
O=module_from_spec(spec);sys.modules[spec.name]=O;spec.loader.exec_module(O)
N,D,R=O.N,O.D,O.R


def actual_history(h,depth,verify=False):
    """Original canonical source, contiguous odd-step blocks, all carry retained."""
    if type(depth) is not int or depth<1:
        raise ValueError("positive number of completed discharges")
    v=R.rail(h)
    if v["c"]:
        raise ValueError("canonical head")
    fs=O.native_history(h,depth,verify=verify)
    x=head=h
    J=RR=Aout=0;P=F(1);ordinary=F(1)
    rows=[]
    for i,f in enumerate(fs[1:]):
        e=R.transition(head)
        phase=R.rail(x)
        assert phase["head"]==head
        ell=phase["a"];r=e["r"];y=e["y"]
        assert ell==e["L"]-phase["c"]
        assert ell==(v["L"] if i==0 else rows[-1]["next_a"])
        # Fixed-source past-funded real length credit before this block.
        assert F(x+1)==F(h+1)*F(3,2)**J*F(1,2**RR)*P
        assert 2**ell<=x+1
        assert (2**r*y+1)==F(3,2)**ell*(x+1)
        p=F(y+1,y+F(1,2**r))
        o=F(x+1,x)*F(2**r*y,2**r*y+1)
        assert 1<p<=1+F(1,y) and 1<o<=1+F(1,x)
        # Actual unshifted carry product, independently cross-related.
        assert F(y,x)==F(3,2)**ell*F(1,2**r)*o
        qres,m=O.native_cell(f)
        assert f["marks"][-1]==D.Mark(r,e["a_next"],e["c_next"],e["u_next"]%6)
        J+=ell; RR+=r; Aout+=e["a_next"]; P*=p; ordinary*=o
        assert J==Aout+v["L"]-e["a_next"]
        assert f["S"]==J-e["c_next"]
        assert F(y+1,h+1)==F(3,2)**J*F(1,2**RR)*P
        assert F(y,h)==F(3,2)**J*F(1,2**RR)*ordinary
        rows.append(dict(start=x,end=y,head=head,next_head=e["h_next"],
                         ell=ell,r=r,phase=phase["c"],next_a=e["a_next"],next_c=e["c_next"],
                         J=J,R=RR,A_out=Aout,S=f["S"],H=f["H"],V=f["V"],
                         q_residue=qres,q_modulus=m,carry=f["C"],
                         p=p,ordinary_p=o))
        x=y;head=e["h_next"]
    B=O.carry_ceiling(P)
    arrivals=[z["end"] for z in rows]
    distinct=len(set(arrivals))==depth
    floor=min(arrivals)
    square_bound=None
    if distinct and floor>=3:
        square_bound=F(floor+2*depth-1,floor-1)
        assert P*P<=square_bound
        if depth>=140:
            assert B<=depth//20
    if verify:
        # Independent signed seams and full Gamma/Talisman path, not just head labels.
        old=R.history(h,depth,marked=True)
        assert old["A"]==J and old["R"]==RR and old["S"]==rows[-1]["S"]
        assert old["common"]==x and old["carry_product"]==P
        assert old["actual"]==tuple(k for z in rows for k in (1,)*(z["ell"]-1)+(z["r"]+1,))
    return dict(h=h,depth=depth,rows=rows,J=J,R=RR,A_out=Aout,end=x,head_end=head,
                carry_product=P,ordinary_product=ordinary,carry_ceiling=B,
                distinct_arrivals=distinct,floor=floor,square_bound=square_bound)


def clipped_tv(values,cut):
    """Empirical clipped rank law vs clipped Geom(1/2), exact discrete TV."""
    if type(cut) is not int or cut<1 or not values:
        raise ValueError("positive cut and population")
    cnt=Counter(min(x,cut) for x in values)
    n=len(values)
    return sum(abs(F(cnt[k],n)-F(1,2**(k if k<cut else cut-1)))
               for k in range(1,cut+1))/2


def witness(history,cut=4,p=17,q=10):
    """Finite executed-clock tail inequality and sufficient descent gate."""
    if (any(type(x) is not int or x<1 for x in (cut,p,q)) or
        3**p>2**(p+q)):
        raise ValueError("positive cut and rational lower slope")
    rows=history["rows"];n=history["depth"]
    ls=[z["ell"] for z in rows];rs=[z["r"] for z in rows]
    J=history["J"];B=history["carry_ceiling"]
    C=sum(min(a,cut) for a in ls);Rc=sum(min(r,cut) for r in rs)
    T=J-C; assert T==sum(max(a-cut,0) for a in ls)
    debt=F(p*Rc-q*(C+B),q)
    if history["end"]>=history["h"]:
        assert T>=debt
    direct=p*Rc>q*(J+B)
    if direct:
        assert history["end"]<history["h"]
    tv_a=clipped_tv(ls,cut);tv_r=clipped_tv(rs,cut)
    run=F(T,J);run_ref=F(1,2**cut);run_gap=abs(run-run_ref)
    # Use the fixed proven constants only at their declared cut/slope.
    camouflage=(cut==4 and (p,q)==(17,10) and
                F(B,n)<=F(1,20) and max(tv_a,tv_r,run_gap)<=F(1,10))
    if camouflage:
        assert direct and history["head_end"]<history["h"]
    return dict(cut=cut,J=J,R=history["R"],depth=n,clipped_length=C,clipped_r=Rc,
                tail=T,required_tail=max(F(0),debt),B=B,
                fraction=run,reference_fraction=run_ref,
                tv_expansion=tv_a,tv_discharge=tv_r,run_gap=run_gap,
                endpoint_non_descent=history["end"]>=history["h"],
                exact_descent_certificate=direct,joint_camouflage_gate=camouflage)


def local_residue(labels,b):
    """Read x mod 2^b from enough actual odd valuations; otherwise unavailable.

    2^K*x_end = 3^j*x + C with x_end odd. Newton inverse uses only the supplied
    chronological labels; no later endpoint or carried state is supplied.
    """
    if type(b) is not int or b<1:
        raise ValueError("positive source-port depth")
    if b==1:return 1
    mod=2**b;K=C=j=0
    for k in labels:
        if type(k) is not int or k<1:
            raise ValueError("actual positive valuations")
        C=(3*C+pow(2,K,mod))%mod
        K+=k;j+=1
        if K>=b-1:
            A=pow(3,j,mod)
            inv,_=N.newton_inverse(A,2,b)
            z=((pow(2,K,mod)-C)*inv)%mod
            assert z%2 and (A*z+C-pow(2,K,mod))%mod==0
            return z
    return None


def suffix_labels(blocks,i,d,cap):
    """At most cap labels from actual suffix of block i; no future beyond list."""
    out=[];remain=d
    while i<len(blocks) and len(out)<cap:
        ell,r=blocks[i]
        assert 1<=remain<=ell
        take=min(remain-1,cap-len(out))
        out.extend([1]*take)
        if len(out)==cap:break
        assert take==remain-1
        out.append(r+1)
        i+=1
        if i<len(blocks):remain=blocks[i][0]
    return tuple(out)


def residue_census(blocks,b):
    """Compressed finite 2-adic read: deep positions are -1, edge reads local.

    A block is (executed length, discharge excess), not an arbitrary head jump.
    Undecodable terminal positions are explicitly censored; never inferred.
    This symbolic reader also accepts synthetic block controls, not evidence of
    realizability unless the block word comes from actual_history.
    """
    if type(b) is not int or b<1 or not blocks:
        raise ValueError("nonempty block list and positive depth")
    if any(type(ell) is not int or type(r) is not int or min(ell,r)<1 for ell,r in blocks):
        raise ValueError("positive actual rank pairs")
    cnt=Counter();unknown=0;J=sum(ell for ell,_ in blocks);minus=2**b-1
    for i,(ell,r) in enumerate(blocks):
        cnt[minus]+=max(0,ell-b+1)
        for d in range(1,min(ell,b-1)+1):
            z=local_residue(suffix_labels(blocks,i,d,b-1),b)
            if z is None:unknown+=1
            else:
                assert z!=minus
                cnt[z]+=1
    assert sum(cnt.values())+unknown==J and unknown<=b-1
    assert cnt[minus]==sum(max(0,ell-b+1) for ell,_ in blocks)
    return dict(counts=dict(sorted((z,k) for z,k in cnt.items() if k)),
                unknown=unknown,J=J,minus_one=cnt[minus])


def joint_deep_census(history,b,c):
    """Exact 2/3-adic -1 occupation from actual within-rail depth transport.

    b>=1 binary depth, c>=0 ternary depth. No endpoint after the horizon.
    """
    if type(b) is not int or b<1 or type(c) is not int or c<0:
        raise ValueError("native port depths")
    rows=history["rows"];J=history["J"]
    deep=sum(max(0,z["ell"]-b+1) for z in rows)
    joint=sum(max(0,z["ell"]-b+1-max(0,c-z["phase"])) for z in rows)
    segments=sum(z["ell"]>=b for z in rows)
    assert 0<=deep-joint<=c*segments
    assert b*segments<=J
    return dict(J=J,b=b,c=c,binary=deep,joint=joint,
                lost=deep-joint,segments=segments,loss_bound=F(c,b),
                # log2 of this rational is the exact total positive phase carry.
                phase_carry_product=history["ordinary_product"])


def reference_lift(L,sigma,depth,rng):
    """Sample finite reference *marks*, then construct one exact positive lift.

    This is a synthetic source design, not the sampling law of fixed-source time.
    """
    f=D.cylinder(L,sigma,())
    def geo():
        a=1
        while not rng.getrandbits(1):a+=1
        return a
    for _ in range(depth):
        r,a=geo(),geo()
        z=N.refine(f,r,a)
        if z["record"]:
            g=0
            while rng.randrange(3)==0:g+=1
            f=N.lift_record(f,z,g,rng.choice((1,5)))["child"]
        else:f=z["child"]
    h=(f["U"]+f["M"])*2**L-1
    return h,f
