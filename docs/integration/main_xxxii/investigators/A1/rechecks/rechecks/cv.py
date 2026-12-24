import sys; sys.path.insert(0,'/home/claude/scratch/A1/rechecks')
from weil import PI,GAMMA,c0,D
import math
from decimal import getcontext
# CV-05
R=D(1)/14; H=2*R
tail=sum(2*(-(2*D(n)+D('0.5'))*H).exp()/(2*D(n)+D('0.5')) for n in range(128))
# exact tail int_H^inf K = 2[atanh(e^{-H/2})+atan(e^{-H/2})]
w=(-H/2).exp()
def atan(x):
    s=D(0); t=x; n=1; sg=1
    while abs(t)>D(10)**-55: s+=sg*t/n; t*=x*x; n+=2; sg=-sg
    return s
exact_tail=2*(((1+w)/(1-w)).ln()/2+atan(w))
chain=sum((1-D(math.cos(math.pi/(j+1))))*D(j/(j-1)).ln() for j in range(2,21))
chain_exact=D(0)
for j in range(2,21):
    t=PI/(j+1); c=D(0); term=D(1); k=0
    while abs(term)>D(10)**-50: c+=term; k+=2; term=-term*t*t/((k-1)*k)
    chain_exact+=(1-c)*(D(j)/D(j-1)).ln()
sinh=lambda x:((x).exp()-(-x).exp())/2
lb_paper=c0+tail+(-R).exp()*chain_exact-2*(sinh(R)-R)  # uses 128-term tail and exact cos (paper used t^2/2-t^4/24 lower)
lb_exact=c0+exact_tail+(-R).exp()*chain_exact-2*(sinh(R)-R)
# with paper's cosine deficit lower bound
cd=sum((((PI/(j+1))**2/2-(PI/(j+1))**4/24))*(D(j)/D(j-1)).ln() for j in range(2,21))
lb_paper2=c0+tail+(-R).exp()*cd-2*(sinh(R)-R)
print('CV05 lower bound (paper method)',lb_paper2,' exact-cos/128tail',lb_paper,' exact tail',lb_exact)
# CV-06 constants K=64, tau=log2/512 ; parity version K=128 tau=log2/1536
L2=D(2).ln(); w2=L2/D(2).sqrt()
for K,m in [(64,512),(128,1536)]:
    tau=L2/m; beta=c0+sum(2/(2*D(n)+D('0.5')) for n in range(K))
    d=beta-w2-tau**2/2*sum(2*D(n)+D('0.5') for n in range(K))-tau**2/8
    c2=tau**2/8*(K+1)**2
    print('CV06 K',K,'d=',d,'c^2=',c2)
print('support',D(65)/64*L2, D(35)/32*L2, 'log3',D(3).ln())
