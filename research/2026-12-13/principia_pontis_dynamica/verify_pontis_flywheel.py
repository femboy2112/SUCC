"""Exact symbolic and rational controls. No numerical HHI or Einstein simulation."""
from fractions import Fraction as F
from itertools import product
import sympy as s


def charge_identity():
    t,x=s.symbols('t x', real=True)
    N=s.Function('N')(x); R=s.Function('R')(x)
    mu=s.symbols('mu', positive=True)
    u=s.Function('u')(t,x); v=s.Function('v')(t,x)
    e=R**2/N*u.diff(t)*v.diff(t)+N*R**2*(u.diff(x)*v.diff(x)+mu**2*u*v)
    j=-N*R**2*(u.diff(x)*v.diff(t)+v.diff(x)*u.diff(t))
    kg=lambda f:N/R**2*(N*R**2*f.diff(x)).diff(x)-N**2*mu**2*f
    assert s.simplify((e.diff(t)+j.diff(x)).subs({u.diff(t,2):kg(u),v.diff(t,2):kg(v)}))==0
    # Smeared flux equals the static Killing charge: sqrt(-g)=N R^2 sin(theta).
    assert s.simplify(N*R**2*(u.diff(t)*v.diff(t)/N**2+u.diff(x)*v.diff(x)+mu**2*u*v)-e)==0
    print('PASS symbolic static bilinear Killing-current continuity and density')


def matrix(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def trace(A):
    return sum(A[i][i] for i in range(len(A)))


def haar_controls():
    cases=0
    for L,n,rho in product((1,2,3,4,6),(2,3,4),(F(1,2),F(3,4),F(9,10))):
        J=L*n; weights=[rho**j for j in range(J)]; total=sum(weights);g=[a/total for a in weights]
        # Distinct labels are a synthetic nonrepeating control, not observed escape.
        rows=[]; cells=[sum(g[j] for j in range(r,J,L)) for r in range(L)]
        for j in range(J):
            rows.append([F(j==k)-(g[k]/cells[j%L] if j%L==k%L else 0) for k in range(J)])
        for r,k in product(range(L),range(J)):
            assert sum(g[j]*rows[j][k] for j in range(r,J,L))==0
        C=[[sum(g[j]*rows[j][k]*rows[j][l] for j in range(J)) for l in range(J)] for k in range(J)]
        z=rho**L
        D=1-(1-z)/(1+z)*(1+z**n)/(1-z**n)
        assert trace(C)==D
        # Prove matrix difference diag(g)-C is a sum of positive rank-one forms.
        for k,l in product(range(J),repeat=2):
            assert (g[k] if k==l else 0)-C[k][l]==(g[k]*g[l]/cells[k%L] if k%L==l%L else 0)
        # HS squared <= max clock mass times trace; exact symmetric test matrix on labels.
        assert trace(matrix(C,C))<=max(g)*D
        # Periodic labels with period dividing L are exactly recovered by this aperture.
        for p in range(1,L+1):
            if L%p==0:
                for r in range(L):
                    assert all(j%p==r%p for j in range(r,J,L))
        cases+=1
    print(f'PASS {cases} exact finite geometric Haar covariance and periodic controls')


def flywheel_controls():
    cases=0
    for M,gamma,k,E in product((1,2,3),(1,2),(1,3),(F(1),F(2,3))):
        for w in (4,8,16,32):
            # Stationary random-phase force with variance E*w; second-order transfer.
            z=F(E*w,(k-M*w*w)**2+(gamma*w)**2)
            assert z<=4*E/F(M*M*w**3)
            # A DC fluctuation of identical variance is not suppressed by time averaging.
            dc=F(E*w,k*k)
            assert dc>z
            cases+=1
    # High-frequency fixed-energy Gaussian coherent mixture (independent finite modes).
    for n,w in product((1,2,4,8,16),(4,8,16,32)):
        E=F(1); e=E/n
        classical=sum(2*e*e for _ in range(n))
        shot=sum(w*e for _ in range(n))
        assert classical==2*E*E/n and shot==w*E
        assert sum(e/w for _ in range(n))==E/w
        assert shot+classical>=w*E
    print(f'PASS {cases} exact linear flywheel/DC controls and 20 finite-mode scaling controls')


def focusing_controls():
    cases=0
    # Two post-pulse shear-free vacuum rays: mean initial expansion fixed, noise retained.
    for a,b in product((F(1,8),F(1,4),F(1,2),F(3,4)),repeat=2):
        for t in (F(1,8),F(1,4),F(1,2),F(1)):
            theta=lambda c:-c/(1-c*t/2)
            avg=(theta(a)+theta(b))/2; base=theta((a+b)/2)
            assert avg<=base and (avg==base)==(a==b)
            v=(theta(a)-theta(b))**2/4
            slope=-(theta(a)**2+theta(b)**2)/4
            assert slope==-avg**2/2-v/2
            cases+=1
    print(f'PASS {cases} exact nonlinear mean-focusing/variance controls')


if __name__=='__main__':
    charge_identity();haar_controls();flywheel_controls();focusing_controls()
