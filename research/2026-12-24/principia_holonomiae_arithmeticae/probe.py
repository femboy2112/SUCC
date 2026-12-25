"""Exact deck/CRT, common-cover Fourier frame, and rational sector intervals.
Source from AP/CV/DLG/RTP. No random phases or numerical pi.
"""
from fractions import Fraction as F
from math import gcd,lcm,prod
from collections import Counter
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import json

B=16
SRC=Path(__file__).resolve().parents[1]/"principia_radicum_perturbatarum/probe.py"
SPEC=spec_from_file_location("rtp_source",SRC)
RTP=module_from_spec(SPEC); SPEC.loader.exec_module(RTP)
CV=RTP.CV; DLG=RTP.DLG; AP=RTP.AP

def crt(residues,moduli):
    M=prod(moduli)
    assert all(gcd(q,M//q)==1 for q in moduli)
    return sum(a*(M//q)*pow(M//q,-1,q) for a,q in zip(residues,moduli))%M

def cover(x,q):
    return (F(x)/q)%1

def fuse(gamma,marks):
    q=prod(m for m,_ in marks)
    return cover(gamma+crt([a for _,a in marks],[m for m,_ in marks]),q)

def order_b(p):
    x=B%p; d=1
    assert gcd(B,p)==1
    while x!=1:
        x=x*B%p;d+=1
    return d

def choose_bank(packet,T):
    """Greedy exact certificate: lcm period reaches T, no invented primes."""
    choices=sorted([(p,order_b(p)) for p,*_ in packet],key=lambda x:(-x[1],x[0]))
    d=1; chosen=[]
    while d<T:
        avail=[(p,o) for p,o in choices if lcm(d,o)>d]
        if not avail:raise ValueError("common packet order below requested window")
        p,o=max(avail,key=lambda v:(lcm(d,v[1]),-v[0]))
        chosen.append((p,o));d=lcm(d,o)
    return chosen,d

def common_frame(k,j,T,require_coupled=False):
    n=AP.Native(k,j+T-1)
    packet=CV.protected(n.cut[j],n.cut[j+T-1])
    packet=[row for row in packet if (B-1)*n.m%row[0]]
    available=[row for row in packet if order_b(row[0])<T] if require_coupled else packet
    chosen,period=choose_bank(available,T)
    if require_coupled:assert len(chosen)>1 and all(o<T for _,o in chosen)
    q=prod(p for p,_ in chosen)
    raw=n.om[j:j+T]; gam=n.gam[j:j+T]
    W=n.W[j:j+T]
    D=lcm(*(v.denominator for v in raw))
    assert all(D%p==0 and D%(p*p)!=0 for p,_ in chosen)
    # D*x is integer. These are the actual Fourier addresses of the lift fibre.
    ints=[int(D*x) for x in raw]
    assert all(D*x==a for x,a in zip(raw,ints))
    addr=[a%q for a in ints]
    assert len(set(addr))==T
    assert gcd(addr[0],q)==1
    assert all(a==addr[0]*pow(B,r,q)%q for r,a in enumerate(addr))
    lifted=[cover(x,q) for x in raw]
    M=lcm(*(x.denominator for x in lifted))
    assert M==D*q
    for r in range(T):
        for s in range(r+1,T):
            delta=lifted[s]-lifted[r]
            # Native old marker survived, and lifting amplified it one power.
            survivors=[p for p,_ in chosen if (ints[s]-ints[r])%p]
            assert survivors
            assert all(delta.denominator%(p*p)==0 for p in survivors)
            assert (D*delta)%1==F((addr[s]-addr[r])%q,q)
            # Complete additive fibre sum is zero by nonzero residue.
            assert (addr[s]-addr[r])%q!=0
            # Primitive full-unit mean also zero: Ramanujan factor p^2, numerator unit.
            assert any(M%(p*p)==0 and M%(p**3)!=0 and int(M*delta)%p for p in survivors)
    # Explicit complete DFT histogram for modest actual q; otherwise
    # exact injectivity is the symbolic geometric-sum certificate.
    small_hist=None
    if q<=20000:
        small_hist=dict(sorted(Counter(addr).items()))
    return {"k":k,"start":j,"count":T,"cut0":n.cut[j],"cut1":n.cut[j+T-1],
            "packet":[list(v) for v in packet],"require_coupled":require_coupled,"chosen":[list(v) for v in chosen],
            "q":str(q),"order":period,"D":str(D),"M":str(M),
            "addresses":addr,"tagged_root_rows":[{"j":j+r,"raw":str(x),"gamma":str(gam[r]),"deck":str(W[r]),"lift":str(lifted[r])} for r,x in enumerate(raw)],
            "edge_marks":n.edges[j:j+T-1],"frame_diag":"1/T",
            "conditional_fibre_offdiag_zero":True,"primitive_unit_offdiag_zero":True,
            "address_histogram_if_small":small_hist}

def native_cover_window(k,j,t,moduli=(2,4,8,16,27,25,49,144,675)):
    n=AP.Native(k,j+t)
    rows=[]
    for r in range(j,j+t+1):
        x=n.om[r]; w=n.W[r]; g=n.gam[r]
        cv={q:cover(x,q) for q in moduli}
        assert x==w+g
        # Local prime power gluing of shared base and deck, and Bezout phases.
        for q1,q2 in ((16,27),(25,49),(8,25),(27,25)):
            v=fuse(g,[(q1,w%q1),(q2,w%q2)])
            assert v==cover(x,q1*q2)
            u=pow(q2,-1,q1); z=(1-u*q2)//q1
            assert (u*cover(x,q1)+z*cover(x,q2))%1==v
        for q in moduli:
            assert (q*cv[q])%1==g
            if r<j+t:
                f=n.kicks[r]; wstep=n.w[r]
                y=n.om[r+1]; gnext=n.gam[r+1]
                assert (B*cv[q]-f/q)%1==cover(y,q)
                assert (B*cover(g,q)-(f+wstep)/q)%1==cover(gnext,q)
                # Inverse from higher cover, preserving the full tagged force.
                assert (cover(y,B*q)+f/(B*q))%1==cover(x,q)
                # At fixed base, deck transition has exact kernel gcd.
                want=(n.W[r+1])%q
                supplied=[d for d in range(q) if (B*d+wstep)%q==want]
                assert len(supplied)==gcd(B,q) and w%q in supplied
        rows.append({"j":r,"raw":str(x),"deck":str(w),"gamma":str(g),
                     "covers":{str(q):str(v) for q,v in cv.items()},
                     "deck_residues":{str(q):w%q for q in moduli}})
    A=DLG.chart(n.kicks[j:j+t],1)
    for q in moduli:
        assert (cover(n.om[j+t],B**t*q)+A/(B**t*q))%1==cover(n.om[j],q)
    # Actual lag prime-power orders at every tested p^a; source keeps raw integers.
    lag=n.om[j+t]-n.om[j]
    births=DLG.first_birth_packets(n,j,t)
    amplified=[]
    for v in births:
        p=v["p"]
        for a in (1,2):
            den=cover(lag,p**a).denominator
            assert den%(p**(a+1))==0 and den%(p**(a+2))!=0
            amplified.append({"p":p,"a":a,"lag_order":str(den),"p_exponent":a+1})
    return {"k":k,"start":j,"t":t,"rows":rows,"edge_marks":n.edges[j:j+t],
            "full_force_coefficients":list(map(str,DLG.coefficient_word(n.kicks[j:j+t]))),
            "A":str(A),"birth_amplification":amplified}

def interval_mul(x,y):
    s=[a*b for a in x for b in y]
    return min(s),max(s)

def sector(phases,r,q):
    """All residue-sector energies certified via complex projection kernel.
    Pair sine parts cancel by conjugation; cos weights keep signs.
    """
    n=len(phases); shifts=[]
    for ell in range(q):
        tot=(F(0),F(0))
        shift=F(ell,q)
        for j,x in enumerate(phases):
            for k in range(j,n):
                d=x-phases[k]
                term=RTP.poisson(r,CV.norm(d+shift))
                if j!=k:term=RTP.interval_add(term,RTP.poisson(r,CV.norm(-d+shift)))
                tot=RTP.interval_add(tot,term)
        shifts.append((tot[0]/n**2,tot[1]/n**2))
    out=[]
    for a in range(q):
        tot=(F(0),F(0))
        for ell,val in enumerate(shifts):
            c=RTP.cos_bound(F(a*ell,q))
            tot=RTP.interval_add(tot,interval_mul(c,val))
        assert tot[1]>=0
        out.append((max(F(0),tot[0]/q),tot[1]/q))
    assert RTP.overlap(sum_intervals(out),RTP.energy(phases,r))
    return out

def sum_intervals(v):
    return sum(x[0] for x in v),sum(x[1] for x in v)

def push(v,b=B):
    q=len(v);out=[(F(0),F(0)) for _ in v]
    for a,x in enumerate(v):out[b*a%q]=RTP.interval_add(out[b*a%q],x)
    return out

def uniform_sector(m,q,a,r):
    d=gcd(m,q)
    if a%d:return F(0)
    L=lcm(m,q)
    h=next(x for x in range(0,L,m) if x%q==a)
    return ((1+r**L) if h==0 else (r**h+r**(L-h)))/(1-r**L)

def sect_transport(k,j,n,q,r):
    v=AP.Native(k,j+n); x=v.gam[j:j+n]; f=v.kicks[j:j+n]
    y=v.gam[j+1:j+n+1]; folded=[(B*t)%1 for t in x]
    assert all((u-w)%1==z for u,w,z in zip(folded,f,y))
    E=sector(x,r,q); H=sector(folded,r,q)
    A=max(f)-min(f)
    J=F(4,n)/(1-r)
    kappa=16*A/(1-r)*(1+8*r*A/(1-r))*(1+J)+J
    upper=sum(max(abs(a[0]-b[1]),abs(a[1]-b[0])) for a,b in zip(H,E))
    bound=kappa*(2+kappa)*sum_intervals(E)[0]
    assert upper<=bound
    # Exact residue refinement at double modulus, not collapsed phase sectors.
    er=sector(x,r,2*q)
    assert all(RTP.overlap(E[a],RTP.interval_add(er[a],er[a+q])) for a in range(q))
    # Split all harmonics into primitive b-nonmultiples plus folded remnant.
    # Independent b-divisibility readout on the joint lcm for a modest q.
    rhi=r
    rr=rhi**B
    Hlo=sector(folded,rr,q)
    joint=lcm(q,B)
    ev=sector(x,rhi,joint)
    primitive=[]
    for a in range(q):
        primitive.append(sum_intervals([ev[h] for h in range(joint) if h%q==a and h%B]))
    rhs=[RTP.interval_add(a,b) for a,b in zip(primitive,push(Hlo))]
    assert all(RTP.overlap(a,b) for a,b in zip(E,rhs))
    return {"k":k,"start":j,"count":n,"q":q,"r":str(r),"force_oscillation":str(A),
            "E":list(map(RTP.interval_txt,E)),"H":list(map(RTP.interval_txt,H)),
            "refined":list(map(RTP.interval_txt,er)),
            "primitive":list(map(RTP.interval_txt,primitive)),
            "folded_at_r_power_b":list(map(RTP.interval_txt,Hlo)),
            "sector_split_rhs":list(map(RTP.interval_txt,rhs)),
            "l1_transport_error_upper":str(upper),"proved_bound_lower":str(bound)}

def controls():
    # Compatible adelic deck not a diagonal integer: zero at every 2^a,
    # one at every 3^a. Finite glimpses alone admit genuine integer aliases.
    z=[crt([0,1],[2**a,3**a]) for a in range(1,9)]
    assert all(z[a+1]%(6**(a+1))==z[a] for a in range(7))
    # Complete primitive-sector cancellation at q odd, but selected periodic
    # measure is nonnormal and invariant under the radix.
    m=15; phases=[F(i,m) for i in range(m)]; r=F(31,32)
    assert Counter(B*x%1 for x in phases)==Counter(phases)
    v=sector(phases,r,m)
    for a in range(m):
        target=uniform_sector(m,m,a,r)
        assert v[a][0]<=target<=v[a][1]
    # Same authenticated forces, wrong seed, all jets unchanged: selected
    # lock not removed by a coordinate re-expression.
    lock=DLG.exact_force_lock(1,122,17,96)
    bank=common_frame(1,122,18)
    q=int(bank["q"]); locked_rows=[F(x) for x in lock["locked_raw"]]
    D=lcm(*(v.denominator for v in locked_rows))
    assert all(D%p==0 and D%(p*p)!=0 for p,_ in bank["chosen"])
    addr=[int(D*v)%q for v in locked_rows]
    assert len(set(addr))==len(locked_rows)
    assert lcm(*(cover(v,q).denominator for v in locked_rows))==D*q
    return {"non_diagonal_compatible_deck_prefix":z,
            "periodic_nonnormal_mod15":{"q":m,"energies":list(map(RTP.interval_txt,v)),
                                      "S15":"1","primitive_sectors_zero":True},
            "same_force_wrong_seed":lock,"wrong_seed_fibre":{"q":str(q),"D":str(D),"addresses":addr,"same_frame_orthogonality":True}}

def main():
    return {"scope":"exact covers/frames and certified finite energy intervals; selected cancellation OPEN",
            "cover_windows":[native_cover_window(1,64,13),native_cover_window(2,122,17)],
            "frames":[common_frame(1,64,24),common_frame(1,64,24,True),common_frame(2,122,40),common_frame(1,250,90)],
            "sectors":[sect_transport(1,64,9,3,F(15,16)),sect_transport(2,122,9,8,F(31,32))],
            "controls":controls()}

if __name__=="__main__":print(json.dumps(main(),sort_keys=True,separators=(",",":")))
