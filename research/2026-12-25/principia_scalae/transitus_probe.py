"""Native odd Collatz segment returns and BBP twin-center transport.

Exact integer, Fraction, CRT and finite stationary-law checks. The finite
reference Haar law is not a statement about a selected positive orbit.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import gcd,prod
import importlib.util
import json

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("geminitatis_probe",HERE/"geminitatis_probe.py")
GP=importlib.util.module_from_spec(spec);spec.loader.exec_module(GP)
AU,DC=GP.AU,GP.DC

def vp(x,p):
    if x==0:raise ValueError("infinite valuation")
    x=abs(x);r=0
    while x%p==0:x//=p;r+=1
    return r

def odd_T(x):
    a=vp(3*x+1,2)
    return (3*x+1)//2**a,a

def segment(x):
    a=vp(x+1,2);b=vp(x+1,3);c=(x+1)//(2**a*3**b)
    y=2*3**(a+b-1)*c-1
    return a,b,c,y

def ret(C):
    assert C>0 and C%2
    e=vp(3*C-1,2)
    z=(3*C-1)//2**e
    alpha=vp(z+1,2)
    D=3*C+2**e-1
    assert D==2**e*(z+1)
    Cp=3**(alpha-1)*D//2**(e+alpha)
    assert Cp>0 and Cp%2
    v=vp(C,3)+1
    h=vp(2**e-1,3)
    assert h==(0 if e%2 else 1+vp(e,3))
    if v!=h:beta=min(v,h)
    else:beta=h+vp(3*C//3**h+(2**e-1)//3**h,3)
    assert vp(Cp,3)==alpha-1+beta
    return Cp,e,alpha,z,beta,(F(2**e-1,3*C))

def inverse(Cp,e,a):
    num=2**(e+a)*Cp-3**(a-1)*(2**e-1)
    den=3**a
    if num%den:return None
    C=num//den
    if C<=0 or C%2==0:raise AssertionError("positive legal inverse")
    assert ret(C)[:3]==(Cp,e,a)
    return C

def inverse_catalogue(Cp,e,a):
    t=vp(Cp,3)
    return (e%2==0 and 1<=a<=t) or (e%2==1 and a==t+1 and (Cp//3**t)%3==(-1)**t%3)

def carry_controls():
    count=0
    for Cp in range(1,1024,2):
        for e in range(1,9):
            for a in range(1,6):
                assert (inverse(Cp,e,a) is not None)==inverse_catalogue(Cp,e,a)
                count+=1
    resonances=[]
    for e,a in ((2,1),(4,3),(6,2),(12,4)):
        h=vp(2**e-1,3)
        r,M=input_residue(((e,a),))
        for extra in (1,2,4,8,16):
            P=3**(h+extra)
            # D/3 = C+(2**e-1)/3 has exact valuation h+extra-1.
            c=(-(2**e-1)//3+3**(h+extra-1))%P
            C=GP.crt([r,c],[M,P])+M*P
            Cp,ee,aa,z,beta,delta=ret(C)
            assert (ee,aa)==(e,a) and vp(C,3)==h-1
            assert beta==h+extra and vp(Cp,3)==a-1+h+extra
            resonances.append({"e":e,"alpha":a,"h":h,"extra":extra,"C":C,"Cp":Cp})
    return {"inverse_catalogue_checks":count,"arbitrary_carry_controls":resonances}

def word_affine(word):
    A=S=B=0
    for e,a in word:
        B=3**a*B+2**S*3**(a-1)*(2**e-1)
        A+=a;S+=e+a
    return A,S,B

def input_residue(word,u=1,y=1):
    A,S,B=word_affine(word)
    M=2**(S+u)
    return (2**S*y-B)*pow(3**A,-1,M)%M,M

def main_integer(N):
    rows=0;collisions=0;first={};maxe=maxa=0
    for x in range(1,N+1,2):
        a,b,c,y=segment(x);z=x
        for j in range(a-1):
            assert z==2**(a-j)*3**(b+j)*c-1
            z,depth=odd_T(z);assert depth==1
            rows+=1
        assert z==y and vp(z+1,2)==1
        C=(y+1)//2
        Cp,e,alpha,z,beta,delta=ret(C)
        z2,d=odd_T(y);assert (z2,d)==(z,e+1)
        for _ in range(alpha-1):
            z2,d=odd_T(z2);assert d==1
        assert z2==2*Cp-1
        assert inverse(Cp,e,alpha)==C
        assert 0<delta<F(1,z)
        assert F(Cp,C)==F(3**alpha,2**(e+alpha))*(1+delta)
        if vp(C,3)+1==vp(2**e-1,3):
            collisions+=1
            if beta>vp(C,3)+1 and not first:
                first=dict(C=C,e=e,alpha=alpha,Cp=Cp,beta=beta)
        maxe=max(maxe,e);maxa=max(maxa,alpha)
    return dict(odd_starts=(N+1)//2,unit_divisions=rows,exact_return_replays=(N+1)//2,
                equal_ternary_valuation_cases=collisions,strict_extra_carry_example=first,max_e=maxe,max_alpha=maxa)

def word_checks():
    count=0
    for word in product(product(range(1,4),repeat=2),repeat=3):
        word=tuple(word)
        A,S,B=word_affine(word)
        r,M=input_residue(word,3,5)
        for t in (0,1,7):
            C=r+t*M
            if not C:continue
            orig=C
            for e,a in word:
                C,ee,aa,*_=ret(C)
                assert (e,a)==(ee,aa)
            assert 2**S*C==3**A*orig+B and C%8==5
            back=C
            for e,a in reversed(word):back=inverse(back,e,a)
            assert back==orig
            count+=1
    return count

def geom_period(P):
    return [(a,F(2**(P-a),2**P-1)) for a in range(1,P+1)]

def ordinary_stationary(r):
    law=[F(1)]
    for j in range(1,r+1):
        m=3**j;P=2*3**(j-1);new=[F(0)]*m
        for a,p in geom_period(P):
            inv=pow(2,-a,m)
            for y,v in enumerate(law):
                new[(3*y+1)*inv%m]+=p*v
        assert sum(new)==1
        law=new
    return law

def reference_stationary(r):
    m=3**r;law0=ordinary_stationary(r)
    law=[law0[(2*C-1)%m] for C in range(m)]
    res=[F(0)]*m
    P=2*3**(r-1)
    for a in range(1,r+1):
        for e,w in geom_period(P):
            den=pow(2,-(e+a),m)
            b=3**(a-1)*(pow(2,e,m)-1)
            for C,v in enumerate(law):
                res[(3**a*C+b)*den%m]+=v*w/F(2**a)
    res[0]+=F(1,2**r)
    assert res==law
    return {"r":r,"support":sum(v>0 for v in law),"modulus":m,
            "mass_C_0":str(law[0]),"mass_v3_at_least_1":str(sum(law[::3])),
            "mass_v3_at_least_r":str(law[0]),"tv_from_haar":float(sum(abs(v-F(1,m)) for v in law)/2)}

def pair_step(k):
    b=k%2
    K=(3*k+b)//2
    x=6*k+(1 if b else -1)
    assert odd_T(x)==(6*K-1,1)
    return K,b

def pair_future_residue(bits):
    M=2**len(bits)
    return -sum(b*2**j*pow(3,-j-1,M) for j,b in enumerate(bits))%M if bits else 0

def pair_past_residue(bits):
    M=3**len(bits)
    return sum(b*3**j*pow(2,-j-1,M) for j,b in enumerate(bits))%M if bits else 0

def pair_decode_past(r,m):
    out=[]
    while m>1:
        b=(2*r)%3
        if b not in (0,1):return None
        out.append(b)
        r=(2*r-b)//3%(m//3);m//=3
    return tuple(out)

def pair_checks():
    cells=0
    for d in range(1,8):
        words=list(product((0,1),repeat=d))
        future={pair_future_residue(w):w for w in words}
        past={pair_past_residue(w):w for w in words}
        assert len(future)==len(past)==2**d
        for r,w in past.items():assert pair_decode_past(r,3**d)==w
        for r,w in future.items():
            x=r+2**d
            for b in w:
                x,bb=pair_step(x);assert b==bb
        for f,w in list(future.items())[:8]:
            for p,v in list(past.items())[:8]:
                M=2**d*3**d;k=GP.crt([f,p],[2**d,3**d])+M*3**d
                x=k
                for b in w:
                    x,bb=pair_step(x);assert b==bb
                x=k
                for b in v:
                    assert (2*x-b)%3==0
                    prev=(2*x-b)//3
                    assert pair_step(prev)==(x,b)
                    x=prev
                cells+=1
    seq=[];k=1
    for _ in range(9):
        seq.append({"k":k,"pair":[6*k-1,6*k+1],"prime_pair":all(GP.factor(p)=={p:1} for p in (6*k-1,6*k+1))})
        k,_=pair_step(k)
    return dict(crt_future_past_cells=cells,twin_switch_sequence=seq)

def bbp_carry():
    count=0
    for k in range(1,65):
        K,b=pair_step(k);n=3*k;N=3*K
        _,m,d,L=GP.literal_pair(k)
        _,m2,d2,L2=GP.literal_pair(K)
        assert odd_T(m[b])==(m2[0],1)
        U=AU.CP.rational_history(N+1)
        actual=16**(N-n)*U[n]+sum((16**(N-j)*DC.r(j) for j in range(n+1,N+1)),F(0))
        assert actual==U[N] and U[N+1]==16*U[N]+DC.r(N+1)
        count+=1
    return count

def main():
    print(json.dumps({"status":"exact native return/coupled twin symbolic system; selected global Collatz, twin and BBP gates OPEN",
        "integer":main_integer(16383),"return_word_replays":word_checks(),"carry":carry_controls(),
        "reference_laws":[reference_stationary(r) for r in range(1,5)],
        "pair":pair_checks(),"bbp_full_carry_checks":bbp_carry()},sort_keys=True,indent=2))
if __name__=="__main__":main()
