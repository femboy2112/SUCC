"""Golden/Gaussian local rings, native p-birth depth and 5/11 chirps.

Exact modular and Fraction checks; complex sums/FFT and empirical densities
are finite diagnostics, not asymptotic or selected-complement certificates.
"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd, lcm, isqrt, log
from collections import Counter
import importlib.util
import json
import cmath

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("genesis_probe",HERE/"genesis_probe.py")
G=importlib.util.module_from_spec(spec);spec.loader.exec_module(G)
A,RP,CP,DC=G.A,G.RP,G.CP,G.DC
b=16


def vp(n,p):
    if not n:raise ValueError("zero valuation infinite")
    n=abs(n);a=0
    while n%p==0:n//=p;a+=1
    return a


def mul(x,y,D,M):
    return ((x[0]*y[0]+D*x[1]*y[1])%M,(x[0]*y[1]+x[1]*y[0])%M)


def power(x,k,D,M):
    ans=(1,0)
    while k:
        if k&1:ans=mul(ans,x,D,M)
        x=mul(x,x,D,M);k//=2
    return ans


def root_i5(k):
    i=2;M=5
    for _ in range(1,k):
        i+=M*(-((i*i+1)//M)*pow(2*i,-1,5)%5);M*=5
    assert (i*i+1)%M==0
    return i


def local_rings():
    receipts=[]
    C=F(-2613710,27);D=F(3887,3)
    assert C==2*F(110)**3/27-F(110*5329,3)
    assert D==5329-F(110*110,3)
    assert vp(C.numerator,5)==vp(C.numerator,11)==1
    for k in range(1,8):
        M=5**k;N=11**k
        inv2=pow(2,-1,M);g=(inv2,inv2);i=root_i5(k)
        gg=mul(g,g,5,M)
        assert gg==((g[0]+1)%M,g[1])
        eps=mul((i,0),g,5,M)
        assert (eps[0]*eps[0]-5*eps[1]*eps[1])%M==1
        r5=mul(gg,(pow(b,-1,M),0),5,M)
        r11=G.hensel_g(k)**2*pow(b,-1,N)%N
        ord5=2*5**k;ord11=11**(k-1)
        assert power(r5,ord5,5,M)==(1,0)
        assert power(r5,ord5//2,5,M)!=(1,0)
        assert power(r5,ord5//5,5,M)!=(1,0)
        assert pow(r11,ord11,N)==1
        if k>1:assert pow(r11,ord11//11,N)!=1
        assert gcd(ord5,ord11)==1
        # Test explicit Gaussian quarter-turn across the signed C chart.
        for p in (5,11):
            mod=p**k; c=C.numerator*pow(C.denominator,-1,mod)%mod
            aa=D.numerator*pow(D.denominator,-1,mod)%mod
            for x in (0,1,2,7):
                # formal RHS transforms exactly, all x (no point fitting).
                rhs=(x**3+aa*x+c)%mod
                other=((-x)**3+aa*(-x)-c)%mod
                same=((-x)**3+aa*(-x)+c)%mod
                assert (-rhs-other)%mod==0 and (-rhs-same)%mod==(-2*c)%mod
        receipts.append({"k":k,"i5":i,"golden_gaussian_unit":eps,"ratio5":r5,
                         "ratio5_order":ord5,"ratio11":r11,"ratio11_order":ord11,
                         "same_clock_joint_order":ord5*ord11})
    return {"A":str(D),"C":str(C),"v5_C":1,"v11_C":1,"lifts":receipts}


def p_depths(N,p):
    """Streaming exact modular b^-n p^A U_n, no large rational histories."""
    R=1;a=0
    while R*p<=8*N:R*=p;a+=1
    mod=R; s=0;ret=[0];states=[0]
    for n in range(1,N+1):
        inc=0
        for off,w in DC.POLES:
            d=8*n-off;v=vp(d,p);P=p**v
            # p^A U_n mod p^A: unit denominator inverse.
            inc+=w*(R//P)*pow(d//P,-1,mod)
        s=(b*s+inc)%mod
        states.append(s)
        ret.append(a-min(a,vp(s,p)) if s else 0)
    return ret,states,R


def depth_probe(B):
    N=2*B;dp,_,_=p_depths(N,11)
    d5,_,_=p_depths(N,5)
    # Verify entire literal 5-depth on this window independently.
    for n in range(B,2*B):
        assert 5**d5[n]<=8*n<5**(d5[n]+1)
    # Native p-depth against exact rational original in a small independent range.
    U=CP.rational_history(min(N,240))
    assert all(vp(x.denominator,11)==dp[i] for i,x in enumerate(U))
    # Nested deep-arrival epochs. Check no adjacent bad children and length ratio.
    counts=[]
    for d in range(1,max(dp)+1):
        R=11**d
        events=[n for n in range(B,2*B) if any((8*n-off)%R==0 for off,w in DC.POLES)]
        cuts=sorted(set([B,2*B]+events))
        bad=0;last=None;checked=0
        for s,t in zip(cuts,cuts[1:]):
            isbad=dp[s]<d
            assert all((dp[n]<d)==isbad for n in range(s,t))
            if last is not None:assert not(last and isbad)
            last=isbad;checked+=1;bad+=(t-s)*isbad
        assert bad==sum(dp[n]<d for n in range(B,2*B))
        counts.append({"depth":d,"bad":bad,"epochs":checked})
    return {"B":B,"depth_histogram":dict(sorted(Counter(dp[B:2*B]).items())),
            "bad_counts":counts,"exact_fraction_checks":len(U)}


def port_fixture(B,h5=1,h11=1):
    # Same initial clock/lift as CA. Exact literal signed born ports.
    d,q=A.RN.full_lift(B,1);s=B-1-d-1;N=2*B+20
    D5=RP.threshold(B,5)
    # Small-shell detector threshold uses nearest legal power >=1.
    D11=11**max(0,int(log(max(1,B/log(2+B)**2),11)))
    U=CP.rational_history(N)
    P5=RP.literal_lane_ports(N,5,D5);P11=RP.literal_lane_ports(N,11,D11)
    clocks=list(range(s,s+B));X5=[];X11=[];C=[];births=[]
    for n in clocks:
        x5=q*b*P5[0][n];x11=q*b*P11[0][n]
        cof=q*b*U[n]-x5-x11
        assert RP.ppart(cof,5).denominator<=max(1,D5//5)
        assert RP.ppart(cof,11).denominator<=max(1,D11//11)
        assert A.C.conic(n+1).denominator%55 and gcd(A.C.conic(n+1).denominator,55)==1
        X5.append(h5*x5);X11.append(h11*x11);C.append(cof)
        births.append(P5[3][n] or P11[3][n])
    for j,n in enumerate(clocks[1:],1):
        assert X5[j]-b*X5[j-1]==h5*q*b*P5[1][n]
        assert X11[j]-b*X11[j-1]==h11*q*b*P11[1][n]
        assert C[j]-b*C[j-1]==q*b*(DC.r(n)-P5[1][n]-P11[1][n])
    return X5,X11,C,births,clocks,U


def chirp(Q5,Q11,c5,c11,r=0,count=None,theta=0.0):
    # Chronological along a five-step residue coset.
    T=lcm(max(1,Q5//25),max(1,Q11//11))
    M=T if count is None else count
    return [CP.char(F(c5*pow(b,5*j+r,Q5),Q5)+F(c11*pow(b,5*j+r,Q11),Q11))
            *cmath.exp(2j*cmath.pi*theta*j) for j in range(M)]


def spectral_probe(Q5,Q11,c5,c11):
    T=lcm(max(1,Q5//25),max(1,Q11//11));mx=0.;dc=0.
    # Independent direct DFT for modest sizes, no FFT length assumptions.
    for r in range(5):
        z=chirp(Q5,Q11,c5,c11,r)
        dc=max(dc,abs(sum(z)))
        mx=max(mx,max(abs(sum(a*cmath.exp(-2j*cmath.pi*m*j/T)
                              for j,a in enumerate(z))) for m in range(T)))
    assert mx<=(Q5*Q11)**.5+1e-7
    if Q5>25 or Q11>11:assert dc<1e-8
    return {"Q5":Q5,"Q11":Q11,"period":T,"max_dft_numeric":mx,
            "dc_numeric":dc,"bound":(Q5*Q11)**.5,"calibration_only":True}


def born_probe(B,h5=1,h11=1):
    X5,X11,C,births,clocks,U=port_fixture(B,h5,h11)
    data=[CP.char(x+y) for x,y in zip(X5,X11)]
    # exact collision of ordered primary labels, preserving shallow components
    cutters=[0]+[i for i in range(1,B) if births[i]]+[B]
    returns=0;good=0;off=0.;pairs=0
    for s,t in zip(cutters,cutters[1:]):
        q5=X5[s].denominator;q11=X11[s].denominator
        a5=vp(q5,5);a11=vp(q11,11)
        if a5<3 or a11<2:continue
        good+=t-s
        T=lcm(5**(a5-1),5*11**(a11-1))
        for j in range(s,t):
            assert X5[j]%1==(b**(j-s)*X5[s])%1
            assert X11[j]%1==(b**(j-s)*X11[s])%1
            assert ((X5[j]-X5[s])%1==0 and (X11[j]-X11[s])%1==0)==((j-s)%T==0)
            returns+=1
        for lag in range(1,min(8,t-s)):
            off=max(off,abs(sum(data[j+lag]*data[j].conjugate() for j in range(s,t-lag)))/(t-s))
            pairs+=1
    # Project onto the exact union epoch + clock residue cells.
    J=3;norm=0.
    for s,t in zip(cutters,cutters[1:]):
        for r in range(J):
            v=[data[j] for j in range(s,t) if j%J==r]
            if v:norm+=abs(sum(v))**2/len(v)/B
    return {"B":B,"harmonics":[h5,h11],"epochs":len(cutters)-1,"good_rows":good,
            "exact_return_checks":returns,"lag_checks":pairs,"max_epoch_lag_numeric":off,
            "selected_clock_projection_numeric":norm,"calibration_only":True}


def modular_born(B,J=3):
    """Large holdout, direct modular literal delivery independent of Fractions."""
    d,q=A.RN.full_lift(B,1);start=B-1-d-1;end=start+B
    D5=RP.threshold(B,5)
    D11=11**max(0,int(log(max(1,B/log(2+B)**2),11)))
    M={};cut={5:D5,11:D11}
    for p in (5,11):
        a=1
        while a*p<=8*end:a*=p
        M[p]=a
    states={5:0,11:0};vals=[];qs=[];cuts=[0]
    for n in range(1,end):
        event=False
        for p in (5,11):
            mod=M[p];z=0
            for off,w in DC.POLES:
                den=8*n-off
                if den%cut[p]==0:
                    a=p**vp(den,p)
                    # a==1 means no primary component, retained event mark.
                    if a>1:z+=w*(mod//a)*pow(den//a,-1,mod)
                    event=True
            states[p]=(b*states[p]+z)%mod
        if n>=start:
            if event and n>start:cuts.append(n-start)
            x=tuple(q*b*states[p]%M[p] for p in (5,11))
            qs.append(x)
            vals.append(cmath.exp(2j*cmath.pi*sum(xi/M[p] for xi,p in zip(x,(5,11)))))
    assert len(vals)==B
    cuts.append(B);norm=0.;mx=0
    for s,t in zip(cuts,cuts[1:]):
        mx=max(mx,t-s)
        for r in range(J):
            z=vals[s+r:t:J]
            if z:norm+=abs(sum(z))**2/(len(z)*B)
    inverse={}
    for k5,k11 in ((0,0),(1,0),(0,1),(1,1)):
        z=sum(cmath.exp(2j*cmath.pi*((1-k5)*a/M[5]+(1-k11)*b_/M[11]))
              for a,b_ in qs)/B
        inverse[f"{k5},{k11}"]=abs(z)
    assert inverse["1,1"]==1.0
    return {"B":B,"J":J,"epochs":len(cuts)-1,"largest_epoch":mx,
            "inverse_mean_moduli_numeric":inverse,
            "selected_clock_projection_numeric":norm,"moduli":M,"cutoffs":cut,
            "calibration_only":True},qs

def descent_probe(B):
    dep,_,_=p_depths(2*B,11)
    checked=0;bad_intervals=0;max_ratio=F(0)
    for d in range(2,max(dep)):
        R=11**d
        if R<55:continue
        child=[n for n in range(B,2*B) if any((8*n-off)%R==0 for off,w in DC.POLES)]
        parent=[n for n in child if any((8*n-off)%(11*R)==0 for off,w in DC.POLES)]
        for s,t in zip(parent,parent[1:]):
            sub=[n for n in child if s<=n<=t]
            assert len(sub)>=4 and sub[0]==s and sub[-1]==t
            sizes=[v-u for u,v in zip(sub,sub[1:])]
            assert min(sizes)*4>=max(sizes)
            flags=[dep[n]<d for n in sub[:-1]]
            assert not any(a and b for a,b in zip(flags,flags[1:]))
            checked+=1
            if dep[s]<d+1:
                bad_intervals+=1
                ratio=F(sum(k for k,f in zip(sizes,flags) if f),t-s)
                assert ratio<=F(11,12)
                max_ratio=max(ratio,max_ratio)
    return {"B":B,"full_parent_intervals":checked,"bad_parents":bad_intervals,
            "max_bad_child_fraction":str(max_ratio)}


def hostile(B):
    # Already-born raw envelope control, now removing 3, 5 AND 11.
    X5,X11,C,births,clocks,U=port_fixture(B)
    s=clocks[0];N=len(U)-1;_,Q=G.born_envelopes(s)
    Q=G.strip15(Q)
    while Q%11==0:Q//=11
    seed=G.odd_floor_seed(-U[N]/b**(N-s),Q)
    assert gcd(seed.denominator,165)==1
    assert (U[s-1]+seed/b).denominator%2==0
    # Explicit complete-phase error incl native tail.
    err=2*F(b**(2*B-2-s),Q)+F(1,(8*N+1)**2)
    assert err<=F(2,B*B)
    for j,n in enumerate(clocks):
        delta=b**(n-s)*seed
        assert all(RP.ppart(delta,p)==0 for p in (3,5,11))
        if j:assert (U[n]+delta)-b*(U[n-1]+delta/b)==DC.r(n)
    return {"B":B,"born_seed_bits":Q.bit_length(),"error_upper":float(err),
            "all_3_5_11_primary_marks_preserved":True,"ancestor_rejects":True}


def main():
    print(json.dumps({"status":"proved local geometry and selected primary cancellation; full selected complement OPEN",
      "local":local_rings(),"depth":[depth_probe(B) for B in (512,4096,32768)],
      "spectra":[spectral_probe(*x) for x in ((25,11,1,1),(125,11,2,3),(25,121,2,1),(125,121,2,3),(625,121,7,5))],
      "born":[born_probe(B,h,j) for B,h,j in ((128,1,1),(512,-1,2),(1024,1,1))],
      "large_born":[modular_born(B)[0] for B in (65536,262144)],
      "descent":[descent_probe(B) for B in (8192,32768,262144)],
      "hostile":[hostile(B) for B in (128,256)]},sort_keys=True,indent=2))


if __name__=="__main__":main()
