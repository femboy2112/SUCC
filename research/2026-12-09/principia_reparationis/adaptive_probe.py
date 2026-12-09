#!/usr/bin/env python3
"""Exact finite checks: adaptive masks, source-cut conductors, causal innovations."""
from fractions import Fraction as F
from math import gcd, lcm, isqrt, ceil
from collections import Counter, defaultdict
import json
from probe import primes, r, v, source, b

def omega_table(n):
    a=[0]*(n+1)
    for p in sorted(primes(n)):
        q=p
        while q<=n:
            for m in range(q,n+1,q): a[m]+=1
            q*=p
    return a

def return_checks():
    # A_b = b V_b^* on a finite supported rational amplitude. Verify exact
    # return under adaptive masks whose support misses multiples of b^r.
    n=2048; om=omega_table(n); vec={h:F((h%17)-8,h+1) for h in range(1,n+1)}
    checks=0
    def push(x,r):
        k=b**r;return {h:k*x.get(k*h,0) for h in range(1,n//k+1)}
    for k in range(1,9):
        rr=k//4+1;mask={h for h in vec if 1<=om[h]<=k}
        assert not any(h%b**rr==0 for h in mask)
        assert push({h:z for h,z in vec.items() if h not in mask},rr)==push(vec,rr);checks+=1
    ps=primes(n);assert push({h:z for h,z in vec.items() if h not in ps},1)==push(vec,1);checks+=1
    # A mask that deletes a divisible harmonic does change the next state.
    assert push({16:F(1)},1)[1]==16 and push({},1)[1]==0
    # For stationary geometric ladders, recover retained energy exactly.
    E=sum(F(1,16**(2*j)) for j in range(7));ret=E-1
    assert ret==F(1,256)*(E-F(1,16**12))
    return checks

def folded_chirp_checks():
    # Exact projector norm: count signed flat Fourier support; choose masks
    # from source complement history and multiplicative generations.
    rows=[];identities=0
    for B in (64,127,256,512,1024,2048):
        N,R,w,Q,c,charges,gs=source(B);T=Q//3;om=omega_table(T)
        ps=primes(T);signed=[m for m in range(T) if m%3==(-c)%3]
        assert len(signed)==T//3
        dsets=[{m for m in range(1,T) if om[m]==1},{m for m in range(1,T) if om[m]<=2},{m for m in range(1,T) if om[m]<=3}]
        # A data-dependent sparse mask chosen by low suffix digits of actual complement.
        digits=[(w//b**(t-1))%b for t in range(1,B+1)]
        top=sorted(range(T),key=lambda m:(digits[m%B],m),reverse=True)[:max(1,isqrt(T))]
        dsets.append(set(top));union=set();last=F(0);entries=[]
        for msk in dsets:
            union|=msk;mass=F(3*sum(m in union for m in signed),T)
            assert last<=mass<=1 and mass<=F(3*len(union),T);last=mass;identities+=1
            entries.append([len(msk),len(union),str(mass)])
        # Adaptive sparse actual digit-coordinate cuts: retain composites and
        # pay the union of changed positions, not repeated step costs.
        sets=[{t for t in range(1,B+1) if t in primes(B)},{t for t in range(1,B+1) if t%7==1 and digits[t-1]==15}]
        union_t=set().union(*sets);error=F(0);total=F(0)
        for t,d in enumerate(digits,1):
            error=(error+(d if t in union_t else 0))/b;total+=error
        assert total<=len(union_t)
        rows.append(dict(B=B,T=T,mask_stages=entries,digit_cut_count=len(union_t),digit_displacement_upper=str(F(len(union_t),B)),digit_displacement=float(total/B)))
    return {'mask_mass_checks':identities,'rows':rows}

def source_cut():
    rows=[];checks=0
    for N in (64,127,256,511,1024):
        ps=primes(8*N);g=[];cut=[]
        for n in range(1,N+1):
            g.append(r(n));cut.append(sum((F(15*c,8*n-j) for j,c in ((7,4),(4,-2),(3,-1),(2,-1)) if 8*n-j in ps),F(0)))
        D=lcm(*(z.denominator for z in g));A=C=0
        for x,y in zip(g,cut):
            A=b*A+x.numerator*(D//x.denominator); C=b*C+y.numerator*(D//y.denominator)
        R=F(A,D);delta=F(C,D);Rcut=R-delta
        # Every remaining denominator is the original odd common envelope.
        expected=1
        for p in ps:
            if p>5 and p%4==1 and (p+(7 if p%8==1 else 3))//8<=N:expected*=p
        assert delta.denominator==expected
        for p in sorted(ps):
            if p<=max(60,isqrt(8*N)):continue
            # Exact common-clock folded weights for every active multiplier.
            original=F(0);remaining=F(0)
            for k in range(1,8*N//p+1):
                a=next((j for j in (7,4,3,2) if (k*p+j)%8==0),None)
                if a is None or k*p+a>8*N:continue
                coef={7:4,4:-2,3:-1,2:-1}[a]
                rr=(k-1)//8;k0=k-8*rr
                table={1:{1:F(60),4:F(-15,2),5:F(-3),6:F(-5,2)},3:{2:F(-30),3:F(-10),4:F(-15,2),7:F(15,14)}}[p%4]
                w=table[k0]*F(k0,k*b**rr);original+=w
                if k!=1:remaining+=w
            for state,w in ((R,original),(Rcut,remaining)):
                z=p*state
                assert z.denominator%p!=0 and z.numerator*pow(z.denominator,-1,p)%p==pow(b,N-1,p)*w.numerator*pow(w.denominator,-1,p)%p;checks+=1
            if remaining:assert remaining<0
        rows.append(dict(N=N,original_den_bits=R.denominator.bit_length(),cut_den_bits=Rcut.denominator.bit_length(),deficit_den_bits=delta.denominator.bit_length(),cut_and_deficit_gcd_bits=gcd(Rcut.denominator,delta.denominator).bit_length()))
    return {'source_fold_checks':checks,'rows':rows}

def causal_defect(blocks,labels,base):
    # Exact conditional digit chi-square / TV energy; expand the conditional
    # categorical amplitude over empirical histories. All blocks same length.
    L=len(blocks[0]);M=len(blocks);total=F(0);per=[]
    for j in range(L):
        tab=defaultdict(Counter)
        for w,label in zip(blocks,labels):tab[(label,w[:j])][w[j]]+=1
        s=F(0)
        for cc in tab.values():
            n=sum(cc.values());s+=F(n,M)*sum((F(cc[a],n)-F(1,base))**2 for a in range(base))
        per.append(s);total+=s
    return total,per

def causal_checks():
    from itertools import product
    base=2;rows=[]
    for L in range(1,9):
        words=list(product(range(base),repeat=L));M=len(words)
        plain,_=causal_defect(words,[0]*M,base);assert plain==0
        # A label revealing a single digit spends exactly one prediction step.
        labels=[w[0] for w in words];d,levels=causal_defect(words,labels,base)
        assert d==F(1,2) and levels[0]==F(1,2) and all(x==0 for x in levels[1:])
        # A unique label erases all uncertainty even for a perfectly balanced tape.
        d2,_=causal_defect(words,list(range(M)),base);assert d2==F(L,2)
        # Locked words have full predictable deficit with even no labels.
        d3,_=causal_defect([(0,)*L]*M,[0]*M,base);assert d3==d2
        rows.append([L,str(plain),str(d),str(d2)])
    # Literal BBP terminal completed proxy for conditional digit plates.
    actual=[]
    for B in (64,127,256,512,1024):
        N,R,w,Q,c,charges,gs=source(B)
        # Certify the actual completed floor word using the positive BBP tail.
        assert R%1+F(15,(8*N+1)*(8*N+2))<1
        S=b**B;word=(R.numerator//R.denominator)%S
        digits=tuple((word//b**i)%b for i in range(B-1,-1,-1))
        for L in (2,4,8):
            M=B//L;blocks=[digits[i*L:(i+1)*L] for i in range(M)]
            for J in (1,2,4):
                a,levels=causal_defect(blocks,[i%J for i in range(M)],b)
                assert 0<=a<=F(L*(b-1),b)
                actual.append([B,L,J,str(a/L),str(levels[0])])
    return {'reference_checks':len(rows)*4,'reference_rows':rows,'certified_completed_word_diagnostics':actual}

if __name__=='__main__':
    z={'return_checks':return_checks(),'adaptive_masks':folded_chirp_checks(),'source_cut':source_cut(),'causal':causal_checks(),'scope':'Exact rational finite checks; displayed decimal transport diagnostics only. No selected asymptotic bound.'}
    print(json.dumps(z,indent=2))
