"""Exact arithmetic and rigorous rational Poisson-energy intervals.
Native encoder is unchanged. No supplied digits of pi, FFT, or floating proof.
"""
from fractions import Fraction as F
from math import factorial, prod
from collections import Counter
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
from functools import lru_cache
import json

B=16
SRC=Path(__file__).resolve().parents[1]/"principia_dualitatis_gammae/probe.py"
SPEC=spec_from_file_location("dlg_source",SRC)
DLG=module_from_spec(SPEC); SPEC.loader.exec_module(DLG)
CV=DLG.CV; AP=DLG.AP

def floor(x): return x.numerator//x.denominator
def ceil(x): return -floor(-x)
def mod1(x): return x%1

def primary(x,primes):
    """Complete actual root-of-unity prime-power address, not an ensemble."""
    x=F(x)%1; D=x.denominator; rem=D; out=[]
    for p in primes:
        pv=1
        while rem%p==0:
            rem//=p; pv*=p
        if pv>1:
            a=x.numerator*pow(D//pv,-1,pv)%pv
            out.append([p,pv,a])
    assert rem==1
    assert sum((F(a,pv) for _,pv,a in out),F(0))%1==x
    return out

# Formal phase factor polynomials: coefficients in the integral group ring
# of Q/Z, before specializing formal symbols to complex roots of unity.
def fact(phases):
    d=[{F(0):1}]
    for a in phases:
        new=[Counter() for _ in range(len(d)+1)]
        for k,row in enumerate(d):
            for q,v in row.items():
                new[k][q]+=v
                new[k+1][(q+a)%1]-=v
        d=[{q:v for q,v in row.items() if v} for row in new]
    return d

def fold_fact(d,b):
    out=[]
    for row in d:
        c=Counter()
        for q,v in row.items(): c[(b*q)%1]+=v
        out.append({q:v for q,v in c.items() if v})
    return out

def add(a,b,scale=1):
    out=Counter(a)
    for k,v in b.items():out[k]+=scale*v
    return {k:v for k,v in out.items() if v}

def mul(a,b):
    out=Counter()
    for k,v in a.items():
        for j,w in b.items(): out[k+j]+=v*w
    return {k:v for k,v in out.items() if v}

def twice(a): return {k:2*v for k,v in a.items()}

def cheb(n):
    x={1:F(1,2),-1:F(1,2)}
    iy={1:F(1,2),-1:F(-1,2)}
    t0={0:F(1)};t1=x
    u0={0:F(1)};u1=twice(x)
    if n==1:return t1,iy
    for _ in range(2,n+1): t0,t1=t1,add(twice(mul(x,t1)),t0,-1)
    for _ in range(2,n):u0,u1=u1,add(twice(mul(x,u1)),u0,-1)
    return t1,mul(iy,u1)

# Rational trigonometric enclosure: Machin identity, alternating arctan
# with endpoint bounds; quantized angle and Taylor remainder.
def atan_bound(inv,n=52):
    x=F(1,inv)
    s=sum(((-1)**k*x**(2*k+1)/F(2*k+1) for k in range(n)),F(0))
    q=s+(-1)**n*x**(2*n+1)/F(2*n+1)
    return min(s,q),max(s,q)

a,b=atan_bound(5); c,d=atan_bound(239)
PI=(16*a-4*d,16*b-4*c)
assert F(3)<PI[0]<PI[1]<F(4)
DYAD=2**64
OUT=2**44

def round_out(lo,hi,D=OUT):
    return F(floor(lo*D),D),F(ceil(hi*D),D)

@lru_cache(maxsize=100000)
def cos_bound(x):
    # Pass the exact reduced distance to keep the Taylor argument in [0,pi].
    x=CV.norm(x)
    lo,hi=2*PI[0]*x,2*PI[1]*x
    q=F(floor(lo*DYAD),DYAD)
    err=hi-q
    # Taylor through degree 40 (degree 41 coefficient zero).
    v=F(1);term=F(1)
    for k in range(1,21):
        term*=-q*q/F((2*k-1)*(2*k)); v+=term
    err+=F(4**42,factorial(42))
    return round_out(max(F(-1),v-err),min(F(1),v+err))

@lru_cache(maxsize=150000)
def poisson(r,x):
    lo,hi=cos_bound(CV.norm(x))
    num=1-r*r
    return round_out(num/(1+r*r-2*r*lo),num/(1+r*r-2*r*hi))

def interval_add(x,y):return x[0]+y[0],x[1]+y[1]
def interval_sub(x,y):return x[0]-y[1],x[1]-y[0]
def overlap(x,y): return max(x[0],y[0])<=min(x[1],y[1])
def interval_txt(x):return list(map(str,x))

def energy(phases,r):
    assert 0<r<1 and phases
    ans=(F(0),F(0))
    n=len(phases)
    for j,x in enumerate(phases):
        for k in range(j,n):
            p=poisson(r,CV.norm(x-phases[k]))
            mult=1 if k==j else 2
            ans=interval_add(ans,(mult*p[0],mult*p[1]))
    return ans[0]/n**2,ans[1]/n**2

def odd_energy(phases,r):
    # Independent signed impulse calculation, not subtraction of full energies.
    ans=(F(0),F(0)); n=len(phases)
    for j,x in enumerate(phases):
        for k in range(j,n):
            delta=(x-phases[k])%1
            p=interval_sub(poisson(r,CV.norm(delta)),poisson(r,CV.norm(delta+F(1,2))))
            mult=1 if k==j else 2
            ans=interval_add(ans,(mult*p[0]/2,mult*p[1]/2))
    return ans[0]/n**2,ans[1]/n**2

def four_channels(phases,r):
    total=energy(phases,r)
    folded=energy([(B*x)%1 for x in phases],r**B)
    primitive=interval_sub(total,folded)
    ch=[]
    for a in range(4):
        v=[(2**a*x)%1 for x in phases]; z=r**(2**a)
        signal=odd_energy(v,z)
        independent=interval_sub(energy(v,z),energy([(2*x)%1 for x in v],z*z))
        assert overlap(signal,independent)
        ch.append(signal)
    s=(sum(x[0] for x in ch),sum(x[1] for x in ch))
    assert overlap(s,primitive)
    return {"radius":str(r),"full_energy":interval_txt(total),
            "folded_energy":interval_txt(folded),"primitive_energy":interval_txt(primitive),
            "channels":list(map(interval_txt,ch)),"channel_sum":interval_txt(s)}

def fold_transport(phases,kicks,next_phases,r):
    n=len(phases); assert len(kicks)==len(next_phases)==n
    assert list(phases[1:])==list(next_phases[:-1])
    folded=[(B*x)%1 for x in phases]
    assert all((x-f)%1==y for x,f,y in zip(folded,kicks,next_phases))
    A=max(kicks)-min(kicks)
    E=energy(phases,r); H=energy(folded,r); G=energy(next_phases,r)
    # Rigorous bidirectional bounds via pair kernel and endpoint Hilbert shift.
    pair=(1+8*r*A/(1-r))**2
    shift=(1+F(4,n)/(1-r))**2
    combined=pair*shift
    if A:
        assert H[1]<=pair*G[0] and G[1]<=pair*H[0]
    else:
        assert H==G  # uniform rotation, exact distance preservation
    assert H[1]<=combined*E[0] and E[1]<=combined*H[0]
    return {"r":str(r),"force_oscillation":str(A),
            "native":interval_txt(E),"folded":interval_txt(H),
            "shifted":interval_txt(G),"pair_factor":str(pair),"combined_factor":str(combined)}

def native_window(k,j,n):
    native=AP.Native(k,j+n)
    gam=native.gam[j:j+n+1]; raw=native.om[j:j+n+1]
    W=native.W[j:j+n+1]; f=native.kicks[j:j+n]; w=native.w[j:j+n]
    primes=CV.prime_list(8*native.cut[j+n]+6)
    rows=[]
    for i,(x,y,d) in enumerate(zip(raw,gam,W)):
        assert x==d+y
        phase_root=x%1
        half=(x/2)%1; sect=(y/2)%1
        assert 2*half%1==phase_root and (half-sect-F(d,2))%1==0
        # Full deck tower: no identification of real division and odd-root division.
        lifts=[(x/2**a)%1 for a in (1,2,3,4,5,9)]
        if i<n:
            assert (B*half-f[i]/2)%1==raw[i+1]/2%1
            assert (B*sect-f[i]/2-F(w[i],2))%1==gam[i+1]/2%1
            assert W[i+1]%2==w[i]%2
            assert (B*y-f[i])%1==gam[i+1]
            for a,v in zip((1,2,3,4,5,9),lifts):
                assert (B*v-f[i]/2**a)%1==raw[i+1]/2**a%1
                assert (v-y/2**a-F(d,2**a))%1==0
        rows.append({"j":j+i,"raw":str(x),"gamma":str(y),"deck":str(d),
                     "prime_powers":primary(y,primes),"half_lift":str(half),
                     "half_section":str(sect),"dyadic_lifts":list(map(str,lifts)),
                     "f":str(f[i]) if i<n else None,
                     "f_primaries":primary(f[i],primes) if i<n else None,
                     "w":w[i] if i<n else None})
    A=DLG.chart(f,1)
    assert (B**n*gam[0]-A)%1==gam[-1]
    coeff=DLG.coefficient_word(f)
    # Small factor-bank algebra: retain multiplicity and actual indices.
    a0=gam[:min(7,n)]; a1=gam[1:len(a0)+1]
    assert fold_fact(fact(a0),B)==fact([(B*x)%1 for x in a0])
    assert fact(a1+[a0[0]])==fact(a0+[a1[-1]])
    assert cheb(B)==({B:F(1,2),-B:F(1,2)},{B:F(1,2),-B:F(-1,2)})
    births=DLG.first_birth_packets(native,j,n)
    # Exact denominator inheritance on actual root ratio.
    assert all((gam[-1]-gam[0]).denominator%v["p"]==0 for v in births)
    return {"k":k,"start":j,"count":n,"rows":rows,"edge_marks":native.edges[j:j+n],
            "coefficients":list(map(str,coeff)),"A":str(A),
            "birth_primes":[{"p":v["p"],"lag_primary":v["selected_lag_primary"],"degree":v["k_hi"]} for v in births],
            "spectra":[four_channels(gam[:-1],F(31,32)),four_channels(gam[:-1],F(127,128))],
            "fold_transport":fold_transport(gam[:-1],f,gam[1:],F(15,16))}

def oscillator(d,k):
    # d = damping/fundamental frequency. Normalized sine-resonant coefficient.
    if k%2==0:return F(0),F(0)
    a=1-k*k; b=2*d*k
    den=a*a+b*b
    return d*a/den,-d*b/den

def oscillator_receipt(d):
    out=[]
    for k in range(-21,22):
        x,y=oscillator(d,k)
        if abs(k)==1:assert x==0 and y==F(-k,2)
        if k%2==0:assert x==y==0
        if abs(k)>=3 and k%2: assert x*x+y*y<=d*d/F((k*k-1)**2)
        out.append([k,str(x),str(y)])
    return {"damping_ratio":str(d),"coefficients":out,"uniform_error_upper":str(d/2)}

def restricted_digit_control(depth):
    # Finite {0,8} Bernoulli cylinder control; all first-digit pairs
    # differ by 1/2, while every phase doubled lies in [0,1/15].
    xs=[F(0)]
    for _ in range(depth):
        xs=[(d+x)/B for x in xs for d in (0,8)]
    assert Counter((x+F(1,2))%1 for x in xs)==Counter(xs)
    assert all(0<=(2*x)%1<=F(1,15) for x in xs)
    # Direct rational trigonometric control of nonzero even harmonic.
    low=sum(cos_bound(2*x)[0] for x in xs)/len(xs)
    assert low>F(9,10)
    return {"depth":depth,"count":len(xs),"phases":list(map(str,xs)),
            "odd_characters_zero_by_pairing":True,"S2_real_lower":str(low)}

def hostile():
    # Uniform opposite sheets: anti Fourier vanishes exactly, square is locked.
    lifts=[F(0),F(1,2)]*8
    odd=odd_energy(lifts,F(15,16))
    even=energy([(2*v)%1 for v in lifts],F(15,16))
    assert odd[0]<=0<=odd[1]
    assert even[0]<=31<=even[1]
    # Same source word, wrong rational seed. Full actual forces retained.
    lock=DLG.exact_force_lock(1,122,17,96)
    g=[F(x)%1 for x in lock["locked_raw"][:-1]]
    raw=[F(x)%1 for x in lock["literal_raw"][:-1]]
    return {"opposite_sheets_odd":interval_txt(odd),
            "opposite_sheets_squared":interval_txt(even),
            "same_force_wrong_seed":lock,
            "wrong_seed_energy":four_channels(g,F(31,32)),
            "literal_energy":four_channels(raw,F(31,32)),
            "restricted_digit_control":restricted_digit_control(4)}

def main():
    return {"scope":"exact arithmetic and certified finite Poisson intervals; no asymptotic cancellation claim",
            "pi_interval":interval_txt(PI),"cos_output_bits":44,
            "windows":[native_window(1,64,12),native_window(2,122,16)],
            "oscillator":[oscillator_receipt(F(1,10)),oscillator_receipt(F(1,100))],
            "hostile":hostile()}

if __name__=="__main__":print(json.dumps(main(),sort_keys=True,separators=(",",":")))
