"""Symbolic geometry + exact finite-mode quantum controls, not full-repo validation."""
import itertools as it
from functools import lru_cache
from fractions import Fraction as F
import sympy as s


def geometry():
    U,V,th,ph=s.symbols('U V theta phi', real=True)
    coords=(U,V,th,ph)
    a=s.Function('a')(U,V); r=s.Function('r')(U,V)
    e=s.exp(2*a)
    g=s.Matrix([[0,-e/2,0,0],[-e/2,0,0,0],
                [0,0,r*r,0],[0,0,0,r*r*s.sin(th)**2]])
    gi=g.inv(); d=lambda f,i:s.diff(f,coords[i])
    G=[[[s.simplify(sum(gi[i,l]*(d(g[l,k],j)+d(g[l,j],k)-d(g[j,k],l))
                         for l in range(4))/2) for k in range(4)]
         for j in range(4)] for i in range(4)]
    Ric=s.Matrix(4,4,lambda i,j:s.simplify(sum(
        d(G[k][i][j],k)-d(G[k][i][k],j)+sum(
            G[k][k][l]*G[l][i][j]-G[k][j][l]*G[l][i][k]
            for l in range(4)) for k in range(4))))
    uu=-2*(r.diff(U,2)-2*a.diff(U)*r.diff(U))/r
    vv=-2*(r.diff(V,2)-2*a.diff(V)*r.diff(V))/r
    uv=-2*a.diff(U,V)-2*r.diff(U,V)/r
    ang=1+4*s.exp(-2*a)*(r.diff(U)*r.diff(V)+r*r.diff(U,V))
    target=s.Matrix([[uu,uv,0,0],[uv,vv,0,0],[0,0,ang,0],
                     [0,0,0,s.sin(th)**2*ang]])
    for i,j in it.product(range(4),repeat=2):
        assert s.simplify(Ric[i,j]-target[i,j])==0
    vol=e*r*r*s.sin(th)/2
    psi=s.Function('psi')(U,V); u=psi/r; mu=s.symbols('mu',real=True)
    box=lambda f:s.simplify(sum(d(vol*gi[i,j]*d(f,j),i)
                   for i,j in it.product(range(4),repeat=2))/vol)
    assert s.simplify(box(u)-mu**2*u+4*s.exp(-2*a)/r*(
        psi.diff(U,V)-(r.diff(U,V)/r-e*mu**2/4)*psi))==0
    # Each null stream is conserved even for a variable metric (smooth coefficient check).
    b=s.Function('b')(V); c=s.Function('c')(U)
    T=s.diag(c/(4*r*r),b/(4*r*r),0,0)
    mixed=gi*T
    for j in range(4):
        div=sum(d(mixed[i,j],i)+sum(G[i][i][k]*mixed[k,j]-
                G[k][i][j]*mixed[i,k] for k in range(4)) for i in range(4))
        assert s.simplify(div)==0
    assert s.simplify(sum(gi[i,j]*T[i,j] for i,j in it.product(range(4),repeat=2)))==0
    # Residual Einstein constraints: all other entries zero; Bianchi gives these transport laws.
    p=s.Function('p')(U,V); q=s.Function('q')(U,V)
    residual=gi*s.diag(p,q,0,0)
    for j,expected in enumerate([-2/e/r**2*s.diff(r*r*p,V),
                                  -2/e/r**2*s.diff(r*r*q,U),0,0]):
        div=sum(d(residual[i,j],i)+sum(G[i][i][k]*residual[k,j]-
                G[k][i][j]*residual[i,k] for k in range(4)) for i in range(4))
        assert s.simplify(div-expected)==0
    # Algebraic reduction: scalar and magnetic trace-reversed stress gives mixed equations.
    P,M,X=s.symbols('P M X',real=True)
    ru,rv=s.symbols('ru rv',real=True)
    ruv=-ru*rv/r-e/(4*r)+e*r*(P+M)/4
    auv=ru*rv/r**2+e/(4*r*r)-e*M/2-X/2
    assert s.simplify(-2*auv-2*ruv/r-X+e*(P-M)/2)==0
    assert s.simplify(1+4/e*(ru*rv+r*ruv)-r*r*(P+M))==0
    # Null focusing and affinely parametrized expansion.
    theta=2*s.exp(-2*a)*r.diff(V)/r
    assert s.simplify(s.exp(-2*a)*theta.diff(V)+theta**2/2+
                      s.exp(-4*a)*vv)==0
    print('PASS 16 Ricci entries; radial KG rescaling; 4 dust divergences and trace; 4 constraint transports; 2 mixed Einstein equations; affine focusing')

