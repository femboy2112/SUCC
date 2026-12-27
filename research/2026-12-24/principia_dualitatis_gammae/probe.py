"""Exact finite analytic-order transport of the literal AP/CV source.

Integer order polynomial values only; no numerical Gamma, pi or Fourier
oracle. Modular affine permutation is an exact character-sum certificate.
"""
from fractions import Fraction as F
from math import comb, gcd, lcm, prod
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec
from collections import Counter
import json

B=16
PATH=Path(__file__).resolve().parents[1]/"principia_cancellationis_volventis/probe.py"
SPEC=spec_from_file_location("cv_source",PATH)
CV=module_from_spec(SPEC)
SPEC.loader.exec_module(CV)
AP=CV.AP

def C(s,k):
    """(s)_k/k! as exact polynomial, including negative orders."""
    q=F(1)
    for i in range(k):
        q=q*(s+i)/(i+1)
    return q

def chart(word,s,z=B):
    return sum((F(f)*z**k*C(s,k) for k,f in enumerate(reversed(word))), F(0))

def coefficient_word(word):
    return [B**k*f for k,f in enumerate(reversed(word))]

def negative_decode(values):
    # self-inverse signed binomial transform
    return [sum(((-1)**i*comb(k,i)*values[i] for i in range(k+1)), F(0))
            for k in range(len(values))]

def order_vec(word,s,z=B):
    # Independently compute all chronological prefix outputs.
    return [sum((F(word[i])*z**(j-i)*C(s,j-i) for i in range(j+1)),F(0))
            for j in range(len(word))]

def diff_table(xs):
    out=[list(xs)]
    while len(out[-1])>1:
        out.append([y-x for x,y in zip(out[-1],out[-1][1:])])
    return out

def mod(x,p):
    x=F(x)
    assert x.denominator%p
    return x.numerator*pow(x.denominator,-1,p)%p

def p_primary(x,p):
    return mod(p*x,p)

