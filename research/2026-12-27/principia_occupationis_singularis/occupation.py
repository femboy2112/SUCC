"""Fixed-source Newton reserve, two occupation measures, and dual-pole flux.

Exact finite calculations only. Raw time and normalized Gamma carry charge
are different measures. Conditional occupation-limit theorems live in README.
"""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import sys

HERE=Path(__file__).resolve().parent
spec=spec_from_file_location("occ_debiti",HERE.parent/"principia_debiti_caudalis/tail_debt.py")
DC=module_from_spec(spec);sys.modules[spec.name]=DC;spec.loader.exec_module(DC)
O,N,D,R=DC.O,DC.N,DC.D,DC.R


def source_reserve(h,n,verify=False):
    """Actual original-source quotient and carry-funded precision accounting."""
    hist=DC.actual_history(h,n,verify)
    v=R.rail(h);u0=v["u"];sigma=u0%6
    original_q=(u0-sigma)//6
    q=original_q;m=1;residue=0;P=Q=1;C=V=0
    funded=0;funded_ell=v["L"];prev_paid_a=v["L"];rows=[]
    for z in hist["rows"]:
        r=z["r"];a=z["next_a"];c=z["next_c"];L=z["ell"]+z["phase"]
        # Recover exactly the mixed-radix change of conditional quotient.
        mm=z["q_modulus"];rr=z["q_residue"]
        K,rem=divmod(mm,m);assert not rem and K>=2**(r+a)
        digit,rem=divmod(rr-residue,m);assert not rem and 0<=digit<K
        qq,rem=divmod(q-digit,K);assert not rem and qq>=0
        assert qq==q//K==original_q//mm
        b=q.bit_length();bp=qq.bit_length()
        # Accounting convention: binary discharge rank first, then expansion.
        paid_r=min(r,b);paid_a=min(a,max(0,b-r));paid=paid_r+paid_a
        assert paid==min(r+a,b)<=b-bp
        funded+=paid
        funded_ell+=paid_a
        # Exact Gamma affine numerator, no omitted carry or rounding.
        C=3**L*C+P*(2**r-1);Q*=3**L
        P*=2**(r+a)*3**c;V+=r+a
        num=Q*u0+C
        assert C==z["carry"] and V==z["V"]
        assert num==P*R.rail(z["next_head"])["u"]
        assert R.valuation(num,2)==V
        rows.append(dict(q_before=q,q_after=qq,bits_before=b,bits_after=bp,
            radix=K,digit=digit,r=r,a=a,funded_r=paid_r,funded_a=paid_a,
            carry_precision=r+a-paid,executed_ell=z["ell"],
            executed_funded=prev_paid_a,executed_carry=z["ell"]-prev_paid_a,
            P=P,Q=Q,C=C,V=V,source_numerator=num))
        prev_paid_a=paid_a
        q,m,residue=qq,mm,rr
    assert funded<=original_q.bit_length()
    executed_paid=sum(z["executed_funded"] for z in rows)
    assert executed_paid==funded_ell-prev_paid_a<=v["L"]+original_q.bit_length()
    return dict(h=h,n=n,initial_q=original_q,initial_bits=original_q.bit_length(),
                L0=v["L"],rows=rows,funded=funded,carry_precision=V-funded,
                executed_funded=executed_paid,executed_carry=hist["J"]-executed_paid,
                q_final=q,history=hist)


def geo_sum(start,count):
    if count<=0:return F(0)
    return F(2,3)**start*3*(1-F(2,3)**count)


