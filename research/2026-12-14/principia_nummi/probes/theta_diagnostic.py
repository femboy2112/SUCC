"""Finite numerical diagnostic only; no zero search, no rigorous quadrature."""
import json
import mpmath as mp
mp.mp.dps = 40

def K(u):
    a = mp.pi * mp.exp(2*u)
    return mp.exp(u/2) * mp.fsum((4*(a*n*n)**2-6*a*n*n)*mp.exp(-a*n*n) for n in range(1,9))

def integ(z, k=0):
    return mp.quad(lambda u: K(u)*u**k*(mp.exp(z*u)+(-1)**k*mp.exp(-z*u)), [0,mp.mpf('.25'),mp.mpf('.5'),1,2,3])

def xi(z):
    s=z+mp.mpf('.5')
    return s*(s-1)*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s)/2

rows=[]
for tau in map(mp.mpf,['0','.25','1.5']):
    Z=integ(tau); mu=integ(tau,1)/Z; var=integ(tau,2)/Z-mu**2
    for t in map(mp.mpf,['.5','1','3']):
        z=tau+1j*t
        a=integ(z)/Z; da=integ(z,1)/Z-mu*a
        a2=integ(tau+2j*t)/Z
        defect=1-abs(a)**2; tangent=abs(da)**2/var
        gap=defect-tangent
        phasegap=defect-abs(a2-a*a)
        err=abs(integ(z)-xi(z))
        assert gap>0 and phasegap>=0 and err<mp.mpf('1e-30')
        rows.append(dict(tau=str(tau),t=str(t),abs_a=mp.nstr(abs(a),18),tangent=mp.nstr(tangent,18),remainder=mp.nstr(gap,18),doubling_slack=mp.nstr(phasegap,18),xi_error=mp.nstr(err,6)))
print(json.dumps(dict(status='floating quadrature diagnostic, not a certificate',mpmath=mp.__version__,dps=mp.mp.dps,integer_theta_cutoff=8,u_cutoff=3,rows=rows),indent=2))
