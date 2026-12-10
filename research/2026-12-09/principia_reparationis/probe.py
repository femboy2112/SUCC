#!/usr/bin/env python3
"""Exact prime-only slits, descendant repair, and actual BBP complementary lag transport."""
from fractions import Fraction as F
from math import gcd, lcm, isqrt
import json

b=16

def primes(n):
    s=bytearray(b'\1')*(n+1);s[:2]=b'\0\0'
    for p in range(2,isqrt(n)+1):
        if s[p]:s[p*p::p]=b'\0'*((n-p*p)//p+1)
    return {i for i in range(2,n+1) if s[i]}

def r(n):
    return 15*(F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2))

def v(n,p):
    assert n
    k=0
    while n%p==0:n//=p;k+=1
    return k

def repair_checks():
    ps=primes(4096);a=c=0
    for m in range(2,33):
        for n in range(1,129):
            assert (m*n in ps)==(n==1 and m in ps);a+=1
            if n in ps:
                assert m*n not in ps
                assert m*F(1,m*n)==F(1,n);c+=1
    # Joint 2,3 geometric law: exact finite rectangular sums and projected loss.
    u=F(3,4)*F(8,9);assert u==F(2,3)
    for A in range(1,8):
        for D in range(1,8):
            Z=sum(F(1,4**i*9**j) for i in range(A+1) for j in range(D+1))
            assert Z==(1-F(1,4**(A+1)))*(1-F(1,9**(D+1)))/u
    # Deliberately inconsistent children yield nonzero repair residual.
    assert 2*F(1,14)==3*F(1,21)==F(1,7)
    assert 2*F(1,14)!=3*F(2,21)
    # Square-root probability ket on the 2 x 3 valuation lattice after the two slits.
    aa=[F(3,4),F(3,16),F(1,16)];bb=[F(8,9),F(8,81),F(1,81)]
    mask=[[1,0,1],[0,1,1],[1,1,1]];keep=F(41,54)
    assert sum(aa[i]*bb[j]*mask[i][j] for i in range(3) for j in range(3))==keep
    # Gram factors stripped of the square-root row weights.
    G=[[sum(bb[k]*mask[i][k]*mask[j][k] for k in range(3)) for j in range(3)] for i in range(3)]
    purity=sum(aa[i]*aa[j]*G[i][j]**2 for i in range(3) for j in range(3))/keep**2
    det=aa[0]*aa[1]*aa[2]*bb[0]*bb[1]*bb[2]/keep**3
    assert purity<1 and det>0
    return {'prime_entry_identities':a,'composite_child_recoveries':c,'geometric_rectangle_checks':49,'two_three_core_loss':str(u*(F(1,4)+F(1,9))),'outside_prime_core_loss':str(u),'two_three_retained_mass':str(keep),'two_three_reduced_purity':str(purity),'two_three_reduced_det':str(det)}

