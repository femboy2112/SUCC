from fractions import Fraction as F
from pathlib import Path
import sys, json
from collections import Counter
from itertools import chain
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'principia_fractalis_adelici'))
import fractal as f

# Actual TL raw rows. Never introduce an independent BBP source.
NATIVE=[(0,F(),1,1,(),{})]+[(j,R,D,K,lanes,{p:e for p,e in f.odd_factors(D).items() if p>=5}) for j,R,D,K,lanes in f._cc.talisman_rows(40)]
def direct(x):
    out=[x];a=[]
    while x!=1 and len(a)<5000:
        q=3*x+1;k=0
        while q%2==0:q//=2;k+=1
        x=q;out.append(x);a.append(k)
    return out,a

def run(x0,cap=None,trace=False):
    x=x0;report={2:(x%2,1),3:(0,0)};row=0
    xs=[x];word=[];ledger=[];bits=0;admissions=[];p_updates=0;replay=0
    E=0;P=1;B=1;C=0;Q=L=F(1)
    first_floor=None;first_desc=None;first_coeff=None;largest=1
    for n in range(1,5001):
        if x==1:break
        # Observe only enough source binary bits to certify the next branch.
        b=report[2][1]
        while True:
            rr=x%(2**b)
            v=(3*rr+1)%(2**b)
            if v:break
            b+=1;bits+=1
        a=f.valuation(v)
        assert b==a+1
        report[2]=(rr,b)
        # Reopen a coarse REAL dyadic cell, not the exact real singleton.
        lo=2**(x.bit_length()-1);hi=2*lo-1
        s=report[3][1]
        # Preserve prime reports; acquire additional native odd marks only as required.
        while 2**b*3**s*__import__('math').prod(p**e for p,e in NATIVE[row][5].items())<=hi-lo:
            row+=1
            if row>=len(NATIVE):raise RuntimeError('native conductors exhausted')
        j,R,D,K,lanes,depths=NATIVE[row]
        upgrades={}
        for p,e in depths.items():
            old=report.get(p,(0,0))[1]
            if e>old:
                m=p**e;z=int(f._cc.masked_report(R,x,m)*m)
                if old:assert z%p**old==report[p][0]
                report[p]=(z,e);upgrades[p]=e-old;p_updates+=e-old
        if upgrades:admissions.append([n,row,upgrades])
        for p,(r,e) in report.items():assert x%p**e==r
        r,M=f.fold_report(report)
        assert f.fold_interval(r,M,lo,hi)==x
        # Forward: real vacuum-renormalized interval and local transport.
        out=f.local_transport((a,),report,b,s)
        l1,h1=f.real_word((a,),F(lo)),f.real_word((a,),F(hi))
        r1,M1=f.fold_report(out)
        assert F(M1,M)==F(3,2**a)
        assert (h1-l1)/M1==F(hi-lo,M)
        y=f.fold_interval(r1,M1,l1,h1)
        assert f.local_inverse((a,),out)==report
        # Verification only; direct target NOT used as input to fold.
        assert 2**a*y==3*x+1
        replay+=1
        # Actual vacuum and Oily carry history, including common-history filter.
        E=3*E+P*(4-2**a);C=3*C+P;P*=2**a;B*=3
        L=F(3,4)*L+F(1,4)*Q;Q*=F(2)**(a-2)
        assert E==C+B-P and P*(y-1)==B*(x0-1)+E
        assert L-Q==F(E,4**n) and Q*y==L+F(3,4)**n*(x0-1)
        assert F(B,P)*x0+F(C,P)==y
        if first_floor is None and E<=0:first_floor=(n,y)
        if first_desc is None and y<x0:first_desc=(n,y,F(E,P),F(C,P))
        if first_coeff is None and P>B:first_coeff=(n,y)
        # Oily TG-01 unit-depth exchange on shifted cofactor
        k2=f.valuation(x+1,2);k3=f.valuation(x+1,3)
        j2=f.valuation(y+1,2);j3=f.valuation(y+1,3)
        cof=(x+1)//(2**k2*3**k3);cof2=(y+1)//(2**j2*3**j3)
        if a==1:assert (j2,j3,cof2)==(k2-1,k3+1,cof)
        raw=out.copy()
        # Optional active ternary window, full high digits archived.
        if cap is not None and out[3][1]>cap:
            report=out.copy();report[3]=(out[3][0]%(3**cap),cap)
        else:report=out.copy()
        # Archive raw and projected marks, word, source and output REAL apertures.
        ledger.append(dict(n=n,x=x,y=y,a=a,E=E,C=C,A=P.bit_length()-1,
             Q=Q,L=L,z=F(E,P),beta=F(C,P),src3=s,dst3=raw[3][1],
             row=row,srcM=M,dstM=M1,oldI=(lo,hi),newI=(l1,h1),
             in3=(k2,k3,cof),out3=(j2,j3,cof2),raw=raw,active=report.copy()))
        word.append(a);xs.append(y);x=y
    dx,da=direct(x0);assert xs==dx and word==da
    # TG-02/03 on all complete exit-to-exit segments.
    seg=[]
    for i,a in enumerate(word):
        if a<2:continue
        C0=(xs[i]+1)//2;e=a-1;alpha=f.valuation(xs[i+1]+1)
        assert i+alpha<len(xs)
        assert all(t==1 for t in word[i+1:i+alpha])
        D=3*C0+2**e-1
        cprime=F(3**(alpha-1)*D,2**(e+alpha))
        assert cprime==F(xs[i+alpha]+1,2)
        vv=1+f.valuation(C0,3);h=f.valuation(2**e-1,3);beta=f.valuation(D,3)
        assert f.valuation(int(cprime),3)==alpha-1+beta
        if vv!=h:assert beta==min(vv,h)
        seg.append((i,e,alpha,beta, vv==h,beta-min(vv,h)))
    # Oily inverse offset uses the reverse suffix sum; independently check every prefix.
    for i in range(1,len(xs)):
        beta=sum((F(3**k,2**sum(word[i-1-k:i])) for k in range(i)),F())
        assert beta==ledger[i-1]['beta']
        # Ternary congruence of literal terminal; both charts retained.
        assert f.local_mod(beta,3,i)==xs[i]%3**i
    summary=dict(seed=x0,steps=len(word),peak=max(xs),first_desc=first_desc,first_floor=first_floor,
                 coefficient=first_coeff,counts=dict(Counter(word)),bits=bits,ternary_depth=report[3][1],
                 native_row=row,admissions=admissions,primary_digits_admitted=p_updates,
                 unit_exchanges=word.count(1),segments=len(seg),equal_depth_carries=sum(t[4] for t in seg),
                 extra_ternary_carry=max((t[5] for t in seg),default=0),max_shadow=max((r['z']+1 for r in ledger),default=F(1)),
                 max_shadow_n=max(ledger,key=lambda r:r['z'])['n'] if ledger else 0,
                 max_a=max(word,default=0))
    return summary,ledger,seg

