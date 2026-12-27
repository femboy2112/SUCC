"""Exact chronological cut grading, signed carrier and debt-refined reciprocal zeta."""
from pathlib import Path
import sys, json
from fractions import Fraction as F
from itertools import combinations
from math import comb
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'principia_maximitatis_causalis'))
import maximitas as mc
cc=mc.cc

def word(A,S):
    S=tuple(sorted(S))
    if A<1 or any(not 0<i<A for i in S) or len(set(S))!=len(S):
        raise ValueError('invalid clock cuts')
    t=(0,)+S+(A,)
    return tuple(b-a for a,b in zip(t,t[1:]))

def cuts(w):
    return tuple(sum(w[:i]) for i in range(1,len(w)))

def cube(A):
    return [s for k in range(A) for s in combinations(range(1,A),k)]

def op(j,create,S):
    if (j in S)==create:return None
    return (-1)**sum(i<j for i in S),tuple(sorted(set(S)^{j}))

def chain(S,*ops,keep=None):
    sign=1
    for j,create in ops:
        v=op(j,create,S)
        if v is None:return {}
        a,S=v
        if keep is not None and S not in keep:return {}
        sign*=a
    return {S:sign}

def anti(S,a,b,keep=None):
    out=Counter(chain(S,a,b,keep=keep))
    out.update(chain(S,b,a,keep=keep))
    return {k:v for k,v in out.items() if v}

def mark(A,S):
    w=word(A,S)
    n,_,C,_,_=cc.mark(w)
    return n,2**A,3**n,C

def insert_delta(A,S,j):
    n,P,H,C=mark(A,S)
    assert j not in S and 0<j<A
    return 2*sum(3**(n-1-i)*2**s for i,s in enumerate((0,)+S) if s<j)+3**sum(s>j for s in S)*2**j

def debt(A,S,f=55,g=34):return f*(len(S)+1)-g*A

def state(A,S,q):
    w=word(A,S);x,dx,y,dy=cc.lattice(w)
    x+=dx*q;y+=dy*q
    ww,xs=mc.trace(x,len(w))
    assert ww==w and xs[-1]==y
    return x,y

def cycle(A,S):
    n,P,H,C=mark(A,S);d=P-H
    if C%d:return None
    x=C//d
    xx,w,xs=mc.boundary(x,n,A,C)
    assert xx==x and cuts(w)==S
    return x

