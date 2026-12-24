"""Optional independent numerical smoke test; not a rigorous interval proof."""
import json
import mpmath as mp

def run():
    mp.mp.dps=45
    rows=[]
    c={1:4,4:-2,5:-1,6:-1}
    def density(t):
        z=mp.exp(-2j*mp.pi*t)
        return mp.re((4*z-2*z**4-z**5-z**6)/(1-z**8/16))
    def theta(u):
        return sum(mp.exp(-mp.pi*u*n*n) for n in range(-50,51))
    for u in (mp.mpf(1)/4, mp.mpf(1), mp.mpf(2)):
        b=sum(mp.mpf(16)**(-k)*cj*mp.exp(-mp.pi*u*(8*k+j)**2)
              for k in range(20) for j,cj in c.items())
        # Periodize the Gaussian, then integrate on one cell. The rational
        # density is evaluated without reusing the original signed sum.
        sewn=mp.quad(lambda t:density(t)*sum(mp.exp(-mp.pi*(t+l)**2/u)
                   for l in range(-10,11)), [0,mp.mpf(1)/4,mp.mpf(1)/2,mp.mpf(3)/4,1])/mp.sqrt(u)
        tr=abs(theta(u)-theta(1/u)/mp.sqrt(u))
        br=abs(b-sewn)
        assert b>0 and tr<mp.mpf("1e-38") and br<mp.mpf("1e-38")
        rows.append({"u":str(u),"theta_absolute_residual":mp.nstr(tr,8),
                     "bbp_absolute_residual":mp.nstr(br,8),"bbp_heat":mp.nstr(b,16)})
    return {"method":"45-digit finite-sum mpmath quadrature; numerical only", "points":rows}

if __name__=="__main__":
    print(json.dumps(run(),indent=2))