# Exact thermal expectation by commuting annihilators past creators. Each word uses
# (mode,create) pairs; gauge-invariant thermal states have factorial normal moments.
@lru_cache(None)
def thermal_word(word, ns):
    for i in range(len(word)-1):
        if not word[i][1] and word[i+1][1]:
            swapped=word[:i]+(word[i+1],word[i])+word[i+2:]
            result=thermal_word(swapped,ns)
            if word[i][0]==word[i+1][0]:
                result+=thermal_word(word[:i]+word[i+2:],ns)
            return result
    counts=[[0,0] for _ in ns]
    for j,c in word: counts[j][int(c)]+=1
    v=F(1)
    for (ann,cre),n in zip(counts,ns):
        if ann!=cre: return F(0)
        for k in range(1,ann+1):v*=k*n
    return v


def expectation(poly, ns):
    return sum((v*thermal_word(w,ns) for w,v in poly.items()),F(0))


def mul(p,q):
    out={}
    for w,v in p.items():
        for ww,vv in q.items():out[w+ww]=out.get(w+ww,F(0))+v*vv
    return out


def energy(A,d):
    out={}
    for i,j in it.product(range(len(d)),repeat=2):
        for w,v in mul({((i,True),):F(1),():d[i]},
                       {((j,False),):F(1),():d[j]}).items():
            out[w]=out.get(w,F(0))+A[i][j]*v
    return out


def quantum():
    # A=lambda I+B^T B (not necessarily diagonal in the thermal basis).
    checks=0
    for lam,nu,seed in it.product((1,3,9,27),(F(0),F(1,3),F(7,4)),range(1,7)):
        B=[[F((seed+i*3+j*2)%7-3,3) for j in range(3)] for i in range(3)]
        A=[[F(lam if i==j else 0)+sum(B[k][i]*B[k][j] for k in range(3))
              for j in range(3)] for i in range(3)]
        ns=(nu,nu/2,nu+F(1,5))
        ds=[(F(0),)*3,tuple(F((seed+i)%5-2,4) for i in range(3)),
            tuple(F((seed+2*i)%7-3,5) for i in range(3))]
        ws=(F(1,6),F(1,3),F(1,2))
        def moments(d):
            h=energy(A,d)
            return expectation(h,ns),expectation(mul(h,h),ns)
        m0,m20=moments(ds[0]); var0=m20-m0*m0
        pairs=[moments(d) for d in ds]
        m=sum(w*p[0] for w,p in zip(ws,pairs)); m2=sum(w*p[1] for w,p in zip(ws,pairs))
        var=m2-m*m
        shifts=[]; shot=F(0); extra=F(0)
        for w,d in zip(ws,ds):
            Ad=[sum(A[i][j]*d[j] for j in range(3)) for i in range(3)]
            q=sum(d[i]*Ad[i] for i in range(3)); shifts.append(q)
            shot+=w*sum(x*x*(2*n+1) for x,n in zip(Ad,ns))
            extra+=w*q
        classical=sum(w*(q-extra)**2 for w,q in zip(ws,shifts))
        assert m-m0==extra
        assert var-var0==shot+classical
        assert var-var0>=lam*extra
        checks+=1
    print(f'PASS {checks} independent finite-mode thermal word/mixture moment checks, noncommuting A and N allowed')
    # Fixed mean, large frequency: real Gaussian displacement of variance 1/w.
    # One oscillator in vacuum, moments exact via normal ordering and Gaussian fourth moment.
    for w in (1,2,4,8,16,64,256,1024):
        ns=(F(0),)
        # Gaussian conditional mean is w d^2, variance w^2 d^2;
        # E[d^2]=1/w, E[d^4]=3/w^2.
        # Use two exact d values to calibrate conditional polynomial.
        for d in (F(1),F(2,3)):
            H=energy([[F(w)]],[d]); m=expectation(H,ns); m2=expectation(mul(H,H),ns)
            assert m==w*d*d and m2-m*m==w*w*d*d
        assert w*w*F(1,w)+w*w*(F(3,w*w)-F(1,w*w))==w+2
    print('PASS 8 Gaussian shot-noise scaling controls (fixed mean energy, excess variance omega+2)')


if __name__=='__main__':
    geometry(); quantum()