def js(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,tuple):return list(x)
    raise TypeError(type(x).__name__)
if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',type=Path,default=None,help='optional directory for JSON receipts')
    dest=parser.parse_args().out
    if dest:dest.mkdir(parents=True,exist_ok=True)
    seeds=[3,7,15,23,27,29,31,53,97,871,6171,837799,2**20-1]
    out={}
    for seed in seeds:
        full,ld,seg=run(seed);window,ld2,seg2=run(seed,cap=2)
        assert [r['y'] for r in ld]==[r['y'] for r in ld2]
        assert [r['E'] for r in ld]==[r['E'] for r in ld2]
        out[seed]={'full':full,'window':window,'segments':seg}
        if dest and seed in [27,31,837799]:
            with open(dest/('roundtrip_'+str(seed)+'.json'),'w') as h:json.dump([dict(r) for r in ld2],h,default=js,indent=2)
    if dest:
        with open(dest/'roundtrip_receipt.json','w') as h:json.dump(out,h,default=js,indent=2)
    for seed,v in out.items():
        s=v['full'];t=v['window']
        print(seed,'n',s['steps'],'peak',s['peak'],'desc',s['first_desc'][:2],'floor',s['first_floor'],'max_shadow',round(float(s['max_shadow']),4),'at',s['max_shadow_n'],'Talisman rows full/window',s['native_row'],t['native_row'],'bits',s['bits'],'unit',s['unit_exchanges'],'segments',s['segments'],'equal',s['equal_depth_carries'],'extra',s['extra_ternary_carry'])
