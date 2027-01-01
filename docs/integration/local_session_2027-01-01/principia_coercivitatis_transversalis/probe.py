#!/usr/bin/env python3
"""Source-authenticated transverse coercivity, exact finite probe. Python stdlib."""
from fractions import Fraction as F
from collections import Counter, defaultdict
from math import gcd, lcm, isqrt
from pathlib import Path
import json, gzip, random, sys
sys.set_int_max_str_digits(0)
P=Path(__file__).resolve().parent
def floor(x): return x.numerator//x.denominator
def ceil(x): return -floor(-x)
def force(n):
    den=[8*n-7+i for i in range(8)]
    C=[0,-2,0,-1,0,F(-1,2),0,F(-1,4)]
    D=[4,2,0,-1,-1,F(-1,2),0,F(1,4)]
    c=sum(F(v,d) for v,d in zip(C,den)); d=sum(F(v,q) for v,q in zip(D,den))
    r=4/F(den[0])-2/F(den[3])-1/F(den[4])-1/F(den[5])
    assert c+d==r
    return c,d,r
def fixed(x, scale=10**9):return [floor(x*scale),ceil(x*scale)]
def source(N):
    c=d=s=F(0); D=1; a=0; rows=[(c,d,s,D,a)]
    for n in range(1,N+1):
        f,g,r=force(n)
        c=16*c+f;d=16*d+g;s=16*s+r
        D1=lcm(D,r.denominator);a=16*(D1//D)*a+r.numerator*(D1//r.denominator);D=D1
        assert c+d==s and F(a,D)==s and D%2==1
        rows.append((c,d,s,D,a))
    return rows
def atlas(B):
    m=B.bit_length()-1;L=2**(9*m//20);M=1
    while M<2*2**((2*m+4)//5):M*=16
    return L,M,(M.bit_length()-1)//4
def word(row,M):
    c,d,s,D,a=row; qc=floor(M*c);qd=floor(M*d);Q=floor(M*s)
    E=Q-qc-qd;R=M*a-D*Q
    assert E in (0,1) and 0<=R<D and Q%M==(-R*pow(D,-1,M))%M
    return Q%M,qc%M,E,qc,qd,Q,R
def prime(n):
    if n<2:return False
    return all(n%d for d in range(2,isqrt(n)+1))
def order(p):
    t=16%p;k=1
    while t!=1:t=t*16%p;k+=1
    return k
def log_bounds(p):
    def series(x):
        z=(x-1)/(x+1);N=24
        lo=2*sum(z**(2*j+1)/(2*j+1) for j in range(N))
        return lo,lo+2*z**(2*N+1)/((2*N+1)*(1-z*z))
    k=p.bit_length()-1
    a,b=series(F(2));c,d=series(F(p,2**k))
    return k*a+c,k*b+d
def bank(B):
    result=[]
    for p in range(4*B+1,5*B+1,8):
        if prime(p):
            o=order(p)
            lo,hi=log_bounds(p)
            if o*o*lo*lo>p:result.append((p,o,(p-1)//8))
            else:assert o*o*hi*hi<=p, ('unresolved good-prime cut',p,o)
    return result
def p_res(x,p):
    x=p*x
    assert x.denominator%p
    return x.numerator*pow(x.denominator,-1,p)%p
def p_oracle(B,rows,bank):
    # independent recurrence modulo p on all relevant clocks, plus rational reference
    res={}
    for p,o,u in bank:
        cs=ss=0
        for n in range(1,2*B):
            # p times pole contributions; denominators within 4p, all p powers simple.
            # independent pole scan: multiply each individual lane term by p.
            start=8*n-7
            idx=(-start)%p
            C=[0,-2,0,-1,0,F(-1,2),0,F(-1,4)]
            S=[4,0,0,-2,-1,-1,0,0]
            ac=as_=0
            if idx<8:
                k=start+idx
                ac=p_res(F(C[idx],k),p);as_=p_res(F(S[idx],k),p)
            cs=(16*cs+ac)%p;ss=(16*ss+as_)%p
            ec=0 if n<2*u+1 else -pow(16,n-2*u-1,p)%p
            es=0 if n<u+1 else 4*pow(16,n-u-1,p)%p
            assert (cs,ss)==(ec,es)
            if n in {u+1,2*u,2*u+1,B,2*B-1}:
                assert (p_res(rows[n][0],p),p_res(rows[n][2],p))==(cs,ss)
        res[p]=(o,u)
    return res
def stats(cells,M,H,levels):
    B=sum(len(c) for c in cells);L=len(cells[0]);den=B*L
    pair_diffs=Counter(); long_counts=[0]*len(levels);full_counts=[0]*len(levels);short_counts=[0]*len(levels)
    haar=[0]*(len(levels)-1)
    for cell in cells:
        for i,(s,t,x) in enumerate(cell):
            for j in range(i+1,len(cell)):
                v,u,_=cell[j]
                if s==v and j-i>H:pair_diffs[(t-u)%M]+=1
        for k,K in enumerate(levels):
            cnt=Counter((s,t%K) for s,t,x in cell)
            full_counts[k]+=sum(v*v for v in cnt.values())
            short_counts[k]+=len(cell)+2*sum(cell[i][0]==cell[j][0] and (cell[i][1]-cell[j][1])%K==0 for i in range(len(cell)) for j in range(i+1,min(len(cell),i+H+1)))
            long_counts[k]+=2*sum(cell[i][0]==cell[j][0] and (cell[i][1]-cell[j][1])%K==0 for i in range(len(cell)) for j in range(i+H+1,len(cell)))
            if k+1<len(levels) and levels[k+1]==2*K:
                children=Counter((s,t%(2*K)) for s,t,x in cell)
                haar[k]+=sum((children[s,u]-children[s,u+K])**2 for s,u in cnt)
    # Independently enclose the exact phases on a fine rational grid. Order
    # statistics are coordinatewise enclosed by the sorted lower/upper endpoints.
    grid=10**30
    grids=[[(s,t,floor(grid*x)) for s,t,x in cell] for cell in cells]
    out=[]
    for k,K in enumerate(levels):
        assert full_counts[k]==short_counts[k]+long_counts[k]
        G=F(M*K*full_counts[k],den);f=F(M*K*long_counts[k],den);debt=F(M*K*short_counts[k],den)
        assert G==f+debt
        assert f==F(2*M*K*sum(v for t,v in pair_diffs.items() if t%K==0),den)
        assert f+debt>=F(M*long_counts[0],den)
        if k:
            assert G-F(M*levels[k-1]*full_counts[k-1],den)==F(M*levels[k-1]*haar[k-1],den)
        # geometric score, exact rational interval at per-term 1e-9; no s labels used
        q=ceil(F(L,M*K));eta=F(q,M*L);lo=hi=0;terms=0
        for cell in grids:
            groups=defaultdict(list)
            for s,t,x in cell:groups[t%K].append(x)
            for xs in groups.values():
                xs.sort();n=len(xs)
                if n<q:continue
                for i,x in enumerate(xs):
                    span=xs[(i+q)%n]+grid*(i+q>=n)-x
                    dlo=F(max(0,span-1),grid)+eta
                    dhi=F(span+1,grid)+eta
                    lo+=floor(10**9/dhi);hi+=ceil(10**9/dlo);terms+=1
        lower=F(K*q*lo,den*10**9);upper=F(K*q*hi,den*10**9)
        bound=(4*upper if q==1 else F(M*K*(2*q-2),L)+8*upper)
        assert f<=bound
        # verify useful sharper energy of long pairs (debt included)
        out.append(dict(K=K,q=q,long_pairs=long_counts[k]//2,full_ordered=full_counts[k],short_ordered=short_counts[k],charge=str(f),full_charge=str(G),debt=str(debt),score_bounds=[str(lower),str(upper)],score_terms=terms,bound=str(bound),universal_debt=str(F(M*K*(2*H+1),L)),haar_increment=None if not k else str(F(M*levels[k-1]*haar[k-1],den))))
    return dict(levels=out,transverse_pair_diffs=dict(sorted(pair_diffs.items())),kernel_nonzero=sum(v for t,v in pair_diffs.items() if t),kernel_zero=pair_diffs[0],total_pairs=sum(pair_diffs.values()))
def controls():
    rng=random.Random(7361);M=16;L=64;lev=[1,2,4,8,16]
    models={}
    for name in ['uniform','locked_transverse','diagonal','random','translated_seam']:
        cells=[]
        for j in range(4):
            cell=[]
            for i in range(L):
                if name=='uniform':s=i%M;t=(i//M+j)%M;x=F(s,M)+F(1,3*M)
                elif name=='locked_transverse':s=0;t=i%M;x=F(1,3*M)
                elif name=='diagonal':s=0;t=0;x=F(1,3*M)
                elif name=='random':s=rng.randrange(M);t=rng.randrange(M);x=F(s,M)+F(1,3*M)
                else:
                    s=((i//4)*2+int(i%4>=2))%M;t=i%M
                    x=F((i//4)*2+1,M)+(-1 if i%4<2 else 1)*F(1,10000)
                    x%=1;s=floor(M*x)
                cell.append((s,t,x))
            cells.append(cell)
        models[name]=stats(cells,M,2,lev)
    assert F(models['locked_transverse']['levels'][0]['charge'])>5 and models['locked_transverse']['kernel_nonzero']>models['locked_transverse']['kernel_zero']
    assert F(models['diagonal']['levels'][-1]['full_charge'])==M*F(models['diagonal']['levels'][0]['full_charge'])
    return models
def main():
    Bs=[128,512,1024,2048,4096];N=2*max(Bs)+5;rows=source(N);records={};tape=[]
    for B in Bs:
        L,M,H=atlas(B);lev=[2**i for i in range(M.bit_length())]
        cells=[];ws={};prev=None;desc=0;seams=0
        for n in range(B-1,2*B):
            w,t,E,qc,qd,Q,R=word(rows[n],M);ws[n]=(w,t,E,qc,qd,Q,R);seams+=E
            if prev:
                dk=(qc-16*prev[3],qd-16*prev[4]);corr=dk[1]+E-16*prev[2]
                assert Q==16*prev[5]+dk[0]+corr
                tape.append([B,n,dk[0],dk[1],E,corr])
            prev=ws[n]
            for g in range(1,H+1):
                K=16**g;ell=H-g
                impulse=sum(16**(ell-j)*force(n+j)[0] for j in range(1,ell+1))
                # independently replay exact paid signed descendant
                assert floor(K*(rows[n+ell][0]-impulse))==qc
                desc+=1
        for n in range(B,2*B,L):
            cells.append([(ws[j][0],ws[j][1],rows[j][2]%1) for j in range(n,n+L)])
        st=stats(cells,M,H,lev)
        ps=bank(B);pinfo=p_oracle(B,rows,ps)
        birth_pair_total=Counter();joint_extra=Counter();wedge_paid=Counter();joint_invisible=Counter()
        for n in range(B,2*B,L):
            for a in range(n,n+L):
                for b in range(a+H+1,n+L):
                    if ws[a][0]!=ws[b][0]:continue
                    for p,o,u in ps:
                        cross=a<2*u+1<=b
                        S_a=4*pow(16,a-u-1,p)%p;S_b=4*pow(16,b-u-1,p)%p
                        C_a=0 if a<2*u+1 else -pow(16,a-2*u-1,p)%p
                        C_b=0 if b<2*u+1 else -pow(16,b-2*u-1,p)%p
                        assert ((S_a*C_b-S_b*C_a)%p!=0)==cross
                        ds=S_a!=S_b;dt=C_a!=C_b
                        assert ds==((b-a)%o!=0)
                        assert (not ds and dt)==(cross and (b-a)%o==0)
                        birth_pair_total[p]+=int(cross);joint_extra[p]+=int(dt and not ds)
                        wedge_paid[p]+=int(cross);joint_invisible[p]+=int(not ds and not dt)
        assert all(v<=L*L//4 for v in wedge_paid.values())
        # force a cross-birth pair with scalar resonance when lag fits the full p window
        witnesses=[]
        for p,o,u in ps:
            for a in range(u+1,2*u+1):
                b=a+o
                if 2*u+1<=b<=min(4*u,len(rows)-1):
                    Sa=p_res(rows[a][2],p);Sb=p_res(rows[b][2],p);Ca=p_res(rows[a][0],p);Cb=p_res(rows[b][0],p)
                    assert Sa==Sb and Ca==0 and Cb and (Sa*Cb-Sb*Ca)%p
                    witnesses.append([p,o,a,b,Sa,Sb,Ca,Cb]);break
            if len(witnesses)>=3:break
        # Exact carry passport at epoch cut and final (integer strings retained)
        checkpoints={}
        for n in (B-1,B,2*B-1):
            c,d,s,D,a=rows[n];w,t,E,qc,qd,Q,R=ws[n]
            checkpoints[str(n)]={k:str(v) for k,v in dict(C=c,Dlane=d,U=s,conductor=D,numerator=a,qc=qc,qd=qd,Q=Q,R=R,seam=E).items()}
        records[str(B)]=dict(B=B,L=L,M=M,H=H,descendant_checks=desc,seams_including_prior=seams,bank_size=len(ps),min_order=min((o for p,o,u in ps),default=None),bank=ps,rank_cross_paid=dict(wedge_paid),additional_reveal_paid=dict(joint_extra),joint_invisible_paid=dict(joint_invisible),cross_stage_resonant_witnesses=witnesses,stats=st,checkpoints=checkpoints)
        print(B,L,M,H,'pairs',st['total_pairs'],'nonzero',st['kernel_nonzero'],'bank',len(ps),'minorder',records[str(B)]['min_order'],'cross',sum(wedge_paid.values()),'extra',sum(joint_extra.values()),flush=True)
    # mutation controls on actual rational pole p=17
    p=17;u=(p-1)//8;birth=2*u+1
    c,d,s,_,_=rows[birth]
    assert p_res(c,p)!=0 and p_res(s,p)==4*pow(16,u,p)%p
    # dropping negative reflected pole incorrectly removes transverse birth (but can preserve S by compensating D)
    assert p_res(c+F(1,p),p)==0
    # dropping seam demonstrably corrupts source floor
    assert any(word(rows[n],16)[2] for n in range(1,100))
    with gzip.open(P/'carry_tape.json.gz','wt') as f:json.dump(dict(columns=['epoch','n','C_impulse','D_impulse','seam','corrected_D_impulse'],records=tape),f,separators=(',',':'))
    receipt=dict(epochs=records,controls=controls(),mutation={'prime':17,'birth':birth,'dropped_reflected_birth_rejected':True,'discarded_seam_rejected':True},integer_source_rows=N+1,carry_tape_rows=len(tape))
    (P/'receipt.json').write_text(json.dumps(receipt,indent=1))
if __name__=='__main__':main()
