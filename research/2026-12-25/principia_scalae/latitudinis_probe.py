"""Exact breadth receipts, literal cross-kick phase diagnostics, underflow control."""
from fractions import Fraction as F
from math import gcd, lcm, pi, log
import cmath
import importlib.util
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
def load(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

PP=load("poli_polorum_probe")
DS=load("descent")


def least_prime(n):
    if n%2==0:
        return 2
    d=3
    while d*d<=n:
        if n%d==0:
            return d
        d+=2
    return n


def breadth_states(count=5):
    """Every kick is a new primary insertion, not a reset of the old state."""
    B=1
    prev=0
    x=F(0)
    for j in range(1,count+1):
        p=least_prime(16**(2**(j-1))+1)
        A=9**j
        B*=p
        n=(A+7)//8
        x=PP.step(x,n-prev,F(1,A*p))
        yield j,n,A,B,p,x
        prev=n


def literal_breadth_states(count=4):
    x=F(0)
    prev=0
    i=0
    B=1
    for k in range(count):
        pole=(4,1,3,2)[k%4]
        while True:
            i+=1
            p=least_prime(16**(2**(i-1))+1)
            A=3**(2*i-(pole==4))
            D=A*p
            if pole==4:
                n,c=(D+1)//4,F(-8,D)
            elif pole==1:
                n,c=(D+7)//8,F(64,D)
            elif pole==3:
                n,c=(13*D+3)//8,F(-16,13*D)
            else:
                n,c=(D+1)//2,F(-8,D)
            if n>=2*prev:
                break
        B*=p
        x=PP.step(x,n-prev,c)
        yield i,pole,n,A,B,p,x,c
        prev=n


def screen_modulus(x,d,s,h=1):
    return PP.reduced_difference(x.denominator,h*x.numerator,[d*s]).denominator


def literal_transfer(n,d):
    return PP.gap_correction(n,d)


def literal_transfer_float(n,d):
    # Algebraically positive double-pole form; float evaluation only for the
    # numerical observation. The proof uses the exact rational function.
    res=0.0
    for i in range(1,d+1):
        s=8*(n+i)-7
        r=6/(s*(s+3))+4/(s*(s+4))+5/(s*(s+5))
        res=16*res+r
    return res


def lag_bank(B):
    # epsilon=1/8; exact integer powers avoid rounding at interval boundaries.
    lo,hi=17,23
    d=1
    out=[]
    while 16**(8*d)<=B**hi:
        if 16**(8*d)>=B**lo:
            out.append(d)
        d+=1
    return out


def gram_rows(B):
    lags=lag_bank(B)
    sums=[0j]*len(lags)
    pairs={(i,j):0j for i in range(len(lags)) for j in range(i)}
    # Exact selected U_n state is huge; Gram is intentionally independent
    # of its seed, and cannot certify a full absolute Weyl sum.
    for n in range(B,2*B):
        z=[cmath.exp(2j*pi*(literal_transfer_float(n,d)%1)) for d in lags]
        for i,a in enumerate(z):
            sums[i]+=a
        for i,j in pairs:
            pairs[i,j]+=z[i]*z[j].conjugate()
    return {"B":B,"lags":lags,"max_mean":round(max((abs(x)/B for x in sums),default=0),9),
            "max_offdiag":round(max((abs(x)/B for x in pairs.values()),default=0),9)}


def receipt():
    rows=[]
    for j,n,A,B,p,x in breadth_states():
        f,pref=PP.prefix_statistics(x,A)
        rows.append({"j":j,"n":n,"p_new":p,"A":A,"B":B,"Q":x.denominator,
                     "screen_order":2**j,"screened_q":screen_modulus(x,2**j,1),
                     "lambda":round(log(A)/log(A*B),7),
                     "depth_share":round(log(A)/log(A*B),7),
                     "h1_prefix":round(pref,7)})
    # Large analytic bound: previous float API returned precisely 0.
    p,c,e,x,g,k,r=3,1,16384,8192,5492,2700,1
    log_bound=DS._log_bound(p,c,e,x,g,k*log(p),k-1,r)
    fl=DS.bound_pk(p,c,e,x,g,k,r)
    rational=DS.bound_exact(p,c,e,p**x,g,p**k,r)
    assert rational is not None and rational>0 and fl>0
    return {"scope":"exact arithmetic plus diagnostic floating phase data; no pi normality claim",
            "breadth":rows,
            "literal_four_pole":[{"i":i,"pole":pole,"n":n,"p_new":p,"A":A,"B":B,"Q":x.denominator,"screened_q":screen_modulus(x,3*2**i,1)} for i,pole,n,A,B,p,x,c in literal_breadth_states()],
            "literal_gram":[gram_rows(B) for B in (4096,65536)],
            "underflow":{"log_diagnostic":round(log_bound,6),
                         "positive_float":fl,"exact_num_bits":rational.numerator.bit_length(),
                         "exact_den_bits":rational.denominator.bit_length()}}


if __name__=="__main__":
    print(json.dumps(receipt(),sort_keys=True,indent=2))