def source(B):
    N=2*B+1;gs=[r(n) for n in range(1,N+1)];D=lcm(*(z.denominator for z in gs));acc=0
    for z in gs:acc=b*acc+z.numerator*(D//z.denominator)
    R=F(acc,D);q=R.denominator;A=R.numerator%q;S=b**B
    charges=[];product=1;num=0
    for p in sorted(primes(8*N)):
        if q%p:continue
        Q=p
        while q%(Q*p)==0:Q*=p
        c=A*pow(q//Q,-1,Q)%Q
        charges.append((p,Q,c));product*=Q;num+=c*(q//Q)
    assert product==q and num%q==A
    ell=num//q
    binary=R.numerator*pow(q,-1,S)%S
    nofloor=(binary-sum(c*pow(Q,-1,S) for p,Q,c in charges))%S
    assert (nofloor+ell)%S==(R.numerator//q)%S
    p,Q,c=next(z for z in charges if z[0]==3)
    w=(nofloor+c*pow(Q,-1,S))%S
    return N,R,w,Q,c,charges,gs

def clock_dft(Q,c):
    # Direct exact squared DFT by cyclotomic reduction, independent of the flat-spectrum proof.
    T=Q//3;ps=primes(T);zs=[c*pow(b,-t,Q)%Q for t in range(T)];checks=0
    # <conjugate chirp, mode m> has support m=-c mod 3.
    if Q<=243:
        for m in range(T):
            phase=[(-z-3*m*t)%Q for t,z in enumerate(zs)];cnt=[0]*Q
            for x in phase:
                for y in phase:cnt[(x-y)%Q]+=1
            red=[cnt[j]-cnt[j%T+2*T] for j in range(2*T)]
            want=3*T if m%3==(-c)%3 else 0
            assert red[0]==want and all(x==0 for x in red[1:]);checks+=1
    nprime=sum(p<T and p%3==(-c)%3 for p in ps)
    return checks,nprime,F(3*nprime,T)

def shell(B):
    N,R,w,Q,c,charges,gs=source(B);ps=primes(8*N);a=0;theta=F(0);theta_cut=F(0);cut=0;errors=[];xs=[];As=[];wc=0;pp=1;digits=0
    for t in range(1,B+1):
        d=(w//pp)%b;d0=0 if t in ps else d;wc+=d0*pp;digits+=t in ps
        theta=(d+theta)/b;theta_cut=(d0+theta_cut)/b;pp*=b
        assert theta==F(w%pp,pp) and theta_cut==F(wc%pp,pp)
        a=F(c*pow(b,-t,Q)%Q,Q);xs.append(theta);As.append(a);errors.append(theta-theta_cut)
        assert errors[-1]>=0 and errors[-1]==(F(d-d0)+(errors[-2] if t>1 else 0))/b
        cut+=1
    assert sum(errors)<=digits
    # Direct difference of two exact phases, including the composite 3-power lags.
    lag=0;odd=0
    for d in sorted({1,2,3,4,6,9,16,27,81,max(1,B//4)}):
        if d>=B:continue
        M=1-b**d; Qd=3**max(0,v(Q,3)-1-v(d,3))
        for t in range(1,B-d+1):
            z=xs[t+d-1]-xs[t-1];assert (z-M*xs[t+d-1])%1==0
            z3=(As[t+d-1]-As[t-1])%1;assert z3==(M*As[t+d-1])%1 and z3.denominator==Qd
            assert (z%1).denominator==xs[t+d-1].denominator
            lag+=1
        q=R.denominator;keep=q//Q
        red=keep//gcd(keep,M)
        prod=1
        for p,q0,c0 in charges:
            if p!=3:prod*=q0//gcd(q0,M)
        assert red==prod;odd+=1
    # Prime-address source cut: exact common denominator arithmetic, not deletion of multiples.
    D=lcm(*(z.denominator for z in gs));mut=0;orig=0
    for n,z in enumerate(gs,1):
        cutg=sum((F(15*coef,8*n-j) for j,coef in ((7,4),(4,-2),(3,-1),(2,-1)) if 8*n-j in ps),F(0))
        orig=b*orig+z.numerator*(D//z.denominator)
        dz=z-cutg;mut=b*mut+dz.numerator*(D//dz.denominator)
    assert F(orig,D)==R
    diff=F(orig-mut,D);pc=0
    for p in sorted(ps):
        if p<=max(15,isqrt(8*N)) or D%p:continue
        assert D%(p*p)!=0
        a0=(p*diff).numerator*pow((p*diff).denominator,-1,p)%p
        # p=1 mod4: prime address itself is active, folded weight 60; p=3 mod4: no direct prime pulse.
        assert a0==(60*pow(b,N-1,p) if p%4==1 else 0)%p
        pc+=1
    df,pcount,pmass=clock_dft(Q,c)
    return {'B':B,'ternary_Q':Q,'exact_clock_dft_checks':df,'prime_clock_modes':pcount,'prime_clock_cut_mass':str(pmass),'c_mod3':c%3,'complementary_digit_checks':cut,'prime_digit_positions':digits,'sum_phase_displacement':str(sum(errors)) if B<=64 else None,'mean_phase_displacement_decimal':float(sum(errors)/B),'mean_upper':str(F(digits,B)),'exact_joint_lag_checks':lag,'odd_conductor_product_checks':odd,'prime_address_response_checks':pc,'terminal_denominator_bits':R.denominator.bit_length()}

if __name__=='__main__':
    import sys
    out={'repair':repair_checks(),'shells':[]}
    for B in (64,127,256,512,1024):
        out['shells'].append(shell(B));print('checked',B,file=sys.stderr,flush=True)
    out['scope']='Exact integer/Fraction assertions; decimal displacement is display only. No selected cancellation conclusion.'
    print(json.dumps(out,indent=2))
