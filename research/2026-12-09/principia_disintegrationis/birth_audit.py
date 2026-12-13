#!/usr/bin/env python3
"""Small direct-measure audit of transported aperture births, exact arithmetic."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import argparse
import hashlib
import json


def actual_currents(C):
    r=F(0);z={}
    for n in range(1,2*C+4):
        r=16*r+sum((F(a,8*n-j) for j,a in ((7,60),(4,-30),(3,-15),(2,-15))),F(0))
        q=r.denominator;E=q
        for p in (3,5):
            while E%p==0:E//=p
        Q=q//E;c=r.numerator*pow(E,-1,Q)%Q if Q>1 else 0
        x=r-F(c,Q)
        z[n]=x.numerator//x.denominator
    return {j:z[2*j+3]-256*z[2*j+1] for j in range(1,C)}


def fourier(weights,h,M):
    result=[0]*(M//2)
    for x,w in weights.items():
        r=(h*x)%M
        result[r%(M//2)]+=w if r<M//2 else -w
    return result


def gram(X,Y,M):
    numerator=0
    for x,a in X.items():
        for y,b in Y.items():
            r=(x-y)%M
            numerator+=a*b*(6*r*r-6*M*r+M*M)
    return F(numerator,6*M**4)


def variance_controls(counts):
    word=(0,0,1,255,0,1);period=len(word)
    denominator=256**period-1
    phases=[F(sum(word[(i+j)%period]*256**(period-j-1) for j in range(period)),denominator)
            for i in range(period)]
    def kernel(x,y):
        r=x-y;r-=r.numerator//r.denominator
        return r*r-r+F(1,6)
    output=[]
    for L in (1,2,3):
        samples=[phases[i%period] for i in range(12)]
        labels=[tuple(word[(i+j)%period] for j in range(L)) for i in range(12)]
        cells={}
        for x,t in zip(samples,labels):cells.setdefault(t,[]).append(x)
        K=len(samples)
        J=sum((kernel(x,y) for x in samples for y in samples),F(0))/(K*K)
        reconstructed=sum((sum((kernel(x,y) for x in cell for y in cell),F(0))/len(cell)
                           for cell in cells.values()),F(0))/K
        R=F(1,6)-reconstructed;V=reconstructed-J
        epsilon=(2+F(15,25*26))/256**L
        for i,x in enumerate(samples):
            s=sum((F(word[(i+j)%period],256**(j+1)) for j in range(L)),F(0))
            assert x-s==phases[(i+L)%period]/256**L
            assert 0<x-s<epsilon
            counts['periodic_decoder_tail_controls']+=1
        assert R>=0 and V>=0 and J>=0 and R<=epsilon
        assert R+V+J==F(1,6)
        counts['exact_green_conditional_variance_controls']+=1
        output.append({'L':L,'R':str(R),'V':str(V),'J':str(J),'epsilon':str(epsilon)})
    # Complete knowledge of a locked phase leaves all the power in J.
    assert kernel(F(0),F(0))==F(1,6)
    output.append({'control':'known_zero_lock','R':'0','V':'0','J':'1/6'})
    counts['known_lock_variance_controls']+=1
    return output


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--target',type=Path,required=True);args=parser.parse_args()
    counts=Counter();rows=[]
    for b,C in ((2,5),(4,3),(16,3)):
        source=actual_currents(C) if b==16 else {j:(-1)**j*(3*j+1) for j in range(1,C)}
        for label,D in (('source_or_signed_control',source),('zero_current_lock',{j:0 for j in source})):
            M=b**C;v=1
            for j in range(1,C):v=(b*b*v+D[j])%b**(j+1)
            measures=[]
            for j in range(1,C):
                child=b**(j+1)
                pushed=Counter((b*b*x+D[j])%child for x in range(b**j))
                raw={x:b*pushed[x]-1 for x in range(child)}
                final=Counter()
                for x,w in raw.items():
                    for step in range(j+1,C):x=(b*b*x+D[step])%b**(step+1)
                    final[x]+=w*(M//child)
                    counts['direct_transported_atoms']+=1
                final={x:w for x,w in final.items() if w}
                assert sum(final.values())==0
                measures.append(final)
            combined=Counter()
            for nu in measures:combined.update(nu)
            assert all(combined[x]==(M if x==v else 0)-1 for x in range(M))
            counts['direct_measure_duhamel_identities']+=1
            harmonics=sorted(set((0,1,-1,b-1,b,b+1,b*b,b*b+1,M,-M)))
            for h in harmonics:
                if h and h%M:
                    vh=0;temp=h
                    while temp%b==0:temp//=b;vh+=1
                    birth=(C+vh)//2
                else:birth=None
                for j,nu in enumerate(measures,1):
                    actual=fourier(nu,h,M)
                    expected=fourier({v:M},h,M) if j==birth else [0]*(M//2)
                    assert actual==expected
                    counts['direct_transported_character_checks']+=1
            energies=[]
            if M<=256:
                for j,nu in enumerate(measures,1):
                    a=2*j-C
                    expected=F(0)
                    if a==-1:expected=(1-F(1,b*b))/6
                    elif a>=0:expected=(1-F(1,b**4))/(6*b**(2*a))
                    elif a<-1:expected=F(0)
                    value=gram(nu,nu,M)
                    assert value==expected
                    energies.append(str(value));counts['direct_bernoulli_birth_norms']+=1
                for j in range(len(measures)):
                    for k in range(j):
                        assert gram(measures[j],measures[k],M)==0
                        counts['direct_bernoulli_orthogonality_checks']+=1
                assert gram(combined,combined,M)==(1-F(1,M*M))/6
                counts['direct_screen_green_checks']+=1
            rows.append({'base':b,'screen':C,'control':label,'modulus':M,
                'final_screen':v,'integer_currents':D,'birth_energies':energies})
    variances=variance_controls(counts)
    result={'status':'VERIFIED_FINITE_EXACT','counts':dict(counts),'rows':rows,
        'conditional_variance_controls':variances,
        'target_sha256':hashlib.sha256(args.target.read_bytes()).hexdigest(),
        'scope':'Independent direct signed-histogram pushforwards and cyclotomic checks; no distribution or asymptotic inference.'}
    args.out.mkdir(parents=True,exist_ok=True)
    (args.out/'birth_audit_receipt.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':result['status'],'counts':result['counts'],'target_sha256':result['target_sha256']}))


if __name__=='__main__':main()
