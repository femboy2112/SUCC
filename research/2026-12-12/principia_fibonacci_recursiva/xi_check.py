"""Independent mpmath smoke checks; analytic estimates in REFLECTION.md are the proof."""
import json
import mpmath as mp


def theta(q,t):
    return mp.fsum(mp.exp(-t*q*q/mp.pi*mp.sin(mp.pi*n/q)**2) for n in range(q))


def xi_ref(s):
    return s*(s-1)/2*mp.pi**(-s/2)*mp.gamma(s/2)*mp.zeta(s)


def xi_finite(q,s):
    vals=[]
    for n in range(1,q//2+1):
        a=q*q/mp.pi*mp.sin(mp.pi*n/q)**2
        weight=1 if 2*n==q else 2
        vals.append(weight*mp.fsum(a**(-v)*mp.gammainc(v,a,mp.inf) for v in (s/2,(1-s)/2)))
    return mp.mpf('.5')+s*(s-1)/4*mp.fsum(vals)


def theta_limit(t):
    return 1+2*mp.fsum(mp.exp(-mp.pi*t*n*n) for n in range(1,100))


def main():
    mp.mp.dps=45
    points=[mp.mpf('2.25'),mp.mpc('0.5','3.25'),mp.mpc('-0.75','1.5'),mp.mpc('1.25','-2.5')]
    rec=[]; cases=0
    for q in (5,8,13,21,34,55,89,144):
        err=[]
        for s in points:
            a=xi_finite(q,s)
            assert abs(a-xi_finite(q,1-s))<mp.mpf('1e-42')
            err.append(abs(a-xi_ref(s)))
            cases+=1
        assert xi_finite(q,mp.mpf(0))==xi_finite(q,mp.mpf(1))==mp.mpf('.5')
        rec.append(dict(q=q,max_error=mp.nstr(max(err),13),scaled_error=mp.nstr(q*q*max(err),13)))
    assert mp.mpf(rec[-1]['max_error'])<mp.mpf(rec[0]['max_error'])
    # Separately evaluate the entire positive kernel integral using the original integer source.
    def kernel(x):
        t=mp.exp(2*x)
        return 2*mp.exp(x/2)*mp.fsum((4*a*a-6*a)*mp.exp(-a) for a in (mp.pi*n*n*t for n in range(1,20)))
    kerr=[]
    for s in points:
        # x>3 has negligible tail at this precision; this is only a smoke test.
        v=mp.quad(lambda x:kernel(x)*mp.cosh((s-mp.mpf('.5'))*x),[0,1,2,3])
        e=abs(v-xi_ref(s)); assert e<mp.mpf('1e-39'); kerr.append(mp.nstr(e,8))
    # Scale mutation: same root lattice, incorrect Gaussian normalization.
    t=mp.mpf('1.7'); scale=mp.mpf('2')
    wrong=abs(theta_limit(scale*t)-theta_limit(scale/t)/mp.sqrt(t))
    assert wrong>mp.mpf('.01')
    # The nontrivial finite q has no exact t<->1/t closure with its primal trace.
    q=13; t=mp.mpf('.25')
    finite_defect=abs(theta(q,t)-theta(q,1/t)/mp.sqrt(t)); assert finite_defect>mp.mpf('.001')
    # Check derivative boundary via differentiation of the true zeta formula near s=1.
    expected=(mp.euler+2-mp.log(4*mp.pi))/4
    def regular(s):
        return mp.mpf('.5') if s==1 else xi_ref(s)
    slope=mp.diff(regular,mp.mpf(1),method='quad',radius=mp.mpf('.02'))
    assert abs(slope-expected)<mp.mpf('1e-40')
    print(json.dumps(dict(finite_xi_cases=cases,approximants=rec,positive_kernel_errors=kerr,wrong_scale_defect=mp.nstr(wrong,14),finite_reciprocal_defect=mp.nstr(finite_defect,14),boundary_derivative=mp.nstr(slope,18)),indent=2))

if __name__=='__main__': main()
