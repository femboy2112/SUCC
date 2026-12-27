"""Optimized finite inverse bank; exact disjoint CRT cylinder exclusion mass."""
from fractions import Fraction as F
import json
from confluence import inverse, mark, cc

def dp_bank(N,K):
    P=[2**a for a in range(K+1)];H=[3**n for n in range(N+1)]
    bank=[{0:(0,0,())}]
    for n in range(1,N+1):
        nxt={};h=H[n];inv=[pow(p,-1,h) for p in P]
        for s,(A,C,w) in bank[-1].items():
            c=3*C+P[A];base=3*s+1
            for a in range(1,K-A+1):
                z=base*inv[a]%h
                prev=nxt.get(z);v=(A+a,c,w+(a,))
                if prev is None or (v[0],-c)<(prev[0],-prev[1]):nxt[z]=v
        bank.append(nxt)
    return bank

def check_bank(N=5,K=20):
    bank=dp_bank(N,K)
    brute=[{} for _ in range(N+1)];brute[0][0]=(0,0)
    def visit(n,A,C):
        if n:
            h=3**n;s=C*pow(2**A,-1,h)%h
            old=brute[n].get(s)
            if old is None or (A,-C)<(old[0],-old[1]):brute[n][s]=(A,C)
        if n<N:
            for a in range(1,K-A+1):visit(n+1,A+a,3*C+2**A)
    visit(0,0,0)
    for n in range(N+1):assert brute[n]=={s:(v[0],v[1]) for s,v in bank[n].items()}
    return sum(map(len,bank))

def run(N=10,K=32,h=1):
    bank=dp_bank(N+h,K);H=[3**n for n in range(N+h+1)];P=[2**a for a in range(K+1)]
    inv=[[pow(p,-1,k) for p in P] for k in H]
    J=H[h];js=[j for j in range(J) if j%3!=2 and not(h>=2 and j%9==4)]
    # Direct inverse merger on j=4 mod9: x'=(8x−5)/9 at positive odd x in this class.
    residual=F(len(js),4*J)
    nodes=[(1,1,(1,),j,True) for j in js];rows=[];witness=[]
    for n in range(1,N+1):
        keep=[];removed=F();cert=0
        for A,C,w,j,opened in nodes:
            s=(H[n]*j+C)*inv[n+h][A]%H[n+h]
            y0=s if s%2 else s+H[n+h]
            winner=None
            for m in range(n+h+1):
                v=bank[m].get(s%H[m])
                if v is None:continue
                B,D,word=v;E=H[m]*P[A]-H[n]*P[B];F0=H[n]*D-H[m]*C
                if E>=0 and E*y0+F0>0:
                    winner=(word,(P[A]*y0-C)//H[n],(P[B]*y0-D)//H[m],y0,E,F0)
                    break
            if winner:
                v,x,z,y0,E,F0=winner
                assert x>z>0 and x%J==j
                # All chosen canonical witnesses are replayed and preserve full words.
                assert inverse(w,y0)==x and inverse(v,y0)==z
                mass=F(1,P[A]*J*(2 if opened else 1));removed+=mass;cert+=1
                if len(witness)<160:witness.append([n,list(w),list(v),j,x,z,y0,E,F0])
            else:
                for a in ((1,2) if opened else range(1,K-A+1)):
                    if A+a<=K:keep.append((A+a,3*C+P[A],w+(a,),j,opened and a==1))
        residual-=removed
        assert residual>=0
        rows.append({'depth':n,'nodes':len(nodes),'new_certs':cert,'removed':str(removed),'upper':str(residual),'bank_states':len(bank[n+h])})
        nodes=keep
    return {'N':N,'K':K,'ternary_digits':h,'base_upper':str(F(len(js),4*J)),'rows':rows,'witnesses':witness}
if __name__=='__main__':
    print(json.dumps({'dp_exhaustive_states':check_bank(),'one_digit':run(),'two_digit':run(8,32,2)},indent=2))
