from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'principia_convolutionis_causalis'))
import convolution as cc

# No valuation function or accelerated Collatz call in this selector.
# Inputs are the two homogeneous integer coordinates N and P (P a power of 2).
def select(N,P):
    if N<=0 or P<=0 or P&(P-1) or N%P or (N//P)%2!=1:
        raise ValueError('invalid odd integer carrier')
    M=3*N+P
    kmax=M.bit_length()-P.bit_length()+1
    # prefix of legal divisions; includes a guaranteed zero at the end
    d=[int(M%(P<<k)==0) for k in range(kmax+1)]
    assert d[0]==1 and d[-1]==0
    b=[v-w for v,w in zip(d,d[1:])]
    assert sum(b)==1 and all(z in (0,1) for z in b)
    g=cc.order(1,F(1,2),b,forward=False)[0]
    # Two half-order convolutions also reproduce the selector.
    half=cc.order(F(1,2),F(1,2),b,forward=False)
    assert cc.order(F(1,2),F(1,2),half,forward=False)[0]==g
    return g,b.index(1)

def certify(z):
    if z.denominator!=1 or z<=0 or z.numerator%2!=1:
        raise ValueError('not an exact positive odd integer')
    return z.numerator

def gamma_step(x):
    g,a=select(x,1)
    Q=1/(4*g)
    # One causal Gamma step, normalized real input x.
    X=cc.order(1,F(3,4),[x,F(1,4)])[1]
    z=1+(X-Q)/Q
    return certify(z),a

def run(x):
    q=F(3,4);N=x;P=1;S=1
    Q=[F(1)];X=[F(x)];ys=[x];word=[]
    e=[F(0)]
    for n in range(1,5001):
        if ys[-1]==1: break
        # Selection from homogeneous coordinates; no prior folded y supplied.
        g,a=select(N,P)
        # This is a one-step streaming evaluation of native Gamma.
        X.append(q*X[-1]+Q[-1]/4)
        Q.append(Q[-1]/(4*g))
        y=certify(X[-1]/Q[-1])
        e.append(q*e[-1]+Q[-2]-Q[-1])
        # Advance the exact integer lift independently of the fold.
        N=3*N+P;P*=2**a;S*=4
        assert X[-1]==F(N,S) and Q[-1]==F(P,S)
        assert X[-1]-Q[-1]==q**n*(x-1)+e[-1]
        assert N==P*y
        assert cc.step(ys[-1])==(y,a)  # reference used only for verification.
        word.append(a);ys.append(y)
    assert ys[-1]==1
    f=[F(x)]+[v/4 for v in Q[:-1]]
    assert cc.order(1,q,f)==X
    assert cc.order(-1,q,X)==f
    src=[F(0)]+[v-w for v,w in zip(Q,Q[1:])]
    assert cc.order(1,q,src)==e
    assert cc.order(F(1,2),q,cc.order(F(1,2),q,src))==e
    return len(word),max(ys)

if __name__=='__main__':
    n1=0
    for x in range(1,4096,2):
        assert gamma_step(x)==cc.step(x)
        n1+=1
    # Large valuation positive integer seeds, independently constructed.
    for a in range(2,130,2):
        x=(2**a-1)//3
        assert gamma_step(x)==(1,a)
        n1+=1
    print('single-step Gamma pairs',n1,flush=True)
    seeds=[3,7,15,23,27,29,31,53,97,871,6171,837799,1048575]+list(range(101,301,2))
    s=0
    for x in seeds:
        count,peak=run(x);s+=count
        if x in [27,31,837799]:print('seed',x,'steps',count,'peak',peak,flush=True)
    print('closed Gamma paths',len(seeds),'steps',s,flush=True)