def reserve_occupation(history,b,c):
    """Exact raw time and normalized positive Gamma charge on joint deep cell.

    Also exact raw discharge impulse and reserve-weighted impulse at -1/3 mod 2^b.
    The normalized impulse is a finite measure, not necessarily a probability.
    """
    if type(b) is not int or b<1 or type(c) is not int or c<0:
        raise ValueError("positive binary and nonnegative ternary depth")
    g=F(1);total=deep_weight=impulse_weight=all_impulse_weight=F(0)
    deep_raw=impulse_raw=0;max_x=history["h"];J=history["J"]
    for z in history["rows"]:
        ell,r,phase=z["ell"],z["r"],z["phase"]
        total+=g*geo_sum(0,ell)
        lo=max(0,c-phase);hi=ell-b
        count=max(0,hi-lo+1)
        deep_raw+=count;deep_weight+=g*geo_sum(lo,count)
        t1=F(z["start"]+1)*F(3,2)**(ell-1)
        assert t1.denominator==1
        t=t1.numerator-1;max_x=max(max_x,t)
        assert R.valuation(3*t+1,2)==r+1
        v=g*F(2,3)**(ell-1)*r;all_impulse_weight+=v
        if r+1>=b:
            impulse_raw+=r;impulse_weight+=v
            assert (3*t+1)%2**b==0
        g*=F(2,3)**ell*2**r
    A=history["ordinary_product"]
    assert total==3*history["h"]*(A-1)
    assert g==F(2,3)**J*2**history["R"]==F(history["h"],history["end"])*A
    assert deep_raw==DC.joint_deep_census(history,b,c)["joint"]
    return dict(J=J,b=b,c=c,weight=total,deep_raw=deep_raw,deep_weight=deep_weight,
                raw_mass=F(deep_raw,J),charge_mass=deep_weight/total,
                discharge_impulse_raw=impulse_raw,discharge_mass=F(impulse_raw,J),
                charge_impulse=impulse_weight/total,
                all_charge_impulse=all_impulse_weight/total,
                excess_charge=A-1,max_x=max_x,next_weight=g)


def rc_constants():
    """Exact comparisons in the pinned RC-07b origin occupancy proof."""
    return (3**17<2**27 and F(4,85)-F(1,25)>F(1,256)
            and F(21,340)-F(1,25)>F(1,256)
            and F(5,4)**40/F(3,2)**24<F(1,2)
            and 2**256<128**40 and F(64,63)**40<2)


