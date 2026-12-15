import mpmath as m
m.mp.dps=45
worst={}
def ck(k,x,tol=m.mpf('1e-35')):
    e=abs(x);worst[k]=max(worst.get(k,0),e);assert e<tol,(k,e)
for N in (1,3,20,100):
    for s in (m.mpf('.5'),m.mpf('1.3'),m.mpf('-1.7'),1j*m.mpf('.9')):
        logs=sum(s*m.log(n)+(1-s)*m.log(n+1)-m.log(n+1-s) for n in range(1,N+1))
        predicted=m.loggamma(2-s)+s*m.loggamma(N+1)+(1-s)*m.loggamma(N+2)-m.loggamma(N+2-s)
        ck('finite-Gamma-moments',m.exp(logs)-m.exp(predicted))
for s in (m.mpf('.5'),m.mpf('1.3'),m.mpf('-1.7'),1j*m.mpf('.9')):
    # Initial endpoint integral at s=1.3 missed 1e-35 tolerance by 1.73e-35.
    # Smooth the integrable power singularity by y=t^10 on [0,1].
    direct=m.quad(lambda t:10*t**(10*(2-s)-1)*m.exp(-t**10),[0,1])+m.quad(lambda y:y**(1-s)*m.exp(-y),[1,m.inf])
    ck('limit-integral',direct-m.gamma(2-s))
for z in (-2,-.4,0,.8,2):
    y=m.exp(-z)
    direct=m.quad(lambda w:w*m.exp(-w),[y,m.inf])
    ck('second-extreme-CDF',direct-(1+y)*m.exp(-y))
ck('forward-KL',m.quad(lambda y:-m.log(y)*m.exp(-y),[0,1,m.inf])-m.euler)
ck('reverse-KL',m.quad(lambda y:m.log(y)*y*m.exp(-y),[0,1,m.inf])-(1-m.euler))
ck('Hellinger',m.quad(lambda y:m.sqrt(y)*m.exp(-y),[0,1,m.inf])-m.sqrt(m.pi)/2)
for k,v in sorted(worst.items()):print(k,m.nstr(v,8))
print("coherence",m.nstr(m.sqrt(m.pi)/2,25),"squared gap",m.nstr(2-m.sqrt(m.pi),25))
