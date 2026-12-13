#!/usr/bin/env python3
"""Exact finite Shannon identities using rational prime-log vectors."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import json
import math


@lru_cache(None)
def log_int(n):
    assert n >= 1
    out = {}
    p = 2
    while p*p <= n:
        power = 0
        while n % p == 0:
            n //= p
            power += 1
        if power:
            out[p] = Q(power)
        p += 1
    if n > 1:
        out[n] = Q(1)
    return out


def plus(*terms):
    out = {}
    for scale, vector in terms:
        for prime, coefficient in vector.items():
            out[prime] = out.get(prime, Q(0)) + scale*coefficient
    return {p:c for p,c in out.items() if c}


def difference(x, y):
    return plus((Q(1),x),(Q(-1),y))


def entropy(rows, keys):
    counts = Counter(tuple(row[key] for key in keys) for row in rows)
    N = len(rows)
    return plus((Q(1),log_int(N)),
                *((-Q(c,N),log_int(c)) for c in counts.values()))


def conditional(rows, left, given):
    return difference(entropy(rows,left+given),entropy(rows,given))


def mutual(rows, left, right, given=()):
    return plus((Q(1),entropy(rows,left+given)),
                (Q(1),entropy(rows,right+given)),
                (Q(-1),entropy(rows,given)),
                (Q(-1),entropy(rows,left+right+given)))


def serial(vector):
    return {str(p):str(c) for p,c in sorted(vector.items())}


def bits(vector):
    return sum(float(c)*math.log2(p) for p,c in vector.items())


COUNTS = Counter()


def check_case(rows, M, name, details=False):
    for row in rows:
        assert row['Z'] == (row['A']+row['F']+row['C']) % M
        row['G'] = (row['F'],row['C'])
        COUNTS['exact_carry_vertices'] += 1
    hA = conditional(rows,('A',),('T',))
    hZ = conditional(rows,('Z',),('T',))
    dA = difference(log_int(M),hA)
    dZ = difference(log_int(M),hZ)
    iAG = mutual(rows,('A',),('G',),('T',))
    iZG = mutual(rows,('Z',),('G',),('T',))
    net = difference(iAG,iZG)
    assert difference(difference(dZ,dA),net) == {}
    COUNTS['exact_conditional_balance'] += 1

    unconditional_dZ = difference(log_int(M),entropy(rows,('Z',)))
    iZT = mutual(rows,('Z',),('T',))
    assert plus((Q(1),dA),(Q(1),net),(Q(-1),iZT)) == unconditional_dZ
    COUNTS['exact_observer_correction'] += 1

    netF = difference(mutual(rows,('A',),('F',),('T',)),
                      mutual(rows,('Z',),('F',),('T',)))
    carry_difference = difference(mutual(rows,('A',),('C',),('F','T')),
                                  mutual(rows,('Z',),('C',),('F','T')))
    assert difference(net,netF) == carry_difference
    COUNTS['exact_carry_information_decomposition'] += 1

    uncond_net = difference(mutual(rows,('A',),('G',)),
                            mutual(rows,('Z',),('G',)))
    iAT = mutual(rows,('A',),('T',))
    assert net == plus((Q(1),uncond_net),(Q(1),iZT),(Q(-1),iAT))
    COUNTS['exact_transcript_change_identity'] += 1
    result = {'name':name,'samples':len(rows),'M':M,
        'output_deficit_exact_prime_logs':serial(unconditional_dZ),
        'net_conditional_exact_prime_logs':serial(net),
        'diagnostic_bits':{'H_A_given_T':bits(hA),'H_Z_given_T':bits(hZ),
            'I_A_G_given_T':bits(iAG),'I_Z_G_given_T':bits(iZG),
            'I_Z_T':bits(iZT),'net':bits(net)},
        'numeric_label':'display only; identities checked as exact prime-log vectors'}
    return result


def force(n):
    return Q(60,8*n-7)-Q(30,8*n-4)-Q(15,8*n-3)-Q(15,8*n-2)


def source_cases():
    saved, r = {}, Q(0)
    for n in range(1,258):
        r = 16*r+force(n)
        COUNTS['literal_fraction_source_steps'] += 1
        if n in (65,129,257):
            saved[(n-1)//2] = r
    all_results=[]
    for B,r in saved.items():
        numerator,q=r.numerator,r.denominator
        Q35,E=1,q
        for p in (3,5):
            while E%p==0:
                E//=p
                Q35*=p
        c=numerator*pow(E,-1,Q35)%Q35 if Q35>1 else 0
        u=numerator*pow(Q35,-1,E)%E if E>1 else 0
        z=r-Q(c,Q35)-Q(u,E)
        assert z.denominator==1
        z=z.numerator
        whole=16**B
        w=(z+c*pow(Q35,-1,whole))%whole
        pfrac=Q(c,Q35)
        inv16=pow(16,-1,Q35)
        residue=c
        phases=[]
        for t in range(1,B+1):
            residue=residue*inv16%Q35
            P=Q(residue,Q35)
            F=Q(w%(16**t),16**t)
            Z=(P+F)%1
            assert Z==(Q(z)+Q(c,Q35))/(16**t)%1
            phases.append((t,P,F,Z))
            COUNTS['independent_CRT_proxy_checks']+=1
        for L in (1,2,3):
            M=16**L
            core=[]
            for t,P,F,Z in phases:
                A=int(M*P)
                V=int(M*F)
                O=int(M*Z)
                C=int((M*P)%1+(M*F)%1)
                assert C in (0,1)
                core.append({'A':A,'F':V,'C':C,'Z':O,'clock':t})
            for context in ('empty','clock_mod4','full_clock','output'):
                rows=[]
                for item in core:
                    row=dict(item)
                    row['T']={'empty':0,'clock_mod4':row['clock']%4,
                              'full_clock':row['clock'],'output':row['Z']}[context]
                    rows.append(row)
                all_results.append(check_case(rows,M,f'actual_B{B}_L{L}_{context}'))
                if context=='full_clock':
                    assert conditional(rows,('A',),('T',)) == {}
                    assert conditional(rows,('Z',),('T',)) == {}
                    COUNTS['full_clock_zero_uncertainty_controls']+=1
    return all_results


def main():
    controls=[]
    for M in (16,256,4096):
        for kind in ('lock','balanced_extensive'):
            rows=[]
            for a in range(M):
                f=(-a if kind=='lock' else 2*a)%M
                rows.append({'A':a,'F':f,'C':0,'Z':(a+f)%M,'T':0})
            controls.append(check_case(rows,M,f'{kind}_M{M}'))
            if kind=='lock':
                assert entropy(rows,('Z',))=={}
                assert mutual(rows,('A',),('F',))==log_int(M)
            else:
                assert entropy(rows,('Z',))==log_int(M)
                assert mutual(rows,('A',),('F',))==log_int(M//2)
                assert mutual(rows,('Z',),('F',))==log_int(M//2)
            COUNTS['closed_form_exact_controls']+=1
    for M in (4,16,64):
        for given in ('empty','output'):
            rows=[{'A':a,'F':(s-a)%M,'C':0,'Z':s,
                   'T':(0 if given=='empty' else s)}
                  for a in range(M) for s in range(M)]
            controls.append(check_case(rows,M,f'learned_uniform_output_M{M}_{given}'))
            target={} if given=='empty' else log_int(M)
            assert mutual(rows,('A',),('F',),('T',))==target
            assert entropy(rows,('Z',))==log_int(M)
            COUNTS['closed_form_exact_controls']+=1
    hidden=[]
    for a in range(16):
        for h in range(256):
            hidden.append({'A':a,'F':2*a%16,'C':0,'Z':3*a%16,'T':h})
    controls.append(check_case(hidden,16,'independent_8_hidden_bits'))
    assert entropy(hidden,('T',))==log_int(256)
    assert mutual(hidden,('Z',),('T',))=={}
    COUNTS['closed_form_exact_controls']+=1
    actual=source_cases()
    result={'status':'passed','method':'exact rational prime-log vectors; display logarithms only are floating',
       'checks':dict(COUNTS),'controls':controls,'actual_CRT_cases':actual,
       'scope':'finite identities and calibrated controls; no selected source entropy-rate bound'}
    target=Path(__file__).with_name('receipt.json')
    target.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':'passed','checks':dict(COUNTS),'receipt':str(target)},indent=2,sort_keys=True))


if __name__=='__main__':
    main()
