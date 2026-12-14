import mpmath as mp
mp.mp.dps=40
def consts(d):
    h=mp.mpf(d)-mp.mpf(1)/2; C=h*h-mp.mpf(1)/4; return h,C
def s_closed(y,d):
    h,C=consts(d); e=y-h; D=y*y-C; sC=mp.sqrt(C)
    Ka=mp.acosh(h/sC)/2+sC*mp.acos(sC/h)/(2*h)+mp.log(4*h)/(4*h)
    return (h*mp.acosh(y/sC)+sC*mp.acos(sC/y)-mp.log((mp.mpf(1)/4+h*e+mp.sqrt(D)/2)/e)/2)/(2*h)-Ka
def s_int(y,d):
    # independent: s(y)= (1/4h)log((y-h)/(2h)) + int_h^y [ds/dy - 1/(4h(t-h))] dt
    h,C=consts(d)
    # integrand in e=t-h, written cancellation-free: sqrt(D)/(2t e) - 1/(4he) = (4h^2 D - t^2)/(2te*4h*(2h sqrt(D)+t)) = (4h^2-1)(t+h)/(8h t (2h sqrt(D)+t))
    f=lambda e: (4*h*h-1)*(2*h+e)/(4*h*(h+e)*(2*h*mp.sqrt((h+e)**2-C)+h+e))
    e=y-h; pts=sorted(set([mp.mpf(0),e]+[p for p in (mp.mpf('1e-6'),mp.mpf(1)) if p<e]))
    return mp.log(e/(2*h))/(4*h)+mp.quad(f,pts)
def aplus_int(d):
    h,C=consts(d)
    # 2s - log(y-h) -> -log a_+ ; compute s(Y) at large Y plus tail integral of (ds/dy - 1/(2(y-h)))
    Y=mp.mpf(10)
    g=lambda t: mp.sqrt(t*t-C)/(2*t*(t-h)) - 1/(2*(t-h))
    Linf=s_int(Y,d)-mp.log(Y-h)/2+mp.quad(g,[Y,mp.inf])
    return mp.e**(-2*Linf)
for d in (2,3,5):
    h,C=consts(d)
    errs=[abs(s_closed(y,d)-s_int(y,d)) for y in (h+mp.mpf('1e-8'),h+mp.mpf('0.01'),h+1,h+10,h+1000)]
    print(d,"max|closed-int|=",mp.nstr(max(errs),5),"a_+ =",mp.nstr(aplus_int(d),12))
