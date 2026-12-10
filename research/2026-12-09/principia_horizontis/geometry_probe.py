"""Symbolic Oily horizon and dilaton equations; native finite-clock diagnostics."""
import json
import sympy as s
import mpmath as mp


def symbolic():
    y,r=s.symbols('y r', positive=True)
    Y=r-s.Rational(1,2); K=2*r-1; A=r*(r-1)
    D=1-A/y**2; F=2*(y-Y); B=1-(r-1)/y; C=(r-1)/y**2
    assert s.simplify(B**2+F*C-D)==0
    assert s.simplify(D.subs(y,Y)-1/(4*Y**2))==0
    assert s.simplify(B.subs(y,Y)-1/K)==0
    assert s.simplify(C.subs(y,Y)*F.subs(y,Y))==0
    R=s.diff(D,y)/D**2
    assert s.simplify(R-2*A*y/(y**2-A)**2)==0
    assert s.simplify(R.subs(y,Y)-16*A*K)==0
    d=s.symbols('d',positive=True)
    # First-order native outgoing-null residual on the predicted separatrix.
    q=s.symbols('q')
    u=-K*d/2
    assert s.simplify(K*u+K*d*r+u)==0
    assert s.simplify(u+d*r-d/2)==0
    # Independent tensor calculation in the regular Eddington-Finkelstein chart.
    v,x=s.symbols('v x',real=True); f=s.Function('f')(x)
    coords=(v,x); g=s.Matrix([[-f,1],[1,0]]); gi=g.inv()
    ch=[[[s.simplify(sum(gi[i,l]*(s.diff(g[l,k],coords[j])+s.diff(g[l,j],coords[k])-s.diff(g[j,k],coords[l]))/2 for l in range(2))) for k in range(2)] for j in range(2)] for i in range(2)]
    Ric=s.Matrix(2,2,lambda j,k:s.simplify(sum(s.diff(ch[i][j][k],coords[i])-s.diff(ch[i][j][i],coords[k])+sum(ch[i][i][l]*ch[l][j][k]-ch[i][k][l]*ch[l][j][i] for l in range(2)) for i in range(2))))
    scalar=s.simplify(sum(gi[i,j]*Ric[i,j] for i in range(2) for j in range(2)))
    H=s.Matrix(2,2,lambda i,j:-ch[1][i][j]); box=s.simplify(sum(gi[i,j]*H[i,j] for i in range(2) for j in range(2)))
    assert s.simplify(scalar+s.diff(f,x,2))==0
    assert s.simplify(box-s.diff(f,x))==0
    assert all(s.simplify(e)==0 for e in g*box-H-g*s.diff(f,x)/2)
    assert s.simplify(scalar+s.diff(s.diff(f,x),x))==0
    return dict(stationary_checks=8,ef_checks=4,scalar=str(scalar),box_dilaton=str(box),metric_eom='zero',horizon='r-1/2',surface_gravity='2*r-1')


def native(lags,N):
    r=len(lags)+2; D=mp.mpf(7+8*sum(lags))/2; K=2*r-1; Y=mp.mpf(r)-mp.mpf('.5')
    def correction(v):
        if v==0:return mp.mpf(1)
        t=mp.exp(-v); out=t*(-mp.expm1(-v)/v)/(4*(1-t+t*t/2)*(1-t*t/2))
        for a in lags:out*=(-mp.expm1(-8*a*v)/(8*a*v))
        return out
    def moment(j):
        return mp.quad(lambda y:y**(r-1+j)*mp.exp(-y)*correction(y/N),[0,1,4,12,40,mp.inf])
    a0,a1,a2=(moment(j) for j in range(3)); A=a2/a0-(a1/a0)**2
    def logrho(v):
        t=mp.exp(-v);return -v+mp.log(-mp.expm1(-v))-mp.log(4*(1-t+t*t/2)*(1-t*t/2))+sum(mp.log(-mp.expm1(-8*a*v)) for a in lags)
    def coeff(y):
        C=-mp.diff(logrho,y/N,2)/N**2; B=1-y*C; f=A-2*y+y*y*C
        return f,B,C
    def outgoing(y):
        f,B,C=coeff(y); return -f/(B+mp.sqrt(B*B-f*C))
    # A g_tt=0 contour need not itself be null in a time-dependent metric.
    inst=mp.findroot(lambda y:coeff(y)[0],(Y-r*D/N,Y))
    approx=Y-K*D/(2*N)
    resid=outgoing(approx)-K*D/(2*N)
    return dict(lags=lags,N=N,r=r,scaled_variance=float(A),instantaneous_y=float(inst),predicted_y=float(approx),instant_shift_ratio=float(N*(Y-inst)/(r*D)),separatrix_local_residual=float(resid),residual_N2=float(resid*N**2))


def main():
    mp.mp.dps=40
    rows=[native(lags,8*n) for lags in ((),(1,),(1,3)) for n in (64,256,1024,4096)]
    print(json.dumps(dict(schema=1,symbolic=symbolic(),rows=rows,notes='Exact symbolic identities. Native quadratures/root-finding are floating high-precision diagnostics; the local residual does not solve or certify the global null ODE.'),indent=2))


if __name__=='__main__':
    main()
