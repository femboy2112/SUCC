"""Exact signed-winding collision/prime packet controls.

All native phases, Gamma lanes and signed carries come from the pinned
APERTURAE encoder; comparison ordinary blocks are certified using a common
source interval, not numerical pi. Collision/entropy implications are paper
proofs. Synthetic controls are not alternative literal BBP histories.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from importlib.util import spec_from_file_location, module_from_spec
from math import gcd,lcm
from pathlib import Path
import json

B=16
PARENT=Path(__file__).resolve().parents[1]/"principia_aperturae_causalis/probe.py"
SPEC=spec_from_file_location("apertura_encoder",PARENT)
AP=module_from_spec(SPEC)
SPEC.loader.exec_module(AP)

def floor(x):
    return x.numerator//x.denominator

def ceil(x):
    return -floor(-x)

def norm(x):
    x=x%1
    return min(x,1-x)

def ccount(labels):
    return sum(v*v for v in Counter(labels).values())

def near_count(phases,delta):
    return sum(norm(x-y)<=delta for x in phases for y in phases)

def shadow_raw(x0,forces,tail):
    """Exact synthetic finite check of the forced recurrence."""
    x=F(x0)
    raw=[x]
    for f in forces:
        x=B*x-f
        raw.append(x)
    # tail is the exact chosen residual at final tick
    alpha=(raw[-1]-tail)/B**len(forces)
    eps=[x-B**j*alpha for j,x in enumerate(raw)]
    assert all(eps[j+1]==B*eps[j]-f for j,f in enumerate(forces))
    return alpha,raw,eps

def winding_word(w,L,j):
    return AP.aggregate(w[j:j+L])%B**L

def block_raw(raw,L,j):
    return floor(raw[j+L])%B**L

def prime_list(n):
    a=bytearray(b"\x01")*(n+1)
    a[:2]=b"\x00\x00"
    for i in range(2,n+1):
        if a[i] and i*i<=n:
            a[i*i:n+1:i]=b"\x00"*(((n-i*i)//i)+1)
    return [i for i in range(n+1) if a[i]]

@lru_cache(None)
def protected(J,Jp):
    """DG-03 packet, independently verify every actual pole hit."""
    out=[]
    for p in prime_list(8*J):
        if p<=5:
            continue
        if p%4==1 and 2*(Jp+1)<p<=8*J:
            kind=1
        elif p%4==3 and 8*Jp+6<3*p and p<=4*J:
            kind=2
        else:
            continue
        hits=[(n,a,c,8*n-8+a) for n in range(1,Jp+2)
              for a,c in ((1,4),(4,-2),(5,-1),(6,-1))
              if (8*n-8+a)%p==0]
        assert len(hits)==1
        n,a,c,den=hits[0]
        assert n<=J and den==kind*p
        rho=c*pow(kind,-1,p)*pow(B,-n,p)%p
        assert rho
        out.append((p,n,a,c,rho))
    return tuple(out)

def ppart(x,p):
    den=x.denominator
    if den%p:
        return 0
    assert den%(p*p)!=0
    return x.numerator*pow(den//p,-1,p)%p

def prime_pair(native,j,k):
    J,Jp=native.cut[j],native.cut[k]
    packet=protected(J,Jp)
    delta=native.gam[k]-native.gam[j]
    transport=native.om[k]-B**(k-j)*native.om[j]
    M=(B-1)*native.m*(B**(k-j)-1)
    product,survived,lost=1,1,1
    records=[]
    for p,n,a,c,rho in packet:
        want=M*pow(B,j,p)*rho%p
        assert ppart(delta,p)==want
        assert transport.denominator%p!=0
        product*=p
        if want:
            survived*=p
        else:
            lost*=p
        records.append({"p":p,"pole_n":n,"pole_a":a,"pole_sign":c,
                         "rho":rho,"selected_lag_primary":want})
    assert product==survived*lost
    assert M%lost==0 and delta.denominator%survived==0
    return {"j":j,"k":k,"J":J,"Jp":Jp,"packet":str(product),
            "survived":str(survived),"lost":str(lost),
            "lag":str(delta),"co_transport_defect":str(transport),
            "prime_marks":records}

def alpha_interval(native_k,N):
    """Common native source interval. Certify floors for all j≤N."""
    m=B**native_k-1
    J=N+4
    U=F(0)
    for t in range(1,J+1):
        U=B*U+AP.force(t)
    for _ in range(32):
        lo=(B-1)*m*U/B**J
        hi=lo+m*AP.force(J+1)/B**J
        low=[floor(lo*B**j) for j in range(N+1)]
        upp=[ceil(hi*B**j)-1 for j in range(N+1)]
        if low==upp:
            return J,lo,hi,low
        J+=1
        U=B*U+AP.force(J)
    raise ValueError("uncertified ordinary block: refine more")

def window(k,start,count,L):
    end=start+count+L
    n=AP.Native(k,end)
    J,lo,hi,true_deck=alpha_interval(k,end)
    c=[n.W[j]-true_deck[j] for j in range(end+1)]
    # Mature late rows chosen to verify native one-sided carry.
    assert all(c[j] in (0,1) for j in range(start,end+1))
    words=[]; ordinary=[]; phases=[]; force_slits=[]; rows=[]
    for j in range(start,start+count):
        Q=B**L
        z=AP.aggregate(n.w[j:j+L])
        assert z==n.W[j+L]-Q*n.W[j]
        Z=z%Q
        T=true_deck[j+L]%Q
        assert Z==(T+c[j+L])%Q
        a=F(AP.aggregate(n.kicks[j:j+L]),Q)
        assert n.gam[j]==F(z,Q)+a+n.gam[j+L]/Q
        assert a>=0
        words.append(Z); ordinary.append(T); phases.append(n.gam[j]); force_slits.append(a)
        rows.append({"j":j,"J":n.cut[j],"W":str(n.W[j]),"gamma":str(n.gam[j]),
                     "W_end":str(n.W[j+L]),"signed_word":n.w[j:j+L],
                     "word_mod":Z,"ordinary_block":T,"end_carry":c[j+L],
                     "raw_signed_aggregate":str(z),"gamma_slit":str(a),
                     "end_gamma":str(n.gam[j+L]),"edge_marks":n.edges[j:j+L]})
    A=max(force_slits)-min(force_slits)
    CW,CT=ccount(words),ccount(ordinary)
    assert CW<=2*CT and CT<=2*CW
    radius=F(1,B**L)+A
    CN=near_count(phases,radius)
    assert CW<=CN
    K=ceil(B**L*(radius+A)+1)
    assert CN<=(2*K+1)*CW
    return {"k":k,"start":start,"count":count,"L":L,"alpha_cut":J,
            "alpha_interval":[str(lo),str(hi)],"winding_collisions":CW,
            "ordinary_collisions":CT,"near_collisions":CN,"near_radius":str(radius),
            "reverse_factor":2*K+1,"rows":rows}

def shifted_word_counts(n,j,count,L,q):
    """
    Same f, coherently shifted raw anchor (noncanonical control only).
    Verify integer-winding transport without arbitrary independent CRT phases.
    """
    Q=B**L
    raw=n.om
    a=[floor(raw[t+L])%Q for t in range(j,j+count)]
    b=[floor(raw[t+L]+B**(t+L)*q)%Q for t in range(j,j+count)]
    den=q.denominator
    transient=0
    while den%2==0:
        den//=gcd(B,den)
        transient+=1
    assert j>=transient
    period=1
    if den>1:
        r=B%den
        while r!=1:
            r=r*B%den
            period+=1
    for t,x,y in zip(range(j,j+count),a,b):
        eta=(B**t*q)%1
        assert y in ((x+floor(Q*eta))%Q,(x+floor(Q*eta)+1)%Q)
    Ca,Cb=ccount(a),ccount(b)
    assert Ca<=2*period*Cb and Cb<=2*period*Ca
    return {"q":str(q),"period":period,"transient":transient,
            "literal_collisions":Ca,"shifted_collisions":Cb,
            "bound_factor":2*period}

def coprime_approx(target,u,actual,bits,tol,protect=1):
    """Wrong-source construction only: preserve old primaries, add complement."""
    M=u.denominator
    q=2*lcm(M,protect)+1
    mod=2**bits
    Q=q
    while F(mod,Q)>=tol:
        Q*=q
    # omega_actual-u is the actual integer deck. Preserve binary residue.
    r=(floor(actual)*Q)%mod
    t=r+mod*floor(((target-u)*Q-r)/mod)
    out=u+F(t,Q)
    assert 0<=target-out<tol
    assert gcd((out-actual).denominator,M)==1
    assert AP.residue(out-actual,mod)==0
    return out,Q

def matched_locked(k,start,end,bits):
    """Finite exact hostile carrier: same native plateau and all old odd marks,
    specified binary aperture; new denominators and mutated forcing. NOT BBP.
    Target residual uses a certified common lower bound on actual completion.
    """
    n=AP.Native(k,end)
    _,lo,hi,_=alpha_interval(k,end+12)
    target=[n.om[j]-B**j*lo for j in range(start,end+1)]
    assert 0<min(target) and max(target)<1
    positive=[f for f in n.kicks[start:end] if f]
    tol=min(F(1,2**80),min(positive)/(4*(B+1)), min(target)/2)
    out={}; marks=[]
    a=start
    while a<=end:
        z=a
        while z<end and n.cut[z+1]==n.cut[z]:
            z+=1
        protect=lcm(*(n.om[t].denominator for t in range(max(start,a-1),min(end,z+1)+1)))
        v,Q=coprime_approx(target[a-start],n.gam[a],n.om[a],bits,tol/B**(z-a),protect)
        for j in range(a,z+1):
            vj=B**(j-a)*v
            assert 0<vj<1 and abs(vj-target[j-start])<tol
            assert gcd((vj-n.om[j]).denominator,n.gam[j].denominator)==1
            assert AP.residue(vj-n.om[j],2**bits)==0
            out[j]=vj
        marks.append({"run_start":a,"run_end":z,"extra_coprime_denominator":str(Q),
                      "actual_odd_denominator":str(n.gam[a].denominator),
                      "synthetic_root":str(v)})
        a=z+1
    errors=[]
    for j in range(start,end):
        f=B*out[j]-out[j+1]
        assert (f==0)==(n.kicks[j]==0)
        assert f>=0 and abs(f-n.kicks[j])<(B+1)*tol
        assert gcd((f-n.kicks[j]).denominator,n.kicks[j].denominator)==1
        assert AP.residue(f-n.kicks[j],2**bits)==0
        assert floor(B*out[j]-f)==0
        errors.append(abs(f-n.kicks[j]))
    return {"scope":"WRONG-SOURCE extra-denominator and changed-force control",
            "start":start,"end":end,"bits":bits,"all_winding_emissions_zero":True,
            "all_genuine_current_odd_primaries_retained":True,
            "all_genuine_force_odd_primaries_retained":True,
            "max_force_error":str(max(errors,default=F(0))),
            "reference_alpha_interval":[str(lo),str(hi)],"runs":marks,
            "locked_fractions":[str(out[j]) for j in range(start,end+1)]}

def run():
    fixtures=[window(1,64,32,2),window(2,96,40,2),window(3,128,48,3)]
    n=AP.Native(1,192)
    pairs=[prime_pair(n,j,k) for j,k in [(64,65),(64,91),(96,143),(128,191)]]
    mutations=[shifted_word_counts(n,64,64,2,q)
               for q in (F(3,17),F(-4,7),F(3,2**17),F(5,257))]
    return {"scope":"exact finite diagnostics, no normality inference",
            "windows":fixtures,"protected_winding_lags":pairs,
            "coherent_rational_anchor_controls":mutations,
            "extra_denominator_locked_control":matched_locked(1,64,84,96)}

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
