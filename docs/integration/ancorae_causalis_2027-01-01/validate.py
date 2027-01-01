#!/usr/bin/env python3
"""Independent rational Taylor shadow, direct C/D replay, and receipt/tape checks."""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import json, gzip, sys
sys.set_int_max_str_digits(0)
ROOT=Path(__file__).resolve().parent

def force(n):
    # independent alternating channel grouping using 4n and 2n denominators
    c=-1/F(4*n-3)-F(1,4*n-2)/2-F(1,4*n-1)/4-F(1,32*n)
    s=F(4,8*n-7)-F(1,4*n-2)-F(1,8*n-3)-F(1,8*n-2)
    return s,c

def lower_log(bits):
    # Direct atanh series on a power-of-two integer grid, no Pade coefficients.
    G=1<<bits; p=3; z=0;k=0
    while p<=4*G:
        z+=2*G//(p*(2*k+1))
        p*=9;k+=1
    # tail <= 2/(p*(2k+1))/(1-1/9) < 1/G
    return z,z+k+1,G,k

def floor(x):return x.numerator//x.denominator

def main():
    receipt=json.loads((ROOT/'receipt.json').read_text())
    tape=json.loads(gzip.decompress((ROOT/'carry_tape.json.gz').read_bytes()))
    assert len(tape['rows'])==receipt['carry_rows']
    by={(row[0],row[1]):row[2:] for row in tape['rows']}
    assert len(by)==len(tape['rows'])
    recovered=[]
    for e in receipt['recovery']:
        B=e['B'];D=int(e['conductor']);s=c=F(0)
        for n in range(1,B+1):
            f,g=force(n);s=16*s+f;c=16*c+g
        assert (D*s,D*c)==(int(e['scalar_numerator']),int(e['selected_numerator']))
        for key,val in [('scalar_',D*s),('',D*c)]:
            lo=F(e[key+'interval_left']);hi=F(e[key+'interval_right'])
            assert hi-lo<F(1,2) and -floor(-lo)==floor(hi)==val
            assert not lo<=val+1<=hi and not lo<=val-1<=hi
        assert int(e['shear_numerator'])==D*(s+4*c)
        recovered.append(B)
    observed={}
    for _,e in receipt['epochs'].items():
        B,L,M,H,K=(e[x] for x in ('B','L','M','H','K'));D=int(e['D']);bank=int(e['bank_G']);old=int(e['old'])
        fs=[(F(0),F(0))]+[force(n) for n in range(1,2*B)]
        assert D==lcm(*(f.denominator for row in fs for f in row))
        s=c=0; z={};offsets=[D//old*int(v) for v in e['offset_numerators']]
        for n in range(1,2*B):
            f,g=(int(D*v) for v in fs[n]);s=16*s+f;c=16*c+g
            if n>=B:z[n]=(s,c)
        for n,v in e['checkpoints'].items():assert tuple(map(int,v))==z[int(n)]
        lock={n:tuple(v+16**(n-B)*d for v,d in zip(pair,offsets)) for n,pair in z.items()}
        shock={2*((p-1)//8)+1:-D//p for p in e['bank']}
        assert bank==lcm(*e['bank'])
        def word(pair):
            x,y=pair;u=M*x//D;v=M*y//D;w=M*(x-y)//D
            return [u,v,w,K*y//D,u-v-w]
        for n in range(B+1,2*B):
            rows=[];ks=[]
            g=shock.get(n,0)
            for model in (z,lock):
                a,b=model[n-1];d,h=model[n]
                prev=[a,b,a+4*b];new=[d,h,d+4*h]
                # Recover overflow from actual next quotient minus old high update.
                f,c=(int(D*x) for x in fs[n]); f3=[f,c,f+4*c];g3=[0,g,4*g]
                k=[(v//bank)-16*(u//bank)-(ff-gg)//bank for u,v,ff,gg in zip(prev,new,f3,g3)]
                w0,w1=word(model[n-1]),word(model[n])
                rows.append([w1[i]-16*w0[i] for i in range(4)]+[w1[4]])
                ks.append(k)
            assert ks[0]==ks[1] and by[(B,n)]==ks[0]+rows[0]+rows[1]
        # Independent angular oracle with exact directed grid; enough bits to resolve the epoch.
        al,ah,G,terms=lower_log(8*B+128)
        err=2**(8*B-3)*(ah-al); assert err*B**8<G
        wc=F(e['wA']);js=list(map(int,e['renewal']))
        counts={j:[0,0,0] for j in js}
        res={n:(pow(2,4*n-3,G)*al)%G for n in range(B,2*B)}
        for base in range(B,2*B,L):
            for a in range(base,base+L):
                for lag in range(H+1,base+L-a):
                    r=res[a]*(16**lag-1)%G;dist=min(r,G-r)
                    for j in js:
                        if a+lag+j>=base+L:continue
                        eps=wc/16**j
                        cut=floor(G*eps)
                        if dist+err<=cut:counts[j][0]+=1
                        elif max(0,dist-err)>cut:counts[j][1]+=1
                        else:counts[j][2]+=1
        for j,(yes,no,amb) in counts.items():
            expected=e['renewal'][str(j)]['anchor_eligible']
            assert yes<=expected<=yes+amb
            assert yes+no+amb==e['renewal'][str(j)]['eligible']
        observed[str(B)]=dict(terms=terms,carry_rows=B-1,directed_counts=counts,all_resolved=all(v[2]==0 for v in counts.values()))
        print(B,'independent directed counts',counts,flush=True)
    assert sum(v['carry_rows'] for v in observed.values())==len(by)
    (ROOT/'validation_receipt.json').write_text(json.dumps(dict(recovered=recovered,epochs=observed,carry_rows=len(by),status='PASS'),indent=1)+'\n')
if __name__=='__main__':main()
