"""Native checkpoint/capital, unscaled primary split and finite band receipts.

All arithmetic/state/capital identities are exact Fraction/integer. Complex
Fourier/Fejer values are explicitly approximate diagnostics, not certificates.
No external digits or random source.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import factorial, prod, log, pi, sin
from cmath import exp
from pathlib import Path
import importlib.util
import json

HERE = Path(__file__).resolve().parent
def load(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod

PV=load("praevisionis_probe")
IR=load("interferentiae_rotorum_probe")
DC=PV.DC
b=16


def rational_history(N):
    U=[F(0)]
    for t in range(1,N+1):
        U.append(b*U[-1]+DC.r(t))
    return U


def restart(U,cut,length):
    """Pointed chart with actual inherited boundary and absolute calendar."""
    x=U[cut]
    for t in range(cut+1,cut+length+1):
        x=b*x+DC.r(t)
    return x


def bank(H,p):
    """Declared fixed Euler address bank, with actual signed lane births."""
    return [(8*t-offset,t,weight) for t in range(1,H+1)
            for offset,weight in DC.POLES if (8*t-offset)%p==0]


def vp(n,p):
    v=0
    while n%p==0:
        n//=p;v+=1
    return v


def jet(rows,p,t,m):
    return sum(weight*b**(t-birth)*vp(a,p)*a**m
               for a,birth,weight in rows if birth<=t)


def poly_mul(a,c):
    out=[F(0)]*(len(a)+len(c)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(c):
            out[i+j]+=x*y
    return out


def jet_decode(rows,p,t):
    """Independent finite Lagrange map, pinned VI-02, full rational lift."""
    values=[jet(rows,p,t,m) for m in range(len(rows))]
    out=F(0)
    for a,_,_ in rows:
        poly=[F(1)]
        for d,_,_ in rows:
            if d!=a:
                poly=poly_mul(poly,[F(-d,a-d),F(1,a-d)])
        out+=sum(x*y for x,y in zip(poly,values))/(a*vp(a,p))
    return out


def capital_multiplier(n,m,base=b):
    """Inherited counts and increments (exact factorial form of CAP-2)."""
    out=F(base**sum(sum(c.values()) for c in m.values()))
    for C,delta in m.items():
        old=n.get(C,{})
        N=sum(old.values()); M=sum(delta.values())
        out*=F(factorial(N+base-1),factorial(N+M+base-1))
        for a,d in delta.items():
            v=old.get(a,0)
            out*=F(factorial(v+d),factorial(v))
    return out


def merge(n,m):
    out={C:Counter(h) for C,h in n.items()}
    for C,h in m.items():
        out.setdefault(C,Counter()).update(h)
    return out


def prob(table,C,a,base=b):
    hist=table.get(C,{})
    return F(1+hist.get(a,0),base+sum(hist.values()))


def checkpoints(z,B,N,J,ratio=F(2),base=b):
    """Exact multiplicative thresholds; delta=log(ratio).
    Carry counts even on a frozen chart. No future label used for a cut.
    """
    if ratio<=1:
        raise ValueError("threshold must exceed one")
    table={}; frozen={}; spent=F(1); variation=F(1)
    live=F(1); chart=F(1); cuts=[B]; maxratio=F(1)
    for t in range(B,B+N):
        if spent>ratio:
            cuts.append(t);frozen={C:Counter(h) for C,h in table.items()}
            spent=F(1)
        C=tuple(z[t-J:t])
        p=prob(table,C,z[t],base);q=prob(frozen,C,z[t],base)
        maxratio=max(maxratio,p/q,q/p)
        assert max(p/q,q/p)<=ratio
        live*=base*p;chart*=base*q
        prior=[prob(table,C,a,base) for a in range(base)]
        table.setdefault(C,Counter())[z[t]]+=1
        post=[prob(table,C,a,base) for a in range(base)]
        change=prod(max(x/y,y/x) for x,y in zip(prior,post))
        spent*=change;variation*=change
    assert max(live/chart,chart/live)<=ratio**N
    assert ratio**(len(cuts)-1)<=variation
    return live,chart,cuts,maxratio,variation


def word_number(w,base=b):
    v=0
    for a in w:
        v=base*v+a
    return v


def word_digits(w,J,base=b):
    out=[0]*J
    for i in range(J-1,-1,-1):
        w,out[i]=divmod(w,base)
    return tuple(out)


def shift_word(w,e,base=b):
    return tuple((a-e)%base for a in w)


def clean(eps,t,J):
    return all(eps[k]==eps[t] for k in range(t-J,t+2))


def primary_split(B,J,p):
    """Exact unscaled primary and full complementary lift of U_(2B+1)."""
    N=2*B+1; mod=b**(B+J+1)
    for L,S in DC.TG.states(N,mod):
        pass
    R=F(S,L); A,q=R.numerator,R.denominator
    Q=p**vp(q,p); E=q//Q
    c=A*pow(E,-1,Q)%Q if Q>1 else 0
    u=A*pow(Q,-1,E)%E if E>1 else 0
    integer,rem=divmod(A-c*E-u*Q,q); assert rem==0
    w=(integer+c*pow(Q,-1,mod))%mod
    rows=[]
    for t in range(B,2*B):
        d=N-t+J; D=b**d
        P=F(c*pow(b,-d,Q)%Q,Q) if Q>1 else F(0)
        C=F(w%D,D); omitted=F(u,E*D)
        assert (P+C+omitted-R/D).denominator==1
        rows.append((P,C,omitted,d))
    return Q,R,rows


def char(x):
    return exp(2j*pi*float(x%1))


def normalized_fft(v):
    return [a/len(v) for a in IR.fft(v)]


def vlow(v,K):
    """Finite Fejer difference, numerical DFT diagnostic only."""
    N=len(v)
    if not 1<=K or 8*K>=N:
        raise ValueError("need 8K<N")
    # IR.fft inverse returns normalized inverse of raw DFT.
    f=IR.fft(v)
    for k in range(N):
        d=min(k,N-k)
        f[k]*=2*max(0,1-d/(2*K))-max(0,1-d/K)
    return IR.fft(f,inverse=True)


def sinc(x):
    return sin(pi*x)/(pi*x) if x else 1.0


def coefficients(z,eps,B,J,H,eta):
    """Nonzero Fourier coefficients of the actual carry-aware upper frame.

    Centered trapezoid φ_W = normalized box convolution of widths
    1/M+η and η. The added pointwise error changes ONLY h=0.
    Compute signed nonzero coefficients by direct table update.
    """
    M=b**(J+1); width=1/M+eta
    kernels=[width*sinc(h*width)*sinc(h*eta)*(1-h/H) for h in range(1,H)]
    basis=[[exp(-2j*pi*h*(w+.5)/M) for h in range(1,H)]
           for w in range(M)]
    # all contexts initially uniform => v_W=1 for both branch permutations
    v0=[sum(row[k] for row in basis) for k in range(H-1)]
    sums=[v0.copy(),v0.copy()]
    out=[[] for _ in range(H-1)]; table={}; bad=0; scores=[]
    for t in range(B,2*B):
        C=tuple(z[t-J:t]); a=z[t]
        e=eps[t]; bad+=not clean(eps,t,J)
        for k in range(H-1):
            out[k].append(kernels[k]*sums[e][k])
        prev=[prob(table,C,d) for d in range(b)]
        scores.append(b*prev[a]-1)
        table.setdefault(C,Counter())[a]+=1
        nxt=[prob(table,C,d) for d in range(b)]
        for e0 in (0,1):
            prefix=word_number(tuple((x+e0)%b for x in C))*b
            for d in range(b):
                diff=float(b*(nxt[d]-prev[d]))
                w=prefix+(d+e0)%b
                for k,val in enumerate(basis[w]):
                    sums[e0][k]+=diff*val
    return out, F(sum(scores),B), bad


def mean(v):
    return sum(v)/len(v)


def finite_diagnostic(B,J,H,K):
    u,raw=PV.native_fractional(2*B)
    z=[a%b for a in raw];eps=PV.completed_carries(u,raw,2*B)
    assert raw==DC.raw_digits(2*B)
    eta=1/(8*b**(J+1))
    coeff,score,bad=coefficients(z,eps,B,J,H,eta)
    logK=PV.grouped_capital(PV.counts(z,B,B,J))
    rec={"B":B,"J":J,"H":H,"K":K,"bad_carry_rows":bad,
         "active_bits":sum(eps[B-J:2*B+1]),
         "tangent_score_exact":str(score),
         "log_capital_per_row_approx":round((log(logK.numerator)-log(logK.denominator))/B,10)}
    port={}
    for p in (3,5):
        Q,R,rows=primary_split(B,J,p)
        low=0j;high=0j;full=0j;tail=0.0;ref=0.0;maxvar=0.0
        for h,c in enumerate(coeff,1):
            A=[char(h*r[0]) for r in rows]
            Fv=[char(h*r[1]) for r in rows]
            lo=vlow(Fv,K)
            low+=mean([a*x*y for a,x,y in zip(A,c,lo)])
            high+=mean([a*x*(y-l) for a,x,y,l in zip(A,c,Fv,lo)])
            full+=mean([a*x*y for a,x,y in zip(A,c,Fv)])
            # deterministic terminal mean-error cap before analytic tail
            tail+=2*pi*h*sum(float(r[2])+1/(b**r[3]*(8*(2*B+1)+1)**2)
                             for r in rows)/B
            cF=[a*y for a,y in zip(c,Fv)]
            Ahat=normalized_fft(A);chat=normalized_fft(cF)
            ref+=sum((abs(x)*abs(chat[-k%B]))**2 for k,x in enumerate(Ahat))**.5
            maxvar=max(maxvar,sum(abs(c[(i+1)%B]-c[i]) for i in range(B)))
        assert abs(full-low-high)<1e-9
        port[str(p)]={"Q":Q,"full_signed_approx":round(2*full.real,10),
                     "low_signed_approx":round(2*low.real,10),
                     "high_signed_approx":round(2*high.real,10),
                     "transport_error_cap_approx":round(2*tail,15),
                     "reference_rms_upper_approx":round(2*ref,10),
                     "max_coefficient_cyclic_variation_approx":round(maxvar,10)}
    rec["ports"]=port
    # The two raw phase pairings differ by only the omitted terminal marks.
    x=port["3"];y=port["5"]
    assert abs(x["full_signed_approx"]-y["full_signed_approx"])<=(
        x["transport_error_cap_approx"]+y["transport_error_cap_approx"]+1e-8)
    return rec


def receipt():
    z=[a%b for a in DC.raw_digits(512)]
    live,frozen,cuts,maxratio,var=checkpoints(z,128,256,1,F(4))
    U=rational_history(65); exact=0
    for cut in (0,1,8,32,64):
        for L in (0,1,min(7,65-cut)):
            assert restart(U,cut,L)==U[cut+L];exact+=1
    B=128;J=1;Q,R,rows=primary_split(B,J,3)
    A=[char(v[0]) for v in rows];Fv=[a.conjugate() for a in A]
    lo=vlow(Fv,4)
    coherent_low=mean([a*l for a,l in zip(A,lo)]).real
    return {"source":"native four signed poles, exact critical transducer and rational terminal CRT; no random digits",
            "restart_exact_checks":exact,"checkpoint":{"B":256,"J":1,
                "cut_count":len(cuts),"threshold_ratio":"4",
                "max_row_ratio_exact":str(maxratio),
                "live_log_capital_per_row_approx":round((log(live.numerator)-log(live.denominator))/256,10),
                "frozen_log_capital_per_row_approx":round((log(frozen.numerator)-log(frozen.denominator))/256,10)},
            "coherent_port_control":{"B":B,"Q3":Q,"selected":1,
                "low_signed_approx":round(coherent_low,10),
                "high_signed_approx":round(1-coherent_low,10)},
            "finite_shells":[finite_diagnostic(128,0,16,4),
                             finite_diagnostic(256,1,32,8),
                             finite_diagnostic(512,1,32,16)],
            "scope":"finite diagnostic parameters are NOT the very slow asymptotic schedule; complex Fourier displays approximate; exact capital/state tests separate; high-band estimate open"}


if __name__=="__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))
