#!/usr/bin/env python3
"""Exact rational/root-of-unity checks; explicitly FLOAT clock contrasts.
Run with --holdout for larger exact matching-bank replay. No pi digits imported.
"""
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
from math import lcm, sqrt, pi
import cmath, importlib.util, json, sys

parent=Path(__file__).resolve().parent.parent/'principia_virtualis'/'probe.py'
if not parent.exists(): parent=Path(__file__).resolve().parent.parent/'succ_virtualis'/'probe.py'
spec=importlib.util.spec_from_file_location('parent_probe',parent)
p=importlib.util.module_from_spec(spec); spec.loader.exec_module(p)


def B2(x):
    x=x%1; return x*x-x+F(1,6)
def B4(x):
    x=x%1; return x**4-2*x**3+x*x-F(1,30)
def vf_checks():
    n=0
    for q in range(2,42):
        assert sum((F(5,6)+B2(F(j,q)))**2 for j in range(q))/q==F(7,10)+F(1,3*q*q)-F(1,30*q**4)
        for j in range(q):
            x=F(j,q)
            assert (F(5,6)+B2(x))**2==F(7,10)+2*B2(x)+B4(x); n+=1
    clouds=0
    for q in (5,8,11,16,23):
        for k in range(1,q):
            xs=[F((k*i*i+3*i+1)%q,q) for i in range(7)]
            ys=[F((k*i+2*i*i)%q,q) for i in range(7)]
            sig=Counter(xs); sig.subtract(ys)
            a=sum(u*v*(F(5,6)+B2(x-y))**2 for x,u in sig.items() for y,v in sig.items())/49
            J=sum(u*v*B2(x-y) for x,u in sig.items() for y,v in sig.items())/49
            K=sum(u*v*B4(x-y) for x,u in sig.items() for y,v in sig.items())/49
            assert a==2*J+K and F(5,3)*J<=a<=2*J
            clouds+=1
    return {'kernel_polynomial_checks':n,'signed_cloud_checks':clouds}


def v3(x):
    v=0
    while x and x%3==0: x//=3; v+=1
    return v

def depth_and_unit(N):
    A=0
    while 3**(A+1)<=8*N: A+=1
    if A%2==0 or 8*N>=2*3**A: return A-1,2
    K=8*N//3**(A-1)
    if K==3: return A-2,2
    if K==4: return A-2,1
    assert K==5; return A-3,1

