"""Independent reduced-integer phase replay, with independently expanded
signed four-pole force and scalar rounding formulas. Native only.
Full chronology/carries are retained by probe.py, not replaced by this oracle.
"""
import argparse,json,sys
from fractions import Fraction as F
from math import lcm
from collections import Counter
P=2**48;V=2**32

def one_cell(v,M):
    L=len(v);q=(L+M-1)//M
    v=sorted(v);nlo=nhi=0
    # 1/(g+eta) = P*M*L /(d*M*L+q*P)
    num=V*P*M*L
    for i in range(L):
        k=i+q
        d=v[k%L]-v[i]+(P if k>=L else 0)
        low=max(0,d-1);high=min(P,d+1)
        b=high*M*L+q*P;a=low*M*L+q*P
        nlo+=num//b;nhi+=(num+a-1)//a
    return max(F(M,M+1),F(q*nlo,L*L*V)),min(F(M),F(q*nhi,L*L*V))

def main():
    p=argparse.ArgumentParser();p.add_argument("--scales",nargs="+",type=int,default=[14,15,16]);args=p.parse_args()
    rows={}
    for m in args.scales:
        B=2**m;L=2**(9*m//20);K=2**((2*m+4)//5);M=16;h=1
        while M<2*K:M*=16;h+=1
        rows[B]=dict(B=B,L=L,M=M,h=h,x=[],w=[],lo=F(0),hi=F(0),pairs=0)
    D=1;A=0
    for n in range(1,2*max(rows)):
        t=8*(n-1)
        r=F(4,t+1)-F(2,t+4)-F(1,t+5)-F(1,t+6)
        C=lcm(D,r.denominator)
        A=(16*(C//D)*A+r.numerator*(C//r.denominator))%C
        D=C
        if n%16384==0:print("oracle",n,file=sys.stderr,flush=True)
        for B,s in rows.items():
            if not B<=n<2*B:continue
            M,L,h=s["M"],s["L"],s["h"]
            s["x"].append((P*A)//D);s["w"].append(M*A//D)
            if len(s["x"])==L:
                a,b=one_cell(s["x"],M);s["lo"]+=a;s["hi"]+=b
                w=s["w"];c=Counter(w)
                all_pairs=sum(v*(v-1) for v in c.values())
                short=2*sum(w[i]==w[j] for i in range(L) for j in range(i+1,min(L,i+h+1)))
                s["pairs"]+=all_pairs-short;s["x"]=[];s["w"]=[]
    out=[]
    for B,s in rows.items():
        L,M=s["L"],s["M"]
        out.append(dict(B=B,score_interval=[str(s["lo"]*L/B),str(s["hi"]*L/B)],
                        ordered_long=s["pairs"],charge=str(F(M*s["pairs"],B*L))))
    print(json.dumps(out,indent=2))
if __name__=="__main__":main()