def cycle_scan(N):
    rows=[];primitive=set()
    for n in range(1,N+1):
        counts=Counter();checked=0
        for A in range(n,2*n+1):
            for S in combinations(range(1,A),n-1):
                checked+=1;x=cycle(A,S)
                if x is None:continue
                E=debt(A,S);sgn=1 if x>0 else -1
                assert E<0 if x==1 else E>0
                counts[(sgn,A,E)]+=1
                xs=mc.trace(x,n)[1][:-1]
                p=next(k for k in range(1,n+1) if n%k==0 and xs==xs[:k]*(n//k))
                primitive.add(tuple(xs[xs.index(min(xs[:p])):p]+xs[:xs.index(min(xs[:p]))]))
        rows.append(dict(n=n,words=checked,counts=[[*k,v] for k,v in sorted(counts.items())]))
    return rows,sorted(primitive)

def fib_coeff(s,r,N):
    a=cc.coefficients(s,N)
    return [F(r)**l*sum((a[j]*comb(j,l-j) for j in range((l+1)//2,l+1)),F()) for l in range(N)]

def conv(c,v):
    return [sum((c[j]*v[i-j] for j in range(i+1)),F()) for i in range(len(v))]

def matrices(A,S):
    w=word(A,S);x,dx,_,_=cc.lattice(w)
    n,_,_,ps,cs=cc.mark(w)
    ends=cuts(w)+(A,)
    out=[]
    for i in range(A+1):
        k=sum(j<=i for j in ends);H=3**k
        # homogeneous chart B=M_prefix [[2P,x_w],[0,1]]
        out.append((F(H*dx),F(H*x+cs[k]),F(ps[k])))
    return out

def action(b,v):
    a,c,d=b;x,y=v
    return a*x+c*y,d*y

def inverse(b):
    a,c,d=b
    return 1/a,-c/(a*d),1/d

def unpack(b,v):return action(inverse(b),v)

def transport(b,c,v):return action(b,unpack(c,v))

def gamma_cov(B,c,V):
    return [tuple(sum((c[i-j]*transport(B[i],B[j],V[j])[k] for j in range(i+1)),F()) for k in range(2)) for i in range(len(V))]

def gamma_check(A,S,q):
    B=matrices(A,S);c=fib_coeff(F(1,2),F(1,3),A+1);ci=fib_coeff(F(-1,2),F(1,3),A+1)
    V=[action(b,(q,1)) for b in B];G=gamma_cov(B,c,V)
    assert gamma_cov(B,ci,G)==V
    w=word(A,S);x,y=state(A,S,q);xs=mc.trace(x,len(w))[1]
    ends=cuts(w)+(A,)
    assert [v[0]/v[1] for v in V]==[xs[sum(j<=i for j in ends)] for i in range(A+1)]
    # Both channels vary with lag: independent pullback check.
    raw=[(q+i*i,1-i) for i in range(A+1)]
    X=[action(b,v) for b,v in zip(B,raw)]
    out=gamma_cov(B,c,X)
    expected=list(zip(*(conv(c,[v[k] for v in raw]) for k in range(2))))
    assert out==[action(b,v) for b,v in zip(B,expected)]
    for j in range(1,A):
        T=tuple(sorted(set(S)^{j}));BT=matrices(A,T)
        VT=[transport(t,b,v) for t,b,v in zip(BT,B,V)]
        assert gamma_cov(BT,c,VT)==[transport(t,b,v) for t,b,v in zip(BT,B,G)]
    return dict(A=A,S=S,q=q,states=xs,homogeneous=[[str(z) for z in v] for v in V],gamma=[[str(z) for z in v] for v in G])

def masks(A,S,q,R,D):
    n,P,H,C=mark(A,S);x,y=state(A,S,q);w=word(A,S)
    tape=mc.mask_tape(x,w,R,D)
    v=[x,y,C,debt(A,S),q,*cuts(w),*tape['states']]
    L=max(1,*map(abs,v));b=2**(2*L).bit_length();d=27
    report=[]
    for z in v:
        ph=cc.masked_report(R,z,d);r=int(d*ph)
        residue=(z%b+b*((r-z%b)*pow(b,-1,d)%d))%(b*d)
        assert cc.signed_decode(residue,b*d,L)==z
        assert cc.masked_report(R,z+d,d)==ph and (z+d)%b!=z%b
        report.append([z,z%b,str(ph)])
    div=abs(P-H)
    assert cc.masked_report(R,C,div)==F(C%div,div)
    return dict(A=A,S=S,q=q,L=L,b=b,d=d,values=report,born_cycle_modulus=D%div==0,cycle_modulus=div,cycle_phase=str(cc.masked_report(R,C,div)),native=tape)

def run():
    ncar=nedits=nstate=0
    for A in range(1,9):
        for S in cube(A):
            for q in (-2**40,-1,0,2**40):
                x,y=state(A,S,q);assert (x>0)==(q>=0)==(y>0);nstate+=1
            for j in range(1,A):
                if j not in S:
                    T=tuple(sorted(S+(j,)))
                    assert mark(A,T)[3]-mark(A,S)[3]==insert_delta(A,S,j)
                    assert debt(A,T)-debt(A,S)==55;nedits+=1
                for k in range(1,A):
                    for a in (False,True):
                        for b in (False,True):
                            assert anti(S,(j,a),(k,b))==({S:1} if j==k and a!=b else {})
                            ncar+=1
        for t in (F(1),F(2),F(2,3)):
            z=F(3,5);lhs=sum(((-1)**len(S)*z**(len(S)+1)*t**debt(A,S) for S in cube(A)),F())
            assert lhs==z*t**(55-34*A)*(1-z*t**55)**(A-1)
    keep={S for S in cube(3) if cycle(3,S) is not None}
    assert keep=={(1,),(2,),(1,2)}
    assert anti((2,),(1,True),(2,False),keep)=={(1,):-1}
    assert anti((1,),(1,False),(1,True),keep)=={}
    # Cross-clock seam and carry: independent chronological insertion and affine replay.
    joins=0
    for A in range(1,5):
        for B in range(1,5):
            for S in cube(A):
                for T in cube(B):
                    J=S+(A,)+tuple(A+j for j in T)
                    u,v=word(A,S),word(B,T)
                    assert word(A+B,J)==u+v
                    n,P,H,C=mark(A,S);m,Q,K,E=mark(B,T)
                    assert mark(A+B,J)==(n+m,P*Q,H*K,K*C+P*E)
                    for x in (F(-7,5),F(3,11)):
                        y=(H*x+C)/P
                        assert (K*y+E)/Q==(H*K*x+K*C+P*E)/(P*Q)
                        # reflected inverse (not forward signed Collatz).
                        assert (P*(-y)+C)/H==-x
                    joins+=1
    assert 7**21<2**13*3**29 and 3**34<2**55
    small=[]
    for x in range(1,13,2):
        y=x;t=[x]
        while y!=1 and len(t)<100:
            y,_=mc.step(y);t.append(y)
        assert y==1;small.append(t)
    rows,primitive=cycle_scan(10)
    assert {frozenset(p) for p in primitive}=={frozenset(p) for p in [(1,),(-1,),(-5,-7),(-17,-25,-37,-55,-41,-61,-91)]}
    # Independent replay of known cycles against full enumerator counts.
    for row in rows:
        n=row['n'];expected=Counter()
        for p in primitive:
            if n%len(p)==0:
                w,xs=mc.trace(p[0],n);assert xs[-1]==p[0]
                A=sum(w);expected[(1 if p[0]>0 else -1,A,55*n-34*A)]+=len(p)
        assert row['counts']==[[*k,v] for k,v in sorted(expected.items())]
    source=list(cc.talisman_rows(100))[-1];_,R,D,_,_=source
    fixtures=[(3,(1,),-1),(5,(2,4),0),(8,(1,2,5),-2**32),(9,(1,4,8),2**32),(4,(2,),0),(7,(1,2,3,5),-1)]
    gamma=[gamma_check(*f) for f in fixtures]
    masked=[masks(*f,R,D) for f in fixtures]
    return dict(car_checks=ncar,carry_edits=nedits,signed_carriers=nstate,joins=joins,small_positive=small,cycle_rows=rows,primitive=primitive,compressed_counterexample=dict(A=3,allowed=sorted(keep),mixed= str(anti((2,),(1,True),(2,False),keep))),gamma=gamma,talisman=masked,source_row=100,source_R=str(R),source_D=str(D))

if __name__=='__main__':
    result=run()
    p=Path(__file__).with_name('receipt.json')
    p.write_text(json.dumps(result,indent=2,default=str)+'\n')
    print({k:v for k,v in result.items() if k in ('car_checks','carry_edits','signed_carriers','primitive','compressed_counterexample')})
    print('cycle words:',sum(r['words'] for r in result['cycle_rows']))
