"""Exact rational/cyclotomic continuation certificates for native cut history.
No numerical complex branch sampling is used as proof. Full paths are marked separately.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb,factorial,prod,isqrt
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import gzip,json,hashlib

PATH=Path(__file__).resolve().parents[1]/"principia_ancorae_relativae/probe.py"
SPEC=spec_from_file_location("cc_ar",PATH); AR=module_from_spec(SPEC); SPEC.loader.exec_module(AR)
AP=AR.AP; DLG=AR.DLG; B=16
LANES=((1,4),(4,-2),(5,-1),(6,-1))
ZERO=(F(0),)*4

@lru_cache(None)
def g(j):
    """j is zero-based cut; independently sum the original signed taps."""
    return sum((F(c,8*j+l) for l,c in LANES),F(0))

@lru_cache(None)
def moment(j,r=0):
    if j<0 or r<0:raise ValueError("negative cut/difference")
    return sum(((-1)**k*comb(r,k)*g(j+k) for k in range(r+1)),F(0))

def poch(s,n):
    return prod(F(s)+j for j in range(n))/F(factorial(n))

def poch_jet(s,n):
    """C_n(s), derivative; no dividing by a possibly zero rising factor."""
    v,d=F(1),F(0)
    for j in range(n):
        v,d=v*(s+j)/(j+1),(d*(s+j)+v)/(j+1)
    return v,d

def poly_order(word,s,z):
    v=d=F(0)
    for j,a in enumerate(word):
        c,e=poch_jet(F(s),j)
        v+=a*z**j*c;d+=a*z**j*e
    return v,d

def inverse_negative(values,z):
    if z==0:raise ValueError("zero radix variable")
    return [sum(((-1)**j*comb(i,j)*v for j,v in enumerate(values[:i+1])),F(0))/z**i
            for i in range(len(values))]

# Q[omega]/(omega^4+1), omega=e^(2*pi*i/8); exact phase vectors.
def phase(n):
    n%=8
    return tuple(F((1 if n<4 else -1) if j==n%4 else 0) for j in range(4))

def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,c):return tuple(x*c for x in a)
def isum(xs):
    out=ZERO
    for x in xs:out=add(out,x)
    return out
def mul(a,b):
    return isum(scale(phase(i+j),x*y) for i,x in enumerate(a) for j,y in enumerate(b))
def star(a):return isum(scale(phase(-i),x) for i,x in enumerate(a))
def phase_eval(nu,l):
    return isum(scale(phase(a*l),v) for a,v in enumerate(nu))
def observed(nu):return {l:phase_eval(nu,l) for l,c in LANES}
def energy(nu):
    sig=observed(nu);v=isum(scale(mul(x,star(x)),1 if l==4 else 2) for l,x in sig.items())
    assert v[1:]==(0,0,0)
    return v[0]

def divrem(a,b):
    a=list(map(F,a));b=list(map(F,b))
    while a and not a[-1]:a.pop()
    q=[F(0)]*max(0,len(a)-len(b)+1)
    while len(a)>=len(b):
        k=len(a)-len(b);v=a[-1]/b[-1];q[k]=v
        for j,x in enumerate(b):a[k+j]-=v*x
        while a and not a[-1]:a.pop()
    return q,a

def residue_vector(nu):
    out=[]
    for b in ((1,0,0,0,1),(1,0,1),(1,1)):
        _,r=divrem(nu,b);out.extend(r+[F(0)]*(len(b)-1-len(r)))
    return tuple(out)

def exact_solve(matrix,rhs):
    n=len(rhs);A=[list(map(F,row))+[F(v)] for row,v in zip(matrix,rhs)]
    for k in range(n):
        i=next(i for i in range(k,n) if A[i][k])
        A[k],A[i]=A[i],A[k];v=A[k][k];A[k]=[x/v for x in A[k]]
        for j in range(n):
            if j!=k and A[j][k]:
                v=A[j][k];A[j]=[x-v*y for x,y in zip(A[j],A[k])]
    return tuple(row[-1] for row in A)

BASIS=[residue_vector([int(i==j) for i in range(8)]) for j in range(7)]
MATRIX=list(zip(*BASIS))

def recover_winding(sig,total=None):
    """From exact lane Fourier labels. Last entry zero is the quotient representative."""
    if set(sig)!={l for l,c in LANES}:raise ValueError("missing lane")
    if sig[6][1] or sig[6][3] or any(sig[4][i] for i in (1,2,3)):
        raise ValueError("invalid rational cyclotomic subfield")
    rhs=(*sig[1],sig[6][0],-sig[6][2],sig[4][0])
    v=exact_solve(MATRIX,rhs)+(F(0),)
    if any(x.denominator!=1 for x in v) or observed(v)!=sig:
        raise ValueError("nonintegral or inconsistent lane winding")
    if total is not None:
        c=(F(total)-sum(v))/8
        if c.denominator!=1:raise ValueError("inconsistent total winding")
        v=tuple(x+c for x in v)
    return tuple(map(int,v))

def beta_factor(l,n):
    """B(l/8,n+1)/8; exact normalized beta value."""
    a=F(l,8)
    return F(factorial(n),8)/prod(a+i for i in range(n+1))

def fp_branch(n,nu):
    """FP change after dividing by 2*pi*i*(-1)^n/n!: Laurent polynomial in w.
    Coefficients are in Q[omega]. Negative exponents encode homogeneous rails;
    nonnegative exponents encode the total winding times the residue polynomial.
    """
    out={-l:scale(phase_eval(nu,l),c*beta_factor(l,n)) for l,c in LANES}
    W=sum(nu)
    out.update({8*j:scale(phase(0),-W*(-1)**j*comb(n,j)*g(j)) for j in range(n+1)})
    return {i:x for i,x in out.items() if x!=ZERO}

def recover_fp(n,poly):
    const=poly.get(0,ZERO)
    if const[1:]!=(0,0,0):raise ValueError("invalid constant branch")
    W=-const[0]/g(0)
    sig={l:scale(poly.get(-l,ZERO),1/(c*beta_factor(l,n))) for l,c in LANES}
    nu=recover_winding(sig,W)
    if fp_branch(n,nu)!=poly:raise ValueError("inconsistent finite-part carry")
    return nu

def positive_resonance(m,nu):
    """Order m>=1 branch divided by -2*pi*i/8."""
    if m<1:raise ValueError("positive resonant order required")
    return {-l:scale(phase_eval(nu,l),c*poch(1-F(l,8),m-1)) for l,c in LANES}

def shift(nu,k=1):return tuple(nu[(a+k)%8] for a in range(8))

def path_report(word):
    """Generator 0=around z=0, 1=around z=1; sign encodes direction.
    Use 'a','A','b','B' for positive and negative turns. Chronological left-to-right.
    The word itself remains in the journal, not reconstructed from abelian data.
    """
    nu=[0]*8;rotor=0;total=0
    for x in word:
        if x in "aA":
            k=1 if x=="a" else -1
            nu=list(shift(nu,k));rotor=(rotor+k)%8
        elif x in "bB":
            k=1 if x=="b" else -1
            nu[0]+=k;total+=k
        else:raise ValueError("unknown path step")
    assert total==sum(nu)
    return {"word":word,"rotor":rotor,"windings":nu,"total":total,
            "order_one_class":[x-nu[-1] for x in nu]}

def root_boxes():
    """Rational rectangular loops in the w-cover; exact root isolation.
    Corners at radius <1 give stems from w0=1/4 that avoid every root and zero.
    """
    u=F(7,10);v=F(71,100)
    assert u*u<F(1,2)<v*v
    centers=[(F(1),F(0)),(u,u),(F(0),F(1)),(-u,u),
             (F(-1),F(0)),(-u,-u),(F(0),F(-1)),(u,-u)]
    ranges=[((F(1),F(1)),(F(0),F(0))),((u,v),(u,v)),((0,0),(1,1)),
            ((-v,-u),(u,v)),((-1,-1),(0,0)),((-v,-u),(-v,-u)),
            ((0,0),(-1,-1)),((u,v),(-v,-u))]
    a=F(1,10);root=F(1,4),F(0);out=[]
    for i,(x,y) in enumerate(centers):
        xs=(x-a,x+a);ys=(y-a,y+a)
        for j,((l,h),(b,t)) in enumerate(ranges):
            inside=xs[0]<l<=h<xs[1] and ys[0]<b<=t<ys[1]
            separated=h<xs[0] or l>xs[1] or t<ys[0] or b>ys[1]
            assert inside if i==j else separated
        assert not(xs[0]<=0<=xs[1] and ys[0]<=0<=ys[1])
        corners=[(xs[0],ys[0]),(xs[1],ys[0]),(xs[1],ys[1]),(xs[0],ys[1])]
        k=min(range(4),key=lambda k:(corners[k][0]**2+corners[k][1]**2,k))
        c=corners[k];assert sum(z*z for z in c)<1 and c[1]!=0
        corners=corners[k:]+corners[:k]
        out.append({"root":i,"path":[[str(q) for q in p] for p in [root,*corners,c,root]],
                    "winding":[int(i==j) for j in range(8)]})
    return out

def log_coeffs(r,N):
    """Log(1-z) coefficient in epsilon=1-z for r-th forward signed difference."""
    base=[-sum((c*poch(F(l,8),j) for l,c in LANES),F(0))/8 for j in range(N)]
    if r==0:return base
    return [F(0) if j<r else (-1)**r*sum((base[k]*poch(r,j-r-k) for k in range(j-r+1)),F(0))
            for j in range(N)]

def continuation_boundary_log(N):
    """Log coefficient for cut-boundary generating C(z) near z=b; eps=1-z/b."""
    base=log_coeffs(0,N);a=F(1-B);v=[]
    for n in range(N):
        v.append(((base[n-1] if n else 0)-B*(v[n-1] if n else 0))/a)
    return v

def potential_table(N):
    C=[g(0)]
    for j in range(N):C.append(C[-1]-moment(j,1)/B**(j+1))
    return C

def prefix_potential(j):
    return (B-1)*sum((g(i)/B**(i+1) for i in range(j)),F(0))+g(j)/B**j

def alpha_bounds(N):
    s=sum((g(j)/B**j for j in range(N)),F(0))*F(B-1,B)
    return s,s+g(N)/B**N

def finitepart_bounds(N):
    s=sum(((j+1)*moment(j,1)/B**(j+1) for j in range(N)),F(0))
    tail=moment(N,1)/B**N*(F(N+1,B-1)+F(1,(B-1)**2))
    return s,s+tail

def cut_at(k,j):
    """Exact local cutoff; no enormous prefix or numerical digits needed."""
    m=B**k-1
    J=j
    def eligible(J):return J>=0 and m*F(B)**(j-J)*g(J)>=B-1
    while not eligible(J):
        J-=1
        if J<0:raise ValueError("no eligible cut")
    while eligible(J+1):J+=1
    return J

def ceil_radix_power(x):
    d=0
    while F(B)**d<x:d+=1
    while F(B)**(d-1)>=x:d-=1
    return d

def chronological_sample(k,j,L=16):
    J=cut_at(k,j);m=B**k-1;d=j-J;scale=m*F(B)**d
    lam=scale*g(J)/(B-1)
    assert 1<=lam<B*g(J)/g(J+1)
    ser=sum((moment(J+h,1)/B**(h+1) for h in range(L)),F(0))
    lo=scale*ser;hi=lo+scale*moment(J+L,1)/((B-1)*B**L)
    assert 0<lo<hi
    assert lo>=scale*moment(J,1)/B
    assert hi<=scale*moment(J,1)/(B-1)
    c=F(15,64);target=F((B-1)*j*j,m)/c
    ideal_d=ceil_radix_power(target);ideal=F(B)**ideal_d/target
    return {"k":k,"j":j,"J":J,"delay":d,"ideal_delay":ideal_d,
            "lambda":str(lam),"ideal_lambda":str(ideal),
            "compensation_interval":list(map(str,(lo,hi))),
            "j_times_compensation":list(map(str,(j*lo,j*hi))),
            "j_times_compensation_minus_2lambda":list(map(str,(j*lo-2*lam,j*hi-2*lam)))}

def chronological_receipt():
    samples=[chronological_sample(k,j) for k in (1,2,4) for j in (64,256,1024,4096,16384,65536)]
    # Exact phase targets T_j approx n+1/4, n+1/2, n+3/4, since b=16.
    targets=[]
    for k in (1,2,4):
        m=B**k-1
        for n in (4,6,8,10,12):
            for h in (1,2,3):
                x=F(m*15,64*(B-1))*B**n*2**h
                j=isqrt(x.numerator//x.denominator)
                r=chronological_sample(k,j)
                r.update({"target_T_integer":n,"target_T_quarter":h,
                          "target_j_times_compensation":str(F(2*B,2**h))})
                lo,hi=map(F,r["j_times_compensation"])
                # Base endpoints remain exact. Round redundant powers outward for compact storage.
                den=10**12
                r["power_response_enclosures"]={str(q):list(map(str,(F((lo**q*den).__floor__(),den),
                                                F((hi**q*den).__ceil__(),den)))) for q in range(1,5)}
                targets.append(r)
    return {"samples":samples,"phase_targets":targets,
            "formal_pole_comb":"sigma_n=4*pi*i*n/log(16); residue=2*(15)*exp(2*pi*i*n*tau_k)/(log(16)+2*pi*i*n)",
            "tau_k":"log_16(15/((16^k-1)*(15/64)))",
            "radial_log_coefficient_raw":"30/log(16)",
            "power_pole_hierarchy":[{"q":q,"pole_real_part":1-q,
                                      "residue_numerator":str(2**q*(B**q-1)),
                                      "residue_denominator":f"{q}*log(16)+2*pi*i*n"}
                                     for q in range(1,5)]}

def gamma_laurent(word,n,z):
    p,d=poly_order(word,-n,z);k=F((-1)**n,factorial(n))
    h=sum((F(1,i) for i in range(1,n+1)),F(0))
    # FP = rational + Euler-constant coefficient * gamma_E.
    return {"residue":str(k*p),"fp_rational":str(k*(d+h*p)),
            "fp_euler_constant_coefficient":str(-k*p)}

def native(k,j,t):
    n=AP.Native(k,j+t);f=n.kicks[j:j+t];raw=n.om[j:j+t+1]
    cs=n.cut[j:j+t+1];C=potential_table(cs[-1]);m=n.m
    assert all(g(i)==AP.force(i+1) for i in range(cs[-1]+2))
    for r,J in enumerate(cs):
        assert C[J]==prefix_potential(J)==raw[r]/(m*B**(j+r))
    for r,J in enumerate(cs[:-1]):
        e=cs[r+1]-J
        assert f[r]==e*m*F(B)**(j+r-J)*moment(J,1)
        assert F(n.edges[j+r]["f"])==f[r]
        assert f[r]==sum((F(x) for x in n.edges[j+r]["signed_G_lanes"]),F(0))*(B-1)*m*F(B)**(j+r-J)
    # Generating C(z)=(1-z/b)/(1-z) G(z/b), exact coefficient identity.
    A=F(0)
    for J in range(cs[-1]+1):
        A+=g(J)/B**J
        prior=A-g(J)/B**J
        assert C[J]==A-prior/B
    word=list(reversed(f));values=[poly_order(word,-a,B)[0] for a in range(t)]
    assert inverse_negative(values,B)==word
    for a in range(t):
        assert values[a]==DLG.chart(f,-a)
    # All signed lane objects and actual winding are stored; not reconstructed by cut alone.
    return {"k":k,"j":j,"t":t,"cuts":cs,"raw":list(map(str,raw)),
            "gamma":list(map(str,n.gam[j:j+t+1])),"W":list(map(str,n.W[j:j+t+1])),
            "edges":n.edges[j:j+t],"cut_potential":list(map(str,[C[J] for J in cs])),
            "force":list(map(str,f)),"negative_order_values":list(map(str,values)),
            "finite_gamma_laurent":[gamma_laurent(word,a,B) for a in range(min(6,t))]}

def monodromy_receipt():
    paths=["","b","B","abaA","abAB","a"*8,"bB","abbABa","aabAAb","baBaB"]
    records=[]
    for word in paths:
        r=path_report(word);nu=r["windings"]
        sig=observed(nu)
        assert recover_winding(sig)==tuple(r["order_one_class"])
        assert recover_winding(sig,r["total"])==tuple(nu)
        assert energy(nu)==sum((x-y)**2 for i,x in enumerate(nu) for y in nu[i+1:])
        polys=[fp_branch(n,nu) for n in range(4)]
        assert all(recover_fp(n,p)==tuple(nu) for n,p in enumerate(polys))
        r.update({"order_one_fourier":{str(l):list(map(str,v)) for l,v in sig.items()},
                  "energy":str(energy(nu)),"finite_part_polynomials":[{str(k):list(map(str,x)) for k,x in p.items()} for p in polys]})
        records.append(r)
    # Exhaustive bounded vector calibration; theorem proof is not inferred from enumeration.
    count=blind=0;minimum=None;fp_checked=0
    for nu in product((-1,0,1),repeat=8):
        # Independent integer DFT calculation only at the four native lane directions.
        sig=observed(nu);e=energy(nu)
        direct=sum((x-y)**2 for i,x in enumerate(nu) for y in nu[i+1:])
        assert e==direct and (e==0)==(len(set(nu))==1)==all(x==ZERO for x in sig.values())
        count+=1
        if not e:blind+=1
        else:minimum=e if minimum is None else min(minimum,e)
        # Exhaustive exact root-quotient label map via cyclotomic residues.
        assert residue_vector(nu)==residue_vector(tuple(x-nu[-1] for x in nu))
        # FP constant distinguishes the entire blind common direction.
        if not e or sum(abs(x) for x in nu)<=2:
            for n in (0,1,3):
                assert recover_fp(n,fp_branch(n,nu))==nu
                fp_checked+=1
    uni=(1,)*8
    assert all(x==ZERO for x in observed(uni).values())
    assert fp_branch(0,uni)=={0:scale(phase(0),-8*g(0))}
    return {"paths":records,"root_boxes":root_boxes(),"bounded_winding_vectors":count,
            "blind_vectors":blind,"minimum_nonzero_energy":str(minimum),
            "finite_part_inverse_checks":fp_checked,
            "uniform_winding_order_zero_fp":{str(k):list(map(str,x)) for k,x in fp_branch(0,uni).items()}}

def main():
    windows=[(1,64,13),(2,122,17),(1,495,12),(3,171,23),(3,200,16),(4,70,20),(2,800,15),
             (2,129,12)]
    rr=[native(*v) for v in windows]
    mon=monodromy_receipt()
    chrono=chronological_receipt()
    logs={str(r):list(map(str,log_coeffs(r,8))) for r in range(6)}
    for r,l in logs.items():
        r=int(r);assert all(F(x)==0 for x in l[:r+1]) and F(l[r+1])==(-1)**r*F(15,64)
    b_log=continuation_boundary_log(8);assert b_log[:2]==[0,0] and b_log[2]==F(-1,64)
    bounds=[{"N":N,"alpha":list(map(str,alpha_bounds(N))),
             "finitepart":list(map(str,finitepart_bounds(N)))} for N in (8,16,32,64,128)]
    data={"scope":"exact native cut and chronological continuation certificates; no asymptotic or physical proof",
          "native":rr,"monodromy":mon,"chronological_boundary":chrono,"branch_log_coefficients":logs,
          "boundary_branch_log_coefficients":list(map(str,b_log)),"bounds":bounds}
    dest=Path(__file__).parent
    raw=json.dumps(data,sort_keys=True,indent=2).encode()+b"\n"
    (dest/"receipt.json.gz").write_bytes(gzip.compress(raw,mtime=0))
    summary={"windows":[{"k":r["k"],"j":r["j"],"t":r["t"],"start_cut":r["cuts"][0],
                        "plateaus":sum(x==y for x,y in zip(r["cuts"],r["cuts"][1:]))} for r in rr],
             "native_rows":sum(len(r["raw"]) for r in rr),
             "signed_force_lane_rows":sum(len(r["force"]) for r in rr),
             "negative_order_word_coefficients":sum(len(r["negative_order_values"]) for r in rr),
             "bounded_winding_vectors":mon["bounded_winding_vectors"],"blind_vectors":mon["blind_vectors"],
             "minimum_nonzero_energy":mon["minimum_nonzero_energy"],
             "finite_part_inverse_checks":mon["finite_part_inverse_checks"],
             "root_isolating_paths":len(mon["root_boxes"]),"log_order_G":"1","log_order_boundary":"2",
             "uniform_winding_restored_by_native_gamma_finitepart":True,
             "chronological_samples":len(chrono["samples"]),
             "chronological_phase_target_samples":len(chrono["phase_targets"]),
             "chronological_pole_spacing":"4*pi*i/log(16)",
             "log_divergence_coefficient_raw":"30/log(16)",
             "power_pole_lines":[0,-1,-2,-3]}
    (dest/"RESULTS.json").write_text(json.dumps(summary,sort_keys=True,indent=2)+"\n")
    print(json.dumps(summary,indent=2))
if __name__=="__main__":main()
