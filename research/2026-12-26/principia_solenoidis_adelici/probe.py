"""Reproduce receipt with original signed source and independent block oracle."""
from fractions import Fraction as F
from math import lcm, log
from pathlib import Path
from itertools import product
import importlib.util
import json
import sys
from observational_succ.duck_bbp import forcing
import solenoid as s

p=Path(__file__).resolve().parents[1]/'principia_geminorum_resonantiae'/'resonance.py'
spec=importlib.util.spec_from_file_location('resonance',p)
r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)

def main():
    N=512;P=s.primes_to(8*N)
    U=F(0);M=H=1
    birth_checks=large=survived=cancelled=top=high=mutation=0
    classes=[0]*4
    births=[];growth=[]
    for n in range(1,N+1):
        assert forcing(n)==s.forcing(n)
        U=16*U+forcing(n);M=s.odd_envelope(M,n);H=lcm(H,U.denominator)
        assert H==M
        if n<=12: births.append([n,[p for p in P if p>=5 and s.birth(p)==n]])
        if n in (16,32,64,128,256,512):
            growth.append([n,log(U.denominator),log(M),log(M//U.denominator)])
        for p in P:
            if p<3:continue
            if p>8*n:break
            q=p
            while q<=8*n:
                if p>=5 and s.birth(q)==n:
                    assert s.valuation(U.denominator,p)==s.valuation(q,p)
                    birth_checks+=1
                q*=p
            if M%p: continue
            q=p**s.valuation(M,p)
            if p>=5 and p*p>8*n:
                n0,z=s.fingerprint(p,n)
                assert z and n0
                assert s.modfrac(p*U,p)*pow(16,n0-n,p)%p==s.modfrac(z,p)
                assert (U.denominator%p==0)==(s.modfrac(z,p)!=0)
                large+=1
                if s.modfrac(z,p):survived+=1
                else:cancelled+=1
            if n<=256 and q>=5:
                n0,z=s.fingerprint(q,n)
                assert z and z==s.sheet_prefix(q,n)
                assert s.modfrac(q*U,p)*pow(16,n0-n,p)%p==s.modfrac(z,p)
                assert (U.denominator%q==0)==(s.modfrac(z,p)!=0)
                top+=1;high+=q>p;classes[(q%8-1)//2]+=1
                m0=2 if q%8 in (3,7) else 1
                _,w=s.BY_RESIDUE[m0*q%8]
                assert s.modfrac(z-F(w,m0),p)!=s.modfrac(z,p)
                mutation+=1
    clocks=[]
    for p in (5,7,11,13,17,19,23,29,31):
        clock=s.norm_clock(p)
        assert clock==p-(1 if p%3==1 else -1)
        clocks.append([p,clock,s.order(16,p),s.birth(p)])
    pair_count=0
    for c in range(2,2002,2):
        (x,y),(u,v)=r.pair_family(c)
        assert r.pair_word(x)[:2]==(u,(2,1))
        assert r.pair_word(y)[:2]==(v,(1,2))
        assert ((u,v)==(8*c-3,8*c-1))==(c==4)
        pair_count+=1
    runway_checks=macro_count=0
    for e in range(1,81):
        for odd in (1,3,5,7,11):
            c=2**e*odd;x,y=8*c-7,8*c-5
            for j in range(r.pair_depth(c)):
                x,wa,_=r.pair_word(x);y,wb,_=r.pair_word(y)
                assert (wa,wb,y-x)==((2,1),(1,2),2)
                macro_count+=1
            assert (r.pair_word(x)[1],r.pair_word(y)[1])!=((2,1),(1,2))
            runway_checks+=1
    swap_count=integer_count=gap_two=0
    for ell in range(2,7):
        for w in product(range(1,4),repeat=ell):
            x,mod=r.word_cylinder(w)
            x=x or mod
            z=x
            for a in w:
                z,b=r.odd_step(z);assert b==a
            for i in range(ell-1):
                if w[i]==w[i+1]:continue
                g,v=r.adjacent_swap_gap(w,i)
                swap_count+=1
                if g.denominator==1 and g>0:
                    integer_count+=1
                    y=x+int(g)
                    for a in v:
                        y,b=r.odd_step(y);assert a==b
                    assert y-z==g
                    if g==2:
                        gap_two+=1
                        assert ell==2 and w==(2,1)
    plus4=[x for x in range(1,50000,2) if r.pair_word(x)[0]==x+4]
    assert plus4==[25,27]
    stopping=[[x,len(r.collatz(x))-1,max(r.collatz(x))] for x in range(1,32)]
    assert r.collatz(27)[5:]==r.collatz(31)
    return dict(source_clocks=N,birth_checks_p_ge_5=birth_checks,
                large_prime_fingerprint_checks=large,large_prime_survived=survived,
                large_prime_cancelled=cancelled,top_power_checks_through_256=top,
                higher_power_checks=high,top_class_counts_1_3_5_7=classes,
                first_lane_mutation_checks=mutation,births=births,
                # decimal diagnostics only; no numeric proof premise
                log_diagnostics=growth,clocks=clocks,pair_family_checks=pair_count,
                runway_cases=runway_checks,runway_macros=macro_count,
                adjacent_swaps=swap_count,positive_integral_preserved_gaps=integer_count,
                gap_two_swaps=gap_two,plus4_seeds_below_50000=plus4,
                standard_stopping_time_and_peak_n_le_31=stopping)
if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True,indent=2))
