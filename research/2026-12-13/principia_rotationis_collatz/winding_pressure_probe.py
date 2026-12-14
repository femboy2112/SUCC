"""Exact winding compiler, tilted ternary bank, and actual source enclosures.
Direct odd-map replay is a verification oracle, not the inverse compiler.
"""
from fractions import Fraction as F
from math import comb
import json


def step(x,a=3):
    z=a*x+1; k=(z&-z).bit_length()-1
    return z>>k,k


def oddpart(n): return n//(n&-n)


def words(j,K):
    if j==0:
        if K==0: yield ()
        return
    for a in range(1,K-j+2):
        for tail in words(j-1,K-a): yield (a,)+tail


def marks(w,a=3):
    A=1; B=1; C=0; K=[]
    for k in w:
        C=a*C+A; B*=a; A<<=k; K.append(A.bit_length()-1)
    M=2*A
    r=((A-C)*pow(B,-1,M))%M
    assert r%2==1 and 1<=r<M
    y=(B*r+C)//A
    assert (B*r+C)==A*y and y%2==1
    return A,B,C,M,r,y,K


def gate(x,Ks,M=3,a=3):
    return x>=M and all(M**(i+1)*(1<<k)<=(a*M+1)**i*x for i,k in enumerate(Ks,1))


def compiler():
    cases=entries=labels=guards=aliases=0
    for a,H,J in [(3,127,6),(3,255,5),(5,63,4),(9,31,3)]:
        for j in range(1,J+1):
            cap=H.bit_length()+j*(a+1).bit_length()
            # sharpen for a=3: 3x+1<=4x; cap = floor(log2 H)+2j.
            if a==3: cap=H.bit_length()+2*j
            selected={}
            for K in range(j,cap+1):
                for w in words(j,K):
                    A,B,C,M,r,y0,Ks=marks(w,a);entries+=1
                    z=0
                    for k in w:
                        z=((a*z+1)*pow(2,-k,3**j))%(3**j) if a==3 else 0
                    if a==3: assert y0%(3**j)==z
                    for x in range(r,H+1,M):
                        y=(B*x+C)//A
                        assert x not in selected and y%2
                        selected[x]=(w,y,gate(x,Ks,a=a),x==r)
                        labels+=1; aliases+=int(x!=r)
            for x in range(1,H+1,2):
                y=x; ks=[]; K=0; ww=[]
                for _ in range(j):y,k=step(y,a);K+=k;ks.append(K);ww.append(k)
                assert selected[x]==(tuple(ww),y,gate(x,ks,a=a),x<(1<<(K+1)))
                guards+=1
            assert len(selected)==(H+1)//2
            cases+=1
    return dict(bank_cases=cases,word_entries=entries,selected_labels=labels,guard_checks=guards,nonminimal_labels=aliases)


def reference():
    # Exact finite geometric reference q_t(a)=(t-1)t^(-a), t=2 or 4.
    rows=[]; refinement=0; pressure_checks=0
    for t in (2,3,4):
        prev=[1];den=1
        for j in range(1,7):
            M=3**j; P=2*3**(j-1)
            assert pow(2,P,M)==1 and len({pow(2,a,M) for a in range(P)})==P
            inv=pow(2,-1,M); unit=1; d=t**P-1; weights=[]
            for a in range(1,P+1):
                unit=unit*inv%M; weights.append((unit,(t-1)*t**(P-a)))
            out=[0]*M
            for z,v in enumerate(prev):
                if v:
                    for unit,w in weights: out[((3*z+1)*unit)%M]+=v*w
            den*=d
            assert sum(out)==den
            for z,v in enumerate(prev):
                assert sum(out[z::len(prev)])*(den//d)==v*den
                refinement+=1
            ss=sum(v*v for v in out)
            assert ss*(t+1)**j>=den*den*(t-1)**j
            L2=F(M*ss,den*den)
            if t==4: assert L2>=F(9,5)**j
            TV=F(sum(abs(M*v-den) for v in out),2*M*den)
            rows.append(dict(t=t,j=j,conductor=M,normalized_L2_squared=float(L2),TV=float(TV)))
            if t==3:
                for n in range(1,256,2):
                    y=n; K=0; distinct=[]
                    for _ in range(j):
                        distinct.append(y); y,k=step(y); K+=k
                    assert M*out[y%M]*t**K>=den*(3*(t-1))**j
                    if len(set(distinct))==j:
                        b=(3**j*n*(j+1)).bit_length()-1
                        assert K<=b
                        assert M*out[y%M]*t**b>=den*(3*(t-1))**j
                    pressure_checks+=1
            prev=out
    return dict(reference_refinements=refinement,pressure_checks=pressure_checks,rows=rows)


def tail_model():
    # For q_4 (t=4) and actual half-cell tail terms, exact finite guards.
    cases=0
    for j in range(1,6):
        for K in range(j,j+4):
            for w in words(j,K):
                A,B,C,M,r,y,Ks=marks(w)
                for l in range(4):
                    for k in (1,2,5,17):
                        x=r+M*k;n=(1<<l)*x
                        raw=F(1,(2*n-1)**2)
                        base=F(1,4**(l+1)*x*x)
                        assert base<=raw<=base/(1-F(1,2*M))**2
                        assert (B*x+C)//A==y+2*B*k
                        assert pow(4,-K,3**j)>0
                        cases+=1
    return cases


def source():
    # All positive n<=H are original half-cell labels, not an odd-uniform law.
    # Exact outward-rounded sum at 2^-64; normalize using rational Z_H bounds.
    H=8191; depths=(1,2,4,8,16,32,64,128); G=1<<64
    accum={j:[0,0] for j in depths}; norm=[0,0];checks=0
    for n in range(1,H+1):
        w=F(1,(2*n-1)**2); lo=(w.numerator*G)//w.denominator; hi=lo+1
        norm[0]+=lo;norm[1]+=hi
        x=oddpart(n);y=x;K=0; keep=x>=3
        for j in range(1,max(depths)+1):
            y,k=step(y);K+=k;keep=keep and 3**(j+1)*(1<<K)<=10**j*x
            if j in accum and keep:accum[j][0]+=lo;accum[j][1]+=hi
            checks+=1
    T=F(1,2*(2*H-1));Zlo=F(norm[0],G);Zhi=F(norm[1],G)+T
    result=[];prev=F(1)
    for j in depths:
        l,u=accum[j];a=F(l,G)/Zhi;b=min(prev,(F(u,G)+T)/Zlo);prev=b
        assert a<=b
        result.append(dict(j=j,lower=str(a),upper=str(b),upper_decimal=float(b)))
    return dict(H=H,oracle_transition_count=checks,wind_filter_enclosures=result)


def main():
    print(json.dumps(dict(**compiler(),**reference(),tail_term_checks=tail_model(),source_calibration=source()),indent=2))
if __name__=='__main__':main()
