#!/usr/bin/env python3
"""Finite diagnostics; exact grid B2 enclosures and declared floating FFTs.

Run: python probe.py --out OUTPUT_DIRECTORY
The source, training schedule and controls are fixed in PLAN.md.
"""
from __future__ import annotations

import argparse
import bisect
from collections import Counter, defaultdict
from fractions import Fraction
import gzip
import hashlib
import json
import math
from pathlib import Path
import sys

import numpy as np

BANK = (128, 256, 512, 1024, 2048)
TRAIN = (128, 256)
HOLDOUT = (512, 1024, 2048)
GRID = 1 << 48
ELLS = (1, 15)
COUNTS = Counter()


def source():
    a, D = 0, 1
    births = [0]
    direct = Fraction(0)
    saved = {}
    terminals = {2*B+1: B for B in BANK}
    for n in range(1, max(terminals)+1):
        poles = ((8*n-7, 60), (8*n-4, -30),
                 (8*n-3, -15), (8*n-2, -15))
        den = math.lcm(*(d for d, _ in poles))
        num = sum(c*(den//d) for d, c in poles)
        g = math.gcd(num, den)
        num, den = num//g, den//g
        nd = math.lcm(D, den)
        births.append(int(nd > D))
        a = 16*a*(nd//D) + num*(nd//den)
        D = nd
        COUNTS['source_steps'] += 1
        if n <= 65:
            direct = 16*direct + sum((Fraction(c,d) for d,c in poles), Fraction(0))
            assert direct == Fraction(a,D)
            COUNTS['direct_fraction_source_checks'] += 1
        if n in terminals:
            g = math.gcd(a,D)
            saved[terminals[n]] = (a//g,D//g)
    return saved, births


def synthetic_word(B):
    # A fixed reproducible null, not an assumption that the BBP source is random.
    w = 0
    for t in range(1, B+1):
        payload = f'SUCC-CROSS-NULL-v1:{B}:{t}'.encode()
        digit = hashlib.sha256(payload).digest()[0] & 15
        w |= digit << (4*(t-1))
    return w


def terminal(B, aq, births):
    a,q = aq
    Q,E = 1,q
    for prime in (3,5):
        while E % prime == 0:
            E //= prime
            Q *= prime
    c = (a*pow(E,-1,Q)) % Q
    u = (a*pow(Q,-1,E)) % E if E > 1 else 0
    z = (a-c*E-u*Q)//q
    assert a == c*E+u*Q+z*q
    power = 1 << (4*B)
    words = {'actual': (z+c*pow(Q,-1,power)) % power,
             'lock': (c*pow(Q,-1,power)) % power,
             'synthetic': synthetic_word(B)}
    pp=[]
    p=c
    inv16=pow(16,-1,Q)
    for t in range(1,B+1):
        p=p*inv16%Q
        pp.append(p)
    tapes={}
    for name,w in words.items():
        prev_f, prev_b, prev_p, prev_carry = 0,1,c,0
        data={'grid_p':{},'grid_f':{},'digits':[], 'birth':[], 'carry':[]}
        for ell in ELLS:
            data['grid_p'][ell]=[]
            data['grid_f'][ell]=[]
        for t,p in enumerate(pp,1):
            bt=1<<(4*t)
            f=w%(bt)
            digit=(w>>(4*(t-1)))&15
            assert f == prev_f+digit*prev_b
            assert 16*f*prev_b == (prev_f+digit*prev_b)*bt
            COUNTS['complement_recursions']+=1
            alpha=(16*p-prev_p)//Q
            assert 0<=alpha<16 and 16*p-prev_p==alpha*Q
            COUNTS['primary_recursions']+=1
            carry=(p*bt+f*Q)//(Q*bt)
            zout=alpha+digit+prev_carry-16*carry
            assert carry in (0,1) and 0<=zout<16
            znum=(p*bt+f*Q)%(Q*bt)
            prev_znum=(prev_p*prev_b+prev_f*Q)%(Q*prev_b)
            assert 16*znum*prev_b == (prev_znum+zout*Q*prev_b)*bt
            COUNTS['carry_recursions']+=1
            if name=='actual':
                assert znum == ((z*Q+c)*bt//bt) % (Q*bt)
                # znum is (z*Q+c) modulo Q*16^t; CRT proves exact grouped source.
                COUNTS['actual_crt_checks']+=1
            if name=='lock':
                assert znum == c
                COUNTS['lock_crt_checks']+=1
            for ell in ELLS:
                data['grid_p'][ell].append(((ell*p)%Q)*GRID//Q)
                data['grid_f'][ell].append(((ell*f)%bt)*GRID//bt)
            data['digits'].append(digit)
            data['birth'].append(births[2*B+1-t])
            data['carry'].append(carry)
            prev_f,prev_b,prev_p,prev_carry=f,bt,p,carry
        tapes[name]=data
    return {'Q':Q,'Q_bits':Q.bit_length(),'q_bits':q.bit_length(),'primary_charge':c},tapes


def grid_green_census(P,F):
    B=len(P)
    den=6*GRID*GRID*B
    sums=[]
    ff=F+F
    for s in range(B):
        total=0
        for t,p in enumerate(P):
            r=(p+ff[t+s]) % GRID
            total+=6*r*r-6*GRID*r+GRID*GRID
        sums.append(total)
    COUNTS['grid_bernoulli_pairs'] += B*B
    # Each P and F rounding contributes <=1/GRID in circle distance.
    # B2 is 1-Lipschitz. Mean error <=2/GRID for every registration.
    err_num=12*GRID*B
    good_lower=sum(48*(abs(v)-err_num)>=den for v in sums)
    good_upper=sum(48*(abs(v)+err_num)>=den for v in sums)
    square_num=sum(v*v for v in sums)
    avg_num=sum(sums)
    # Independent sorted-pair summation checks the census's exact mean.
    ordered=sorted(F)
    prefix=[0]
    for f in ordered: prefix.append(prefix[-1]+f)
    ff_sum=prefix[-1]
    ff_square=sum(f*f for f in F)
    independent=0
    for p in P:
        k=bisect.bisect_left(ordered,GRID-p)
        independent += B*(6*p*p-6*GRID*p+GRID*GRID)
        independent += (12*p-6*GRID)*ff_sum+6*ff_square
        independent += 12*GRID*((B-k)*(GRID-p)-(ff_sum-prefix[k]))
        COUNTS['sorted_pair_queries']+=1
    assert independent == avg_num
    COUNTS['census_mean_independent_checks']+=1
    square_den=B*den*den
    s0=B//3
    summary={
        'denominator':str(den), 'absolute_error_bound':f'2/{GRID}',
        'selected_numerator':str(sums[0]), 'selected_display':sums[0]/den,
        'rotated_lock_or_tape_offset':s0,
        'rotated_selected_numerator':str(sums[s0]),
        'rotated_selected_display':sums[s0]/den,
        'minimum_numerator':str(min(sums)), 'maximum_numerator':str(max(sums)),
        'mean_numerator':str(avg_num),'mean_denominator':str(B*den),
        'square_mean_numerator':str(square_num),'square_mean_denominator':str(square_den),
        'rms_grid_display':math.sqrt(square_num/square_den),
        'threshold':'1/48','certified_at_least_threshold':good_lower,
        'possibly_at_least_threshold':good_upper,
        'ambiguous':good_upper-good_lower,
        'raw_vector_sha256':hashlib.sha256(json.dumps(sums,separators=(',',':')).encode()).hexdigest(),
    }
    # Square mean error <=(2/GRID)*(1/3+2/GRID) since |B2|<=1/6.
    summary['square_mean_absolute_error_bound']=str(Fraction(2,GRID)*(Fraction(1,3)+Fraction(2,GRID)))
    return summary, sums


def spectral(P,F):
    B=len(P)
    A=np.exp(2j*np.pi*np.array(P,dtype=float)/GRID)
    C=np.exp(2j*np.pi*np.array(F,dtype=float)/GRID)
    ah=np.fft.fft(A)/B
    ch=np.fft.fft(C)/B
    pw=np.abs(ch)**2
    sortedpw=np.sort(pw)[::-1]
    align=ah[(-np.arange(B))%B]*ch
    rr=np.fft.ifft(align)*B
    for s in (0,3,B//3):
        direct=np.mean(A*np.roll(C,-s))
        assert abs(rr[s]-direct) < 2e-12
        COUNTS['floating_fft_direct_checks']+=1
    lhs=float(np.mean(np.abs(rr)**2))
    rhs=float(np.sum(np.abs(align)**2))
    assert abs(lhs-rhs)<2e-12
    assert rhs <= float(np.max(np.abs(ah)**2))+2e-12
    assert abs(float(pw.sum())-1)<2e-12
    COUNTS['floating_parseval_checks']+=3
    shifted=np.roll(C,-(B//3))
    assert np.max(np.abs(np.abs(np.fft.fft(shifted)/B)**2-pw))<2e-12
    COUNTS['floating_shift_power_checks']+=1
    return {
        'selected_signed_amplitude_abs':float(abs(rr[0])),
        'rotated_signed_amplitude_abs':float(abs(rr[B//3])),
        'signed_spectrum_l1':float(np.abs(align).sum()),
        'registration_mean_square':lhs,'parseval_mean_square':rhs,
        'primary_max_power':float(np.max(np.abs(ah)**2)),
        'complement_max_power':float(pw.max()),
        'complement_effective_modes':float(1/np.sum(pw**2)),
        'best_mode_mass':{str(K):float(sortedpw[:K].sum()) for K in (1,4,16,max(1,int(B**(1/3))))},
        'best_l2_error_16':float(math.sqrt(max(0,1-sortedpw[:16].sum()))),
        'label':'floating diagnostic, not interval certified',
    }


def train_predictors(all_tapes):
    results=[]
    for tape in ('actual','lock','synthetic'):
        for model in ('previous_digit','previous_clock_birth'):
            table=defaultdict(Counter)
            pooled=Counter()
            def features(B,t,data):
                if model=='previous_digit': return (data['digits'][t-1],)
                return (data['digits'][t-1],(t+1)%4,data['birth'][t])
            for B in TRAIN:
                data=all_tapes[B][tape]
                for t in range(1,B):
                    value=data['digits'][t]
                    table[features(B,t,data)][value]+=1
                    pooled[value]+=1
            majority=lambda counts:max(range(16),key=lambda x:(counts[x],-x))
            fallback=majority(pooled)
            frozen={k:majority(v) for k,v in table.items()}
            rows=[]
            for B in BANK:
                data=all_tapes[B][tape]
                wrong,baseline,unknown=0,0,0
                for t in range(1,B):
                    key=features(B,t,data)
                    unknown+=int(key not in frozen)
                    pred=frozen.get(key,fallback)
                    wrong+=int(pred!=data['digits'][t])
                    baseline+=int(fallback!=data['digits'][t])
                    COUNTS['exact_digit_predictions']+=1
                rows.append({'B':B,'role':'train' if B in TRAIN else 'holdout',
                    'mistakes':wrong,'baseline_mistakes':baseline,'samples':B-1,
                    'unknown_labels':unknown,'error_display':wrong/(B-1)})
            results.append({'tape':tape,'model':model,'labels':len(frozen),
                'fallback_digit':fallback,'rows':rows})
    return results


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',default='.')
    args=parser.parse_args()
    dest=Path(args.out);dest.mkdir(parents=True,exist_ok=True)
    snapshots,births=source()
    all_tapes={}; rows=[];raw=[]
    for B in (8,16,32):
        for name,F,target in (
                ('constant',[0]*B,Fraction(1,6)),
                ('uniform_grid',[t*(GRID//B) for t in range(B)],Fraction(1,6*B*B))):
            fixture,values=grid_green_census([0]*B,F)
            assert all(Fraction(value,int(fixture['denominator']))==target for value in values)
            COUNTS['exact_census_fixture_registrations']+=B
    for B in BANK:
        meta,tapes=terminal(B,snapshots[B],births)
        all_tapes[B]=tapes
        print(f'B={B}: exact source/CRT/carry done',flush=True)
        for ell in ELLS:
            for name,data in tapes.items():
                row={'B':B,'role':'train' if B in TRAIN else 'holdout',
                    'ell':ell,'tape':name,**meta,
                    'spectral':spectral(data['grid_p'][ell],data['grid_f'][ell])}
                if name != 'synthetic':
                    census,values=grid_green_census(data['grid_p'][ell],data['grid_f'][ell])
                    row['certified_green_census']=census
                    if name=='lock':
                        a=Fraction(ell*meta['primary_charge'],meta['Q'])
                        exact=Fraction(1,6)-a*(1-Fraction(1,16**B))/(15*B)
                        exact+=a*a*(1-Fraction(1,256**B))/(255*B)
                        assert abs(exact-Fraction(values[0],int(census['denominator']))) <= Fraction(2,GRID)
                        row['lock_closed_form_display']=float(exact)
                        COUNTS['lock_closed_form_enclosures']+=1
                    raw.append({'B':B,'ell':ell,'tape':name,
                        'denominator':census['denominator'],
                        'absolute_error_bound':census['absolute_error_bound'],
                        'numerators':[str(v) for v in values]})
                rows.append(row)
        print(f'B={B}: spectra and certified registration census done',flush=True)
    raw_bytes=json.dumps(raw,separators=(',',':')).encode()
    compressed=gzip.compress(raw_bytes,mtime=0)
    (dest/'census_raw.json.gz').write_bytes(compressed)
    receipt={
        'parent':'8ff7af641e65c45b4503fa99e7cefb8444503dc2',
        'python':sys.version,'numpy':np.__version__,'grid':GRID,
        'training_shells':TRAIN,'holdout_shells':HOLDOUT,'ells':ELLS,
        'predictors':train_predictors(all_tapes),'counts':dict(COUNTS),
        'rows':rows,'raw_sha256':hashlib.sha256(raw_bytes).hexdigest(),
        'archive_sha256':hashlib.sha256(compressed).hexdigest(),
        'scope':'Finite exact recurrences/counts and certified B2 grid enclosures; FFT diagnostics are floating. No normality or asymptotic decay claim.',
    }
    (dest/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps({'counts':receipt['counts'],'archive_sha256':receipt['archive_sha256']}),flush=True)


if __name__=='__main__':
    main()
