"""Optional high-precision complex checks. Floating diagnostics, not certificates."""
import mpmath as mp
from probe import mellin_diagnostic,mean_rate
mp.mp.dps=70
for k,g in ((1,1),(16,3),(48,7)):
    C=8*(g-1)+5+8*k
    for w in (mp.mpf('0.5'),mp.pi/mp.log(16),mp.mpf('2.75')):
        a1=8*4095+1; a2=8*32767+1
        G=mp.gamma(3+mp.j*w)/2
        mu=mean_rate(k,g);target=-mp.j*w*mp.mpf(mu.numerator)/mu.denominator
        e=[]
        for n,a in ((4095,a1),(32767,a2)):
            f=mellin_diagnostic(n,k,g,w,mp)
            ff=mellin_diagnostic(n,k,g,-w,mp)
            assert abs(ff-mp.conj(f))<mp.mpf('1e-55')
            err=abs(a*(f/G-1)-target)
            assert err<=C*C*(mp.mpf('24.5')*abs(w)+w*w/2)/a
            e.append(err)
        assert e[1]<e[0]
        print(k,g,mp.nstr(w,10),mp.nstr(e[0],9),mp.nstr(e[1],9))
