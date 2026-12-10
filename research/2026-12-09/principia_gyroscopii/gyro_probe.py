"""Finite relational-charge probes for the actual SUCC grouped CRT winding.
Exact rational identities and symbolic matrix assertions; numerical spectra,
trace distances and trigonometric currents are diagnostic, not interval proofs.
"""
from fractions import Fraction as F
from math import gcd, lcm, pi, cos, sin, sqrt
import cmath
import json
import numpy as np
import sympy as sp


def e(x):
    return cmath.exp(2j*pi*float(x % 1))


def forcing(n):
    return 60*F(1,8*n-7)-30*F(1,8*n-4)-15*F(1,8*n-3)-15*F(1,8*n-2)


def density(w):
    return np.array([[1,w.conjugate()],[w,1]],complex)/2


def twirl(w,sigma,h):
    d=len(sigma)
    charge=np.concatenate((np.arange(d),h+np.arange(d)))
    m=np.kron(density(w),sigma)
    return m*(charge[:,None]==charge[None,:])


def trace_distance(a,b):
    return float(np.sum(np.abs(np.linalg.eigvalsh(a-b)))/2)


def main():
    checks=dict(symbolic=0,twirl=0,optimum=0,charge_horizon=0,source=0,phase=0,
                alias=0,exchange=0,mirror=0,mode=0,finite_group=0)
    X=sp.Matrix([[0,1],[1,0]]); Y=sp.Matrix([[0,-sp.I],[sp.I,0]]); Z=sp.diag(1,-1)
    h=sp.symbols('h', positive=True); I=sp.eye(2); N=h*(I-Z)/2
    assert sp.simplify(sp.I*(X*N-N*X)+h*Y)==sp.zeros(2)
    assert sp.simplify(sp.I*(Y*N-N*Y)-h*X)==sp.zeros(2)
    assert X*Y-Y*X==2*sp.I*Z
    assert X*Y*X==-Y
    checks['symbolic']+=4
    for d in (1,2,3,4,8,13,17,32):
        for k in (1,2,3,5,16,33):
            ell=(d-1)//k+1
            target=cos(pi/(ell+1))
            if ell==1: target=0.0
            v=np.zeros(d,complex)
            for j in range(ell):
                v[j*k]=sqrt(2/(ell+1))*sin((j+1)*pi/(ell+1))
            sigma=np.outer(v,v.conj())
            coh=sum(abs(sigma[m,m-k]) for m in range(k,d))
            assert abs(coh-target)<1e-12
            A=np.zeros((d,d))
            for m in range(k,d): A[m,m-k]=A[m-k,m]=.5
            assert abs(np.linalg.eigvalsh(A)[-1]-target)<1e-12
            checks['optimum']+=1
            # Non-optimal mixed and complex pure references; independent
            # evaluation of the full twirled density matrix.
            rng=np.random.default_rng(d*100+k)
            q=rng.normal(size=(d,3))+1j*rng.normal(size=(d,3))
            s2=q@q.conj().T; s2/=np.trace(s2)
            for S in (sigma,s2,np.eye(d)/d):
                vis=sum(abs(S[m,m-k]) for m in range(k,d))
                assert vis<=target+1e-12
                w=.23+.71j; w2=w.conjugate()
                a=twirl(w,S,k); c=twirl(w2,S,k)
                assert abs(trace_distance(a,c)-abs(w-w2)*vis/2)<1e-11
                # Local talisman marginal has lost phase.
                assert np.max(np.abs(np.trace(a.reshape(2,d,2,d),axis1=1,axis2=3)-np.eye(2)/2))<1e-11
                checks['twirl']+=1
                if k>=d:
                    assert np.array_equal(a,c)
                    checks['charge_horizon']+=1
    # Covariant mode matching under native dilation; discrete charge aliases
    # are kept distinct from continuous U(1) selection rules.
    for h0 in (1,3,17):
        for n in range(6):
            m=h0*16**n; M=16*m
            assert m!=M and m-M!=0
            r0=2*m; r1=r0+m-M
            assert r0==0+r0 and m+r0==M+r1 and r0!=r1
            checks['mode']+=1
            for modulus in (15,17,256,257):
                residue=(m-M)%modulus
                # Direct discrete root sum; separate exact residue check.
                s=sum(cmath.exp(2j*pi*residue*j/modulus) for j in range(modulus))/modulus
                assert abs(s-(1 if residue==0 else 0))<1e-10
                checks['finite_group']+=1
    R=F(0); D=1; hist=[R]; envelopes=[D]
    for n in range(1,514):
        g=forcing(n); R=16*R+g; D=lcm(D,g.denominator)
        hist.append(R); envelopes.append(D); checks['source']+=1
    xx=np.array(X,dtype=complex); yy=np.array(Y,dtype=complex); zz=np.array(Z,dtype=complex)
    reports=[]
    for B in (16,32,64,127,256):
        N0=2*B+1; R=hist[N0]; q=R.denominator; a=R.numerator
        Q=1; tmp=q
        for p in (3,5):
            while tmp%p==0: Q*=p; tmp//=p
        E=q//Q; S=16**B; K=16**N0
        c=a*pow(E,-1,Q)%Q; u=a*pow(Q,-1,E)%E; v=a*pow(q,-1,K)%K
        z=(a-c*E-u*Q)//q; w=(v-u*pow(E,-1,S))%S
        assert R==z+F(c,Q)+F(u,E) and w==(z+c*pow(Q,-1,S))%S
        w0=c*pow(Q,-1,S)%S; u2=E*(v-w0)%S
        while u2<E and gcd(u2,E)!=1: u2+=S
        assert u2<E
        ar=(c*E+u2*Q)%q; a2=ar+q*((v-ar*pow(q,-1,K))%K)
        R2=F(a2,q); z2=(a2-c*E-u2*Q)//q
        assert R2.denominator==q and R2!=R and (a2-a)%K==0 and z2%S==0
        assert a2*pow(E,-1,Q)%Q==c
        checks['alias']+=1
        case={'B':B,'Q':Q,'cases':[]}
        for tag,ra,ua,za,wa in (('actual',R,u,z,w),('lock',R2,u2,z2,w0)):
            phases=[]; prim=[]; comp=[]
            for t in range(1,B+1):
                d=16**t
                p=F(c*pow(d,-1,Q)%Q,Q); f=F(wa%d,d); phase=(p+f)%1
                assert phase==(F(za)+F(c,Q))%d/d
                assert (ra/d-phase-F(ua,E*d))%1==0
                # Opposite common-frame shifts cancel exactly. A same-sign
                # error is explicitly detected for this nontrivial shift.
                theta=F(1,37)
                assert ((p+theta)+(f-theta))%1==phase
                assert ((p+theta)+(f+theta))%1!=phase
                phases.append(phase); prim.append(p); comp.append(f)
                checks['phase']+=1
            for h0 in (1,3,17):
                W=sum(e(h0*x) for x in phases)/B
                Wp=sum(e(h0*p)*e(h0*f) for p,f in zip(prim,comp))/B
                assert abs(W-Wp)<1e-12
                rho=density(W)
                for phase0,op,expected in ((0,xx,-h0*W.imag/2),(1,yy,h0*W.real/2)):
                    U=(np.eye(2)-1j*op)/sqrt(2)
                    Nmat=h0*(np.eye(2)-zz)/2
                    delta=np.trace(Nmat@(U@rho@U.conj().T-rho)).real
                    assert abs(delta-expected)<1e-11
                    checks['exchange']+=1
                assert abs(trace_distance(rho,density(W.conjugate()))-abs(W.imag))<1e-12
                checks['mirror']+=1
                case['cases'].append(dict(tag=tag,h=h0,re=W.real,im=W.imag,magnitude=abs(W),charge_x=-h0*W.imag/2,charge_y=h0*W.real/2))
        reports.append(case)
    return {'checks':checks,'shells':reports,'scope':'Exact rational phase/alias and symbolic commutator assertions; finite spectra, trace distances and exchange readouts floating diagnostics. Prepared reference states, not a physical experiment or selected cancellation theorem.'}


if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True))