def first_birth_packets(native,j,t):
    """Genuine single pole up to end reference; both adjacent hits included.
    Exclude p<=t-1 (factorials can introduce denominator support), p|m.
    """
    J,Jp=native.cut[j],native.cut[j+t]
    transitions={native.cut[r]:r for r in range(j,j+t)
                 if native.cut[r+1]!=native.cut[r]}
    word=native.kicks[j:j+t]
    coeff=coefficient_word(word)
    marks=[]
    for p in CV.prime_list(8*Jp+6):
        if p<=max(5,t-1) or native.m%p==0:
            continue
        hits=[(n,d,c,8*n-8+d) for n in range(1,Jp+2)
              for d,c in ((1,4),(4,-2),(5,-1),(6,-1))
              if (8*n-8+d)%p==0]
        if len(hits)!=1:
            continue
        n,d,c,den=hits[0]
        if den%(p*p)==0 or not J+2<=n<=Jp:
            continue
        earlier,later=transitions[n-2],transitions[n-1]
        k_hi,k_lo=j+t-1-earlier,j+t-1-later
        beta=mod(F(native.m*B**(j+t-1-(n-1))*c,den//p),p)
        assert beta
        want=[0]*t
        want[k_lo]=beta
        want[k_hi]=(-B*beta)%p
        got=[p_primary(a,p) for a in coeff]
        assert got==want
        # independently compute the entire p-primary order curve by
        # evaluating the actual rational lift, then compare the lane formula
        def order_mark(s):
            return sum(a*mod(C(s,k),p) for k,a in enumerate(got) if a)%p
        for s in (-t,-1,0,1,2,t+2):
            assert p_primary(chart(word,s),p)==order_mark(s)
        assert order_mark(1)==(1-B)*beta%p
        assert p_primary(native.gam[j+t]-native.gam[j],p)==-order_mark(1)%p
        d0=k_hi
        assert d0>=1
        # The residue jet Delta^(d0-1) of the polynomial must be affine.
        # Full finite-field evaluation is done independently via differences,
        # including the wrap in the field.
        values=[order_mark(s) for s in range(p)]
        jet=values
        for _ in range(d0-1):
            jet=[(jet[(i+1)%p]-jet[i])%p for i in range(p)]
        slope=want[d0]
        constant=(slope*(d0-1)+(want[d0-1] if d0>=1 else 0))%p
        assert jet==[(slope*s+constant)%p for s in range(p)]
        assert Counter(jet)==Counter(range(p))
        # Cancellation certificate: each nontrivial additive character
        # occurs exactly once. No approximate trigonometric sum.
        marks.append({"p":p,"n":n,"lane":d,"sign":c,"den":den,
                      "earlier_edge":earlier,"later_edge":later,"k_hi":k_hi,
                      "k_lo":k_lo,"beta":beta,"coefficient_primaries":got,
                      "order_values":values,"difference_order":d0-1,
                      "slope":slope,"intercept":constant,"jet":jet,
                      "selected_order_one_primary":order_mark(1),
                      "selected_lag_primary":-order_mark(1)%p})
    return marks

def native_window(k,j,t):
    n=AP.Native(k,j+t)
    f=n.kicks[j:j+t]
    w=n.w[j:j+t]
    g=n.gam[j:j+t+1]
    raw=n.om[j:j+t+1]
    deck=n.W[j:j+t+1]
    a=coefficient_word(f)
    neg=[chart(f,-r) for r in range(t)]
    assert negative_decode(neg)==a
    assert chart(f,1)==B**t*raw[0]-raw[-1]
    assert chart(f,1)+chart(w,1)==B**t*g[0]-g[-1]
    # state/kick/seed separation at all orders
    src=[raw[0],*[-v for v in f]]
    dsrc=[deck[0],*w]
    gsrc=[g[0],*[-v-z for v,z in zip(f,w)]]
    assert order_vec(src,1)==raw
    assert order_vec(dsrc,1)==deck
    assert order_vec(gsrc,1)==g
    order_records=[]
    for s,u in ((-3,2),(0,-1),(1,2),(F(3,2),F(-1,2))):
        x=order_vec(raw,s)
        d=order_vec(deck,s)
        y=order_vec(g,s)
        assert x==[dd+yy for dd,yy in zip(d,y)]
        assert x==order_vec(src,s+1)
        assert d==order_vec(dsrc,s+1)
        assert y==order_vec(gsrc,s+1)
        assert order_vec(order_vec(f,s),u)==order_vec(f,s+u)
        assert order_vec(order_vec(f,s),-s)==f
        order_records.append({"s":str(s),"u":str(u),"raw":list(map(str,x)),
                              "deck":list(map(str,d)),"fraction":list(map(str,y))})
    # signed prime lanes of exact source; use independently accrued
    # literal cut weights and verify all order values against chronology.
    cuts={n.cut[r]:r for r in range(j,j+t) if n.cut[r+1]!=n.cut[r]}
    order_sums=[]
    for s in (-2,-1,0,1,2,3):
        H={J: n.m*B**(j+t-1-J)*C(s,j+t-1-r) for J,r in cuts.items()}
        # n index from J+1 and J+2, signed endpoints preserved
        weights={}
        for J,v in H.items():
            weights[J+1]=weights.get(J+1,F(0))+v
            weights[J+2]=weights.get(J+2,F(0))-v
        lane_sums=[]
        for d,c in ((1,4),(4,-2),(5,-1),(6,-1)):
            lane_sums.append(sum((v*F(c,8*l-8+d) for l,v in weights.items()),F(0)))
        assert sum(lane_sums)==chart(f,s)
        order_sums.append({"s":s,"cut_weights":{str(J):str(v) for J,v in H.items()},
                           "literal_pole_weights":{str(l):str(v) for l,v in weights.items()},
                           "signed_lane_sums":list(map(str,lane_sums))})
    births=first_birth_packets(n,j,t)
    # prior protected packet survives in old phase; Gamma correction
    # remains p-integral throughout every integral analytic order.
    protected=[]
    for p,nn,d,c,rho in CV.protected(n.cut[j],n.cut[j+t]):
        if p<=t-1:
            continue
        lag=(B**t-1)*g[0]
        want=CV.ppart(lag,p)
        for s in (-t,0,1,2,3,t):
            P=chart(f,s)
            assert P.denominator%p
            assert CV.ppart(lag-P,p)==want
        protected.append({"p":p,"n":nn,"lane":d,"rho":rho,
                          "lag_primary":want})
    old_surviving=prod(v["p"] for v in protected if v["lag_primary"])
    new_product=prod(v["p"] for v in births)
    assert gcd(old_surviving,new_product)==1
    combined=old_surviving*new_product
    slope_num=sum(v["slope"]*(new_product//v["p"]) for v in births)%new_product
    intercept_num=sum(v["intercept"]*(new_product//v["p"]) for v in births)%new_product
    assert gcd(slope_num,new_product)==1
    assert (g[-1]-g[0]).denominator%combined==0
    return {"k":k,"start":j,"t":t,"cut0":n.cut[j],"cut1":n.cut[j+t],
            "old_surviving":str(old_surviving),"new_product":str(new_product),
            "combined_denominator_divisor":str(combined),
            "crt_order_slope_numerator":str(slope_num),
            "crt_order_intercept_numerator":str(intercept_num),
            "edge_marks":n.edges[j:j+t],"raw":list(map(str,raw)),
            "deck":list(map(str,deck)),"gamma":list(map(str,g)),
            "seed":str(raw[0]),"winding":w,"coefficients":list(map(str,a)),
            "negative_values":list(map(str,neg)),"order_states":order_records,
            "cut_by_parts":order_sums,"birth_packets":births,"old_packets":protected}

def exact_force_lock(k,j,t,bits):
    """Wrong seed, same exact f. Finite protected extra-denominator control."""
    n=AP.Native(k,j+t)
    _,lo,hi,_=CV.alpha_interval(k,j+t+12)
    eps_lo=[n.om[r]-B**r*hi for r in range(j,j+t+1)]
    eps_hi=[n.om[r]-B**r*lo for r in range(j,j+t+1)]
    assert min(eps_lo)>0 and max(eps_hi)<1
    # choose q near -alpha with dyadic mark 0 modulo 2^bits, and
    # coprime to all actual denominators in the finite window
    M=lcm(*(x.denominator for x in n.om[j:j+t+1]),
          *(x.denominator for x in n.kicks[j:j+t]))
    Q=2*M+1
    mod2=2**bits
    tol=min(min(eps_lo),1-max(eps_hi))/(4*B**(j+t))
    while F(mod2,Q)>=tol:
        Q*=2*M+1
    q=F(mod2*CV.floor(-lo*Q/mod2),Q)
    assert gcd(q.denominator,M)==1
    locked=[n.om[r]+B**r*q for r in range(j,j+t+1)]
    assert all(0<x<1 for x in locked)
    for r,x in zip(range(j,j+t+1),locked):
        d=x-n.om[r]
        assert gcd(d.denominator,M)==1 and AP.residue(d,mod2)==0
    f=[B*x-y for x,y in zip(locked,locked[1:])]
    assert f==n.kicks[j:j+t]
    # entire polynomial is identical, not just finitely many evaluations
    assert coefficient_word(f)==coefficient_word(n.kicks[j:j+t])
    assert all(CV.floor(x)==0 for x in locked)
    return {"scope":"WRONG-SEED finite exact-force comparison",
            "start":j,"t":t,"bits":bits,"q":str(q),"extra_den":str(q.denominator),
            "source_den_lcm":str(M),"alpha_interval":[str(lo),str(hi)],
            "literal_raw":list(map(str,n.om[j:j+t+1])),
            "locked_raw":list(map(str,locked)),
            "shared_forces":list(map(str,f)),"all_order_coefficients_equal":True,
            "old_odd_primaries_preserved":True,"dyadic_marks_preserved":True,
            "zero_winding":True}

def aperture(k,j,count,L,orders):
    n=AP.Native(k,j+count+L)
    Q=B**L
    M=max(1, max(abs(s) for s in orders))
    M=CV.ceil(F(M))
    z=[]; gam=[]; deformed=[]; seals=[]
    for r in range(j,j+count):
        word=n.kicks[r:r+L]
        Z=AP.aggregate(n.w[r:r+L])
        a=chart(word,1)/Q
        s=orders[(r-j)%len(orders)]
        v=chart(word,s)/Q
        # no rounding of Gamma correction or terminal winding
        eta=F(Z,Q)+v+n.gam[r+L]/Q
        assert abs(eta-n.gam[r])==abs(v-a)
        assert abs(v-a)<=(C(M,L-1)+1)*a
        z.append(Z%Q); gam.append(n.gam[r]); deformed.append(eta)
        seals.append({"j":r,"order":str(s),"Z":str(Z),"a":str(a),
                      "deformed_correction":str(v),"gamma_end":str(n.gam[r+L]),
                      "gamma":str(n.gam[r]),"eta":str(eta)})
    # Pay exact variation of all deformed slits, even if not yet small.
    A=max(F(x["deformed_correction"]) for x in seals)-min(F(x["deformed_correction"]) for x in seals)
    delta=F(1,Q)+A
    c=CV.ccount(z); cnear=CV.near_count(deformed,delta)
    K=CV.ceil(Q*(delta+A)+1)
    assert c<=cnear<=min(Q,2*K+1)*c
    return {"k":k,"start":j,"count":count,"L":L,"M":M,
            "orders":list(map(str,orders)),"winding_collisions":c,
            "deformed_near_collisions":cnear,"delta":str(delta),
            "reverse_factor":min(Q,2*K+1),"seals":seals}

def main():
    windows=[native_window(k,j,t) for k,j,t in ((1,64,13),(2,100,19),(1,122,17))]
    locks=[exact_force_lock(1,64,13,96),exact_force_lock(2,122,17,127)]
    return {"scope":"exact finite diagnostics; selected chronological cancellation OPEN",
            "windows":windows,"wrong_seed_locks":locks,
            "apertures":[aperture(1,80,24,2,[-2,0,1,F(3,2),3]),
                         aperture(3,130,24,3,[0,2,-1,F(1,2)])]}

if __name__=="__main__":
    print(json.dumps(main(),sort_keys=True,separators=(",",":")))
