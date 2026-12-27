"""Native word-image lattice, strict merger certificates and pole pressure."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import sys,json,math
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'principia_transitionis_ramorum'))
import branch_probe as tr
cc=tr.cc;ig=tr.ig

def mark(w):
    n,A,C,_,_=cc.mark(w);H=3**n;P=2**A
    return n,A,C,H,P,C*pow(P,-1,H)%H

def inverse(w,y):
    n,A,C,H,P,s=mark(w)
    if type(y)!=int or y<=0 or y%2==0 or y%H!=s:raise ValueError('not a positive odd output on word lattice')
    x=(P*y-C)//H
    actual,history=cc.itinerary(x,n)
    assert x>0 and x%2==1 and actual==tuple(w) and history[-1]==y
    return x

def meeting(u,v):
    n,A,C,H,P,s=mark(u);m,B,D,K,S,t=mark(v)
    if (s-t)%min(H,K):return None
    L=max(H,K);z=s if H>=K else t
    y=z if z%2 else z+L
    coeff=P*K-S*H;offset=D*H-C*K
    return y,2*L,coeff,offset,H*K

def blocks(x,J):
    out=[];w=();Q=F(1);Z=F(x-1);Y=F(x+1);seed=x;G=0
    for j in range(J):
        r,b,t,y,H,U,P,C,D=tr.branch(x);g=int(r>=2);G+=g
        aseq=tr.block_word(r,t);w+=aseq
        Y=F(H,4**r)*Y+Q*F(P-U,4**r)
        new=F(H,4**r)*Z+Q*F(2*H-U-P,4**r)
        assert 0<=new<=F(3,4)*F(4,5)**g*Z
        assert new<=F(3,4)*F(5,6)**(r-1)*Z
        Q*=F(P,4**r);Z=new
        assert Z==Q*(y-1) and Y==Q*(y+1)
        assert Z<=F(3,4)**(j+1)*F(4,5)**G*(seed-1)
        n,A,K,h,p,_=mark(w);rn=cc.valuation(y+1);bn=(y+1)//2**rn
        assert h*seed+K+p==2**(A+rn)*bn
        out.append((x,r,b,t,y,str(Q),str(Z),str(Y),n,A,K,rn,bn,G))
        x=y
        if x==1:break
    return out

def pole(w,x):
    n,A,C,H,P,_=mark(w)
    return (H-P)*x+C,A

def test_poles():
    count=0;cases=[]
    for n in range(1,4):
        for w in product(range(1,5),repeat=n):
            _,A,C,H,P,_=mark(w)
            for x in range(1,100,2):
                d,_=pole(w,x)
                for j in range(1,4):
                    actual=cc.itinerary(x,n*j)[0]==w*j
                    assert actual==(d%2**(A*j+1)==0)
                    count+=1
    for j in (1,2,4,8,16,32,64):
        w=(1,1,2)*j;x,M=cc.cylinder(w)
        assert x>0 and (11*x+19)%2**(4*j+1)==0
        assert cc.itinerary(x,3*j)[0]==w
        cases.append((j,x,M,cc.valuation(11*x+19),cc.itinerary(x,3*j)[1][-1]))
    return count,cases

def test_meetings():
    words=[()]+[w for n in range(1,4) for w in product(range(1,5),repeat=n)]
    compatible=incompatible=0;example=[]
    for u in words:
        for v in words:
            row=meeting(u,v)
            if row is None:
                incompatible+=1;continue
            y,step,E,F0,den=row
            for z in (y,y+step,y+7*step):
                x=inverse(u,z);q=inverse(v,z)
                assert (x-q)*den==E*z+F0
                if E>=0 and E*y+F0>0:assert x>q
            compatible+=1
    # known smaller seed, different lengths and unequal normalized precision
    for x in range(3,256,2):
        w,ys=cc.itinerary(x,7)
        for j in range(1,8):
            u=w[:j];y=ys[j]
            for v in words:
                n,A,C,H,P,s=mark(v)
                if y%H!=s:continue
                z=inverse(v,y)
                if z<x:
                    example.append((x,u,z,v,y));break
            else:continue
            break
    return compatible,incompatible,example[:20]

def test_phases():
    _,R,L,_,_=list(cc.talisman_rows(70))[-1]
    mods=[d for d in (3,5,7,9,11,13,17,19,23,25,27,29,31,49) if L%d==0]
    count=0
    for x in range(3,128,2):
        u,ys=cc.itinerary(x,5);y=ys[-1]
        # Choose same word with translated input; nonzero difference control.
        n,A,C,H,P,s=mark(u)
        for z in (x,x+2**(A+1)):
            D=P*(H*x+C)-P*(H*z+C)
            for d in mods:
                p=lambda e:cc.masked_report(R,e,d)
                assert p(D)==(P*(H*p(x)+p(C))-P*(H*p(z)+p(C)))%1
                b=2**(A+2);M=b*d
                residue=(D%b + b*((int(p(D)*d)-D%b)*pow(b,-1,d)%d))%M
                assert residue==D%M
                count+=1
    # real different marked histories 7 and 15 meet at 5
    u=(1,1,2,3);v=(1,1,1,5)
    assert cc.itinerary(7,4)[0]==u and cc.itinerary(15,4)[0]==v
    a,_,C,H,P,_=mark(u);b,_,D,K,S,_=mark(v)
    assert S*(H*7+C)==P*(K*15+D)
    Q=F(P,4**a);q=F(S,4**b)
    left=cc.itinerary(7,4)[1][-1]; right=cc.itinerary(15,4)[1][-1]
    assert Q!=q and Q*(left-1)*q==q*(right-1)*Q
    # Bad aperture alias, then a discriminating odd modulus and signed decode.
    delta=-P*H*2**(cc.mark(u)[1]+1)*5
    assert delta!=0 and cc.masked_report(R,delta,5)==0 and cc.masked_report(R,delta,7)!=0
    b2=2**(abs(delta).bit_length()+2); m=b2*7
    residue=(delta%b2+b2*((int(cc.masked_report(R,delta,7)*7)-delta%b2)*pow(b2,-1,7)%7))%m
    assert residue-m==delta
    for d in mods:
        assert cc.masked_report(R,S*(H*7+C)-P*(K*15+D),d)==0
        count+=1
    return count

def test_rewrite():
    count=0
    for i in range(1,6):
        h=2*3**(i-1)
        for a in (1,2,3):
            w=(1,)*(i-1)+(a+h,);v=(1,)*(i-1)+(a,)
            y=meeting(w,v)[0]
            x=inverse(w,y);z=inverse(v,y);assert z<x
            count+=1
    for i in range(1,5):
        gap=2*3**i
        u=(1,)*(i-1)+(1,1+gap,2)
        v=(1,)*(i-1)+(1+gap,1,2)
        y=meeting(u,v)[0];x=inverse(u,y);z=inverse(v,y)
        assert z<x
        count+=1
    return count

def run():
    p,cases=test_poles();comp,incomp,examples=test_meetings()
    archives={str(x):blocks(x,80) for x in (7,15,27,31,97,871,6171,837799)}
    n=sum(len(blocks(x,10)) for x in range(1,2048,2))
    assert F(2,4)*F(12,10)==F(3,5) # sharp x=11
    assert blocks(11,1)[0][4]==13 and F(blocks(11,1)[0][6])==6
    return {'repeat_checks':p,'periodic_prefixes':cases,'compatible_word_pairs':comp,'incompatible_word_pairs':incomp,'actual_smaller_mergers':examples,'two_rate_rows':n,'rewrite_controls':test_rewrite(),'paired_phase_controls':test_phases(),'archives':archives}
if __name__=='__main__':print(json.dumps(run(),indent=2))