def rc_carry_ceiling(floor):
    """Uniform shifted carry ceiling conditional on RC equal-time separation.

    Uses the dyadic shell bound, not a claim that a finite distinct prefix
    is equal-time-separated forever.
    """
    if type(floor) is not int or floor<1:
        raise ValueError("positive source floor")
    L=floor.bit_length()-1
    K=F(384 if L>=255 else 16384,2**(L//40))
    # ln(3/2)>1/3, so log_(3/2)(D) <= 3*K.
    z=3*K
    return (z.numerator+z.denominator-1)//z.denominator


def deep_reciprocal_bound(modulus):
    """Uniform bound for equal-time-separated set in x=-1 mod modulus.

    RC-07b origin sparsity at high dyadic shells; exact lattice sum below.
    This is NOT valid on a multiset of repeated orbit occurrences.
    """
    if type(modulus) is not int or modulus<2:
        raise ValueError("depth modulus >=2")
    b=(modulus-1).bit_length()
    assert rc_constants()
    return F(16386+80*b,modulus)


def discharge_reciprocal_bound(depth):
    """Uniform sum r/x for distinct equal-time-separated x at discharge pole."""
    if type(depth) is not int or depth<1:
        raise ValueError("positive binary depth")
    L=40*depth;D0=2**depth
    low=6*(L+2)*(L+3)
    high=256*(64*(L+3)+4096)
    return F(low+high,D0)


def charge_bounds(history,b,c):
    """Bound formulas conditional on equal-time separation, not inferred from finite replay."""
    A=history["ordinary_product"]
    factor=A/(3*(A-1))
    source_factor=F(history["h"])+F(1,3)
    assert factor<=source_factor
    return dict(joint=min(F(1),factor*deep_reciprocal_bound(2**b*3**c)),
                joint_source_uniform=min(F(1),source_factor*deep_reciprocal_bound(2**b*3**c)),
                impulse=factor*discharge_reciprocal_bound(b),
                impulse_source_uniform=source_factor*discharge_reciprocal_bound(b))


def adaptive_gate(history):
    """Height-priced obstruction to arbitrarily accurate macro camouflage."""
    n=history["depth"];J=history["J"];B=history["carry_ceiling"]
    ls=[z["ell"] for z in history["rows"]];rs=[z["r"] for z in history["rows"]]
    Lmax=max(ls);m=(Lmax-1).bit_length()+2
    Rc=sum(min(r,4) for r in rs);C=sum(min(a,m) for a in ls)
    long=sum(a>m for a in ls)
    T=J-C
    assert T<=Lmax*long
    # Longest completed rail has this archived pre-discharge height.
    peak=max((F(z["start"]+1)*F(3,2)**(z["ell"]-1) for z in history["rows"]))
    assert peak>=2*3**(Lmax-1)
    assert peak<=F(history["h"]+1)*F(3,2)**(J-1)
    counts=Counter(ls)
    tv=1-sum(min(F(k,n),F(1,2**a)) for a,k in counts.items())
    precondition=F(Rc,n)>=F(7,4) and F(B,n)<=F(1,20)
    high_clipped=F(C,n)>F(17,8)
    tail_gap=F(long,n)-F(1,2**m)
    small_long=tail_gap<F(11,20*Lmax)
    new_gate=precondition and not high_clipped and small_long
    if precondition and history["end"]>=history["h"]:
        assert F(J,n)>=F(117,40)
        assert Lmax>1 and tv>=F(37,40*(Lmax-1))
        assert high_clipped or not small_long
    if new_gate:
        assert history["end"]<history["h"]
    return dict(n=n,J=J,Lmax=Lmax,cut=m,peak=int(peak-1),
                full_length_tv=tv,clipped_mean=F(C,n),clipped_r4=F(Rc,n),
                long_count=long,tail_gap=tail_gap,tail_gap_threshold=F(11,20*Lmax),
                precondition=precondition,high_clipped=high_clipped,
                adaptive_descent=new_gate,endpoint_non_descent=history["end"]>=history["h"])


def flux(history):
    """Exact rational data for logarithmic balance beta-eta-growth=delta-carry."""
    n=history["depth"];J=history["J"];Rsum=history["R"]
    beta=1-F(2*n,J);eta=F(Rsum-2*n,J);A=history["ordinary_product"]
    # log2(end/h) = J log2(3/2) - Rsum + log2(A).
    assert F(history["end"],history["h"])==F(3,2)**J*F(1,2**Rsum)*A
    assert beta-eta==1-F(Rsum,J)
    return dict(beta_proxy=beta,eta_proxy=eta,actual_rate=F(Rsum,J),
                growth_ratio=F(history["end"],history["h"]),carry=A,J=J)


def zero_quotient_recharge(a):
    """Construct q=0, unit 5, r=1, arbitrarily prescribed next a>=2.

    Explicit exponent lifting in the cyclic subgroup generated by 3.
    Source changes with a. This refutes a uniform cap from residual q=0,
    not a fixed-source infinite-time bound.
    """
    if type(a) is not int or a<2:
        raise ValueError("target expansion rank >=2")
    k=a+1
    L=1 # 5*3+1 divisible by 2^3; L odd.
    for j in range(3,k):
        if (5*pow(3,L,2**(j+1))+1)%2**(j+1):
            L+=2**(j-2)
        assert (5*pow(3,L,2**(j+1))+1)%2**(j+1)==0
    if (5*pow(3,L,2**(k+1))+1)%2**(k+1)==0:
        L+=2**(k-2)
    # Full period modulo 2^(k+1) preserves exact valuation and expansion.
    L+=2**(k-1)
    assert L%2 and L>=3
    assert (5*pow(3,L,2**(k+1))+1)%2**(k+1)==2**k
    h=5*2**L-1
    e=R.transition(h)
    assert (e["r"],e["a_next"],e["c_next"])==(1,a,0)
    assert e["y"]>h and e["h_next"]==e["y"]
    f=D.cylinder(L,5,())
    assert f["U"]==5
    z=N.refine(f,1,a)
    assert not z["record"] and z["q0"]==0
    return dict(a=a,L=L,h=h,source_bits=h.bit_length(),next=e["y"],
                next_rank=e["a_next"],initial_q=0)