def chirp_checks():
    n=0
    for a in range(2,8):
        q=3**a; T=q//3; L=T//3
        u=[pow(16,-t,q) for t in range(T)]
        assert len(set(u))==T and all(z%3==1 for z in u)
        for c in (1,2,5):
            for d in range(T):
                dif=Counter(c*(u[(t+d)%T]-u[t])%q for t in range(T))
                if d%L==0:
                    assert dif=={(c*(d//L)*T)%q:T}
                else:
                    assert all(v==dif[(x+T)%q]==dif[(x+2*T)%q] for x,v in dif.items())
                n+=1
    return n

def factors_of_q(q,N):
    z=q; out=[]
    for prime in range(3,8*N+1,2):
        if z%prime: continue
        pe=1
        while z%prime==0: z//=prime; pe*=prime
        out.append((prime,pe))
        if z==1: break
    assert z==1
    return out


def word_phase_checks(Bs):
    U=F(0); last=0; res=[]; count=0; units=0
    for B in Bs:
        N=2*B+1; S=16**B
        for n in range(last+1,N+1): U=16*U+p.kick(n)
        last=N; R=15*U; a,q=R.numerator,R.denominator
        e=v3(q); q3=3**e
        expected_e,expected_c=depth_and_unit(N)
        c=a*pow(q//q3,-1,q3)%q3
        assert (e,c%3)==(expected_e,expected_c); units+=1
        # Independent modular evaluation using the common ternary depth.
        rows=[15*p.kick(n) for n in range(1,N+1)]
        dmax=max(v3(r.denominator) for r in rows)
        mod=3**dmax; loss=dmax-e; sparse=0
        for n,r in enumerate(rows,1):
            if r.denominator%3==0:
                rr=r*mod
                sparse=(sparse+pow(16,N-n,mod)*rr.numerator*pow(rr.denominator,-1,mod))%mod
        assert sparse%3**loss==0 and sparse//3**loss==c
        factors=factors_of_q(q,N); lifts=[(a*pow(q//pe,-1,pe)%pe,pe) for _,pe in factors]
        binary=a*pow(q,-1,S)%S
        v=(binary-sum(z*pow(pe,-1,S) for z,pe in lifts))%S
        ell=sum(F(z,pe) for z,pe in lifts)-F(a%q,q)
        assert ell.denominator==1; ell=int(ell)
        w=(a//q)%S; assert (v+ell)%S==w
        w3=(v+c*pow(q3,-1,S))%S
        for t in range(1,B+1):
            D=16**t
            diff=F(w%D,D)-F(w3%D,D)-F(c*pow(D,-1,q3)%q3,q3)+F(c,q3*D)-F(ell,D)
            assert diff.denominator==1; count+=1
        E,J=p.word_energy(w,B); Ev,Jv=p.word_energy(v,B)
        assert abs(J-Jv)<=8*sum(min(F(1,2),F(ell,16**t)) for t in range(1,B+1))/B
        metrics=[]
        for h in (1,3,9):
            s=v3(h)
            if e-s<2: continue
            qh=3**(e-s); T=qh//3; L=T//3; ch=h//3**s*c
            g=[0j]*T; z=0j
            for t in range(1,B+1):
                D=16**t
                f=cmath.exp(2j*pi*float(F((h*w3)%D,D)))
                g[t%T]+=T/B*f
                z+=f*cmath.exp(2j*pi*((ch*pow(16,-t,qh))%qh)/qh)/B
            omega=cmath.exp(2j*pi*(ch%3)/3)
            contrast=[g[r]+omega*g[r+L]+omega**2*g[r+2*L] for r in range(L)]
            z2=sum(cmath.exp(2j*pi*((ch*pow(16,-r,qh))%qh)/qh)*contrast[r] for r in range(L))/T
            bound=sqrt(sum(abs(x)**2 for x in contrast)/(3*T))
            assert abs(z-z2)<1e-10 and abs(z)<=bound+1e-10
            lockword=c*pow(q3,-1,S)%S
            zlock=sum(cmath.exp(2j*pi*float(F((h*lockword)%16**t,16**t)))*cmath.exp(2j*pi*((ch*pow(16,-t,qh))%qh)/qh) for t in range(1,B+1))/B
            assert abs(zlock-1)<=2*pi*abs(h)/(15*B)+1e-10
            metrics.append({'h':h,'period':T,'orientation':ch%3,'abs_selected_FLOAT':round(abs(z),7),'projection_bound_FLOAT':round(bound,7),'lock_abs_FLOAT':round(abs(zlock),7)})
        res.append({'B':B,'depth':e,'c_mod3':c%3,'primary_ports':len(lifts),'ell':ell,'E_exact_rounded':round(float(E),10),'ramp_J_exact_rounded':round(float(J),10),'clock_contrasts':metrics})
    return {'exact_reciprocity_checks':count,'source_depth_unit_checks':units,'shells':res}


def remote_resonance_check():
    K=27; t0=2; period=2; cert=[]
    for k in range(1,K+1):
        v=k*3**t0+1
        div=next((d for d in range(2,int(v**.5)+1) if v%d==0),v)
        order=1
        while pow(3,order,div)!=1: order+=1
        period=lcm(period,order); cert.append((k,div,order))
    t=t0+period
    assert all(pow(3,t,d)*k%d==d-1 and t>t0 for k,d,_ in cert)
    return {'K':K,'t0':t0,'period':period,'divisor_witnesses':len(cert)}


def match_holdout():
    Bs=(192,256,384,512); D=1<<48; err=F(16,D)
    X,I=p.moment_tape(3*max(Bs))
    qx=[p.fixed_floor(16*x,D) for x in X]; qi=[p.fixed_floor(10*i,D) for i in I]
    epss=(F(1,100),F(1,200),F(1,500),F(1,1000))
    out=[]
    for B in Bs:
        xs=qx[B:2*B]; js=[]
        for j in range(B):
            ys=[(x+qi[k+j])%D for k,x in enumerate(xs,B)]
            js.append(p.signed_green(xs,ys,D))
        out.append({'B':B,'eps':[str(x) for x in epss], 'lower':[sum(v+err<=e for v in js) for e in epss], 'upper':[sum(v-err<=e for v in js) for e in epss],'J0_rounded':round(float(js[0]),10),'max_rounded':round(float(max(js)),10),'E_rounded':round(float(p.energy(xs,D)),10)})
    return out

if __name__=='__main__':
    if '--holdout' in sys.argv:
        out={'match_holdout':match_holdout()}
    else:
        out={'vacuum':vf_checks(),'exact_chirp_autocorrelation_checks':chirp_checks(),'terminal':word_phase_checks((32,64,127,256,511,1024,1536,2048)),'complete_cycle_progression':remote_resonance_check()}
    print(json.dumps(out,indent=2))
