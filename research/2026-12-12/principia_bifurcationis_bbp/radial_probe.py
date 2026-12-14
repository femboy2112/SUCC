"""Independent exact rational transport checks and numerical moment smoke tests."""
from fractions import Fraction as F
import json
import mpmath as mp


def main():
    checks=0
    for d in range(1,101):
        for i in range(d+1):
            u=F(i,d)
            t=2*u/(1+u*u)
            s=2*u*u/(1+u*u)
            dt=2*(1-u*u)/(1+u*u)**2
            ds=4*u/(1+u*u)**2
            P=-t/(4*(2-t*t))
            Q=(1-s)/(4*(s*s-2*s+2))
            assert 0<=s<=t<=1 and t*t+(1-s)**2==1
            assert 2-t*t==s*s-2*s+2 and -P*dt==Q*ds
            a=1/(4*(t*t-2*t+2))
            q=(1-t)/(4*(t*t-2*t+2))
            assert P+q+a==(1-t)/((2-t*t)*(t*t-2*t+2))
            assert P+q==(t*t-4*t+2)/(4*(2-t*t)*(t*t-2*t+2))
            checks+=1
    mp.mp.dps=45
    P=lambda t:-t/(4*(2-t*t))
    Q=lambda t:(1-t)/(4*(t*t-2*t+2))
    A=lambda t:1/(4*(t*t-2*t+2))
    g=lambda t:(1-t)/((2-t*t)*(t*t-2*t+2))
    G=lambda t:mp.log((2-t*t)/(t*t-2*t+2))/8
    kappa=mp.log(2)/8; alpha=mp.pi/16
    star=2-mp.sqrt(2)
    assert abs(mp.quad(P,[0,1])+kappa)<mp.mpf('1e-42')
    assert abs(mp.quad(Q,[0,1])-kappa)<mp.mpf('1e-42')
    assert abs(mp.quad(A,[0,1])-alpha)<mp.mpf('1e-42')
    assert abs(G(star)-kappa/2)<mp.mpf('1e-42')
    assert abs(mp.quad(lambda t:abs(P(t)+Q(t)),[0,star,1])/2-kappa/2)<mp.mpf('1e-42')
    work=(2*mp.sqrt(2)*mp.log(1+mp.sqrt(2))-mp.log(2)-mp.pi/2)/8
    assert abs(mp.quad(G,[0,1])-work)<mp.mpf('1e-42')
    rows=[]
    for m in (4,8,16,64,256,1024):
        # Integrate in endpoint scale y=m(1-t), with exponential tail.
        pts=[mp.mpf(0),1,4,16,64,m] if m>64 else sorted(set([mp.mpf(0),1,min(4,m),min(16,m),m]))
        def moment(f):
            return mp.quad(lambda y:(1-y/m)**m*f(1-y/m),pts)/m
        p,q,a,full=map(moment,(P,Q,A,g))
        R=-(p+q)
        assert m/(8*mp.mpf((m+1)*(m+2)))<=R<=m/(4*mp.mpf((m+1)*(m+2)))
        assert abs(full-(a-R))<mp.mpf('1e-42')
        assert abs(R-m*mp.quad(lambda y:(1-y/m)**(m-1)*G(1-y/m),pts)/m)<mp.mpf('1e-42')
        # The two normalized endpoint densities cross exactly once since g/A=4(1-t)/(2-t²)
        # is decreasing in t. Bisection brackets the crossing; quadrature is smoke only.
        lo,hi=mp.mpf(0),mp.mpf(m)
        for _ in range(170):
            mid=(lo+hi)/2;t=1-mid/m
            if g(t)/A(t)<full/a: lo=mid
            else: hi=mid
        root=(lo+hi)/2
        tv=mp.quad(lambda y:(1-y/m)**m*(A(1-y/m)/a-g(1-y/m)/full)/m,[0,root])
        rows.append(dict(m=m,scaled_radial_repayment=mp.nstr(m*R,14),scaled_angular=mp.nstr(m*a,14),scaled_full=mp.nstr(m*m*full,14),endpoint_TV=mp.nstr(tv,14)))
    print(json.dumps(dict(exact_transport_checks=checks,normalized_x=mp.nstr(-kappa/alpha,16),radial_TV='1/2',full_vs_angular_TV=mp.nstr(kappa/(2*alpha),16),radial_transport_cost=mp.nstr(work/kappa,16),moment_smoke=rows),indent=2))

if __name__=='__main__': main()
