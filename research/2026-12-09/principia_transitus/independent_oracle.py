"""Independent Fraction oracle and finite numerical spectral calibration.
No physical preparation or asymptotic normality test.
"""
from fractions import Fraction as F
from math import lcm, log, ceil, pi
import json
import numpy as np

b = 16

def force(n):
    return F(60,8*n-7)-F(30,8*n-4)-F(15,8*n-3)-F(15,8*n-2)

def residue(x, M):
    return x.numerator * pow(x.denominator,-1,M) % M

counts = dict(fraction_force_checks=0, exact_lag_roots=0, exact_coset_checks=0,
              exact_collision_falsifiers=0, exact_gate_phase_checks=0,
              exact_variance_checks=0, spectral_cases=0, density_checks=0)
rows = [(F(0),1)]
for n in range(1,257):
    g = force(n)
    assert g == F(15*(120*n*n-89*n+16),(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))
    assert g.denominator%2 == 1
    R,D=rows[-1]
    rows.append((16*R+g,lcm(D,g.denominator)))
    counts['fraction_force_checks'] += 1
# Independently enumerate all roots on small grids, including negative argument terms.
for M in (16,256):
    for d in range(1,6):
        roots=[n for n in range(M) if residue(sum((16**r*force(n-r) for r in range(d)),F(0)),M)==0]
        assert len(roots)==1
        counts['exact_lag_roots']+=1

ap=[]
for B in (8,16,32,64,128):
    k=max(1,ceil(log(B,16)))
    M=16**k
    roots=set()
    for d in range(1,k+1):
        z=[n for n in range(M) if residue(sum((16**r*force(n-r) for r in range(d)),F(0)),M)==0]
        assert len(z)==1
        roots.update(z)
    history={n:rows[n][0]/16**n for n in range(B+1,2*B+1)}
    max_late=0
    for j in range(2*B+1):
        K=16**j*rows[j][1]
        fibers={}; bad=0; late=0
        for n,x in history.items():
            y=(K*x)%1
            flag=(n>j and (n-j<k or n%M in roots))
            bad+=flag
            if n<=j: assert y==0
            if y in fibers and n>j:
                assert flag
                late+=1
            fibers.setdefault(y,[]).append(n)
            counts['exact_coset_checks']+=1
        assert bad<=k-1+k*ceil(B/M)
        assert late<=bad
        max_late=max(max_late,late)
        if j<=B: assert sum(len(f) for f in fibers.values() if len(f)>1)<=2*bad
        counts['exact_collision_falsifiers']+=1
    ap.append(dict(B=B,k=k,max_late_collisions=max_late))
# Source-local conjugated phase gate telescoping, for arbitrary odd rational offsets.
for n in range(1,65):
    for s in (F(0),F(1,7),F(-2,9)):
        x=rows[n-1][0]/16**(n-1)+s
        y=x+force(n)/16**n
        for h in (-7,1,16):
            prev=h*16**(n-1)*x
            gate=h*(16**n*y-16**(n-1)*x)
            assert (prev+gate)%1 == (h*(rows[n][0]+16**n*s))%1
            counts['exact_gate_phase_checks']+=1
# Exact variance inequality for sector merges, roots of unity represented as Z^2.
from itertools import product
phases=((1,0),(0,1),(-1,0),(0,-1))
def var(z):
    if not z: return F(0)
    return F(len(z))-F(sum(x for x,y in z)**2+sum(y for x,y in z)**2,len(z))
for L in (1,2,3,4,5):
    for z in product(phases,repeat=L):
        for i in range(L+1):
            assert 0<=var(z)-var(z[:i])<=4*(L-i)
            counts['exact_variance_checks']+=1
# Numerical eigenvalues of path Laplacian and pinned wrong-input sector.
spec=[]
for L in (2,3,4,8,16,32,64,128,256):
    D=np.zeros((L-1,L))
    for i in range(L-1): D[i,i]=1; D[i,i+1]=-1
    H=D.T@D; V=H.copy();V[0,0]+=1
    e=np.linalg.eigvalsh(H); f=np.linalg.eigvalsh(V)
    assert abs(e[0])<1e-10 and e[1]+1e-10>=1/L**2 and f[0]+1e-10>=1/L**2
    spec.append(dict(L=L,path_gap=float(e[1]),wrong_seed_gap=float(f[0]),bound=1/L**2))
    counts['spectral_cases']+=1
# Density-matrix controls: pure entangled, pure product, incoherent mixtures, wrong-origin entangled spoof.
def witness(rho, d):
    T=np.trace(rho.reshape(2,d,2,d),axis1=1,axis2=3)
    return float((2*(np.trace(rho@rho)-np.trace(T@T))).real)
controls=[]
for angles in ((0,0),(0,pi),(0,pi/2,pi),(0,pi/2,pi,3*pi/2)):
    z=np.exp(1j*np.array(angles));d=len(z);u=np.ones(d)/np.sqrt(d)
    v=np.concatenate((u,z*u))/np.sqrt(2);rho=np.outer(v,v.conj())
    J=witness(rho,d); target=1-abs(np.mean(z))**2
    assert abs(J-target)<1e-12
    deph=np.diag(np.diag(rho));assert witness(deph,d)<=1e-12
    # A separable state with a pure local clock but arbitrary qubit mixture also cannot pass.
    sep=np.kron(np.eye(2)/2,np.outer(u,u.conj()));assert witness(sep,d)<=1e-12
    counts['density_checks']+=3
    controls.append(dict(d=d,target=float(target),purity_witness=J,dephased_witness=witness(deph,d),separable_witness=witness(sep,d)))
print(json.dumps(dict(counts=counts,apertures=ap,spectral=spec,controls=controls,notes='Fraction/modular/variance assertions exact; numpy eigenspectra and density controls floating calibrations, not interval proofs.'),indent=2))
