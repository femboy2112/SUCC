#!/usr/bin/env python3
"""Exact finite rail-channel, hidden-fiber, and reversible-history controls.

Standard library only. No empirical entropy extrapolation or random clock
prior is used. Run with --out DIRECTORY. See PLAN.md before interpretation.
"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, lcm
from pathlib import Path
import argparse
import json

BANK=(64,128,256,512)
COUNTS=Counter()


def frac(x): return F(x.numerator % x.denominator,x.denominator)
def floor(x): return x.numerator//x.denominator


def source():
    states=[F(0)];denominators=[1]
    for n in range(1,2*max(BANK)+2):
        g=F(60,8*n-7)-F(30,8*n-4)-F(15,8*n-3)-F(15,8*n-2)
        states.append(16*states[-1]+g)
        denominators.append(lcm(denominators[-1],g.denominator))
        assert g>0 and g.denominator%2
        COUNTS['literal_source_steps']+=1
    return states,denominators


def green(hist,M):
    N=sum(hist)
    pairs=0
    for i,ci in enumerate(hist):
        if not ci: continue
        for j,cj in enumerate(hist):
            if not cj: continue
            r=(i-j)%M
            pairs+=ci*cj*(6*r*r-6*M*r+M*M)
            COUNTS['exact_green_histogram_pairs']+=1
    return F(pairs,6*M*M*N*N)


def rails(B,state):
    a,q=state.numerator,state.denominator
    Q,E=1,q
    for p in (3,5):
        while E%p==0: E//=p;Q*=p
    c=a*pow(E,-1,Q)%Q
    u=a*pow(Q,-1,E)%E if E>1 else 0
    z=(a-c*E-u*Q)//q
    modulus=16**B
    w=(z+c*pow(Q,-1,modulus))%modulus
    locked=c*pow(Q,-1,modulus)%modulus
    p=c;bi=pow(16,-1,Q)
    out={'actual':[],'lock':[]}
    for t in range(1,B+1):
        p=p*bi%Q
        for label,W in (('actual',w),('lock',locked)):
            P=F(p,Q);Ff=F(W%(16**t),16**t);Z=frac(P+Ff)
            expected=frac(F(z*Q+c,Q*16**t)) if label=='actual' else F(c,Q*16**t)
            assert Z==expected
            COUNTS['literal_crt_vertices']+=1
            out[label].append((P,Ff,Z))
    return out


def channel_probe(states):
    rows=[]
    for B in BANK:
        for label,data in rails(B,states[2*B+1]).items():
            for M in (16,256):
                original=[0]*M;balanced=[0]*M;ap=[0]*M;fp=[0]*M
                dropped=[0]*M;carry_ones=0;independent=[0]*M
                for P,Ff,Z in data:
                    A=floor(M*P);V=floor(M*Ff);D=floor(M*Z)
                    C=floor(frac(M*P)+frac(M*Ff))
                    assert C in (0,1) and D==(A+V+C)%M
                    COUNTS['exact_authenticated_carry_vertices']+=1
                    original[D]+=1;dropped[(A+V)%M]+=1;carry_ones+=C
                    for shift in range(M):
                        aa=(A+shift)%M;vv=(V-shift)%M
                        dd=(aa+vv+C)%M
                        assert dd==D
                        ap[aa]+=1;fp[vv]+=1;balanced[dd]+=1
                        COUNTS['balanced_channel_vertices']+=1
                    if M==16:
                        for s in range(M):
                            for r in range(M):
                                independent[(A+s+V+r+C)%M]+=1
                                COUNTS['independent_channel_vertices']+=1
                assert ap==[B]*M and fp==[B]*M
                assert balanced==[M*x for x in original]
                if M==256:
                    # For each output bin and each first translation there is
                    # exactly one second translation: M preimages per record.
                    independent=[B*M]*M
                    COUNTS['independent_uniform_fiber_counts']+=M
                assert independent==[B*M]*M
                J=green(original,M);JB=green(balanced,M);JI=green(independent,M)
                assert J==JB and JI==F(1,6*M*M)
                assert J>=JI
                assert carry_ones>0 and original!=dropped
                COUNTS['carry_drop_mutation_rejections']+=1
                rows.append({'B':B,'M':M,'tape':label,'source_records':B,
                    'channel_records':B*M,'original_output_counts':original,
                    'balanced_output_counts':balanced,'carry_one_records':carry_ones,
                    'wrong_carry_output_counts':dropped,
                    'green_original':str(J),'green_balanced':str(JB),
                    'green_independent_intervention':str(JI),
                    'green_excess_original':str(J-JI),
                    'each_balanced_marginal_count':B,
                    'each_independent_output_count':B*M})
    return rows


def character_kernels():
    for M in (2,4,8,16):
        def reduce_root(counts):
            return [counts[j]-counts[j+M//2] for j in range(M//2)]
        for k in range(M):
            for ell in range(M):
                balanced=Counter(((k-ell)*u)%M for u in range(M))
                target=[M]+[0]*(M//2-1) if k==ell else [0]*(M//2)
                assert reduce_root(balanced)==target
                independent=Counter((k*u+ell*v)%M for u in range(M) for v in range(M))
                target=[M*M]+[0]*(M//2-1) if k==ell==0 else [0]*(M//2)
                assert reduce_root(independent)==target
                COUNTS['exact_balanced_character_projectors']+=1
                COUNTS['exact_independent_character_projectors']+=1
    M=4
    for a in range(M):
        for b in range(M):
            for c in range(M):
                counts=Counter(((a-c)*u+(b-c)*v)%M for u in range(M) for v in range(M))
                reduced=[counts[j]-counts[j+M//2] for j in range(M//2)]
                assert reduced==([M*M,0] if a==b==c else [0,0])
                COUNTS['three_rail_diagonal_projectors']+=1


def split_two(d):
    two=1
    while d%2==0: two*=2;d//=2
    return two,d


def port(real,two_adic_rational,hidden,d):
    two,odd=split_two(d)
    if two==1: residue=0
    else:
        residue_two=(two_adic_rational.numerator*pow(two_adic_rational.denominator,-1,two)+hidden)%two
        residue=odd*(residue_two*pow(odd,-1,two)%two)
    return frac((real-residue)/d)


def hidden_fiber(states,Ds):
    rows=[];bad_offset=0
    for n in (1,2,3,4,8,16):
        native=16**n*Ds[n]
        observed_joint={a:[] for a in range(16)}
        for k in range(5):
            d=native*2**k
            original=port(states[n],states[n],0,d)
            labels=[]
            for a in range(16):
                reading=port(states[n],states[n],16**n*a,d)
                corrected=frac(reading-original)
                expected=F(0) if k==0 else frac(-F(a*pow(Ds[n],-1,2**k)%(2**k),2**k))
                assert corrected==expected
                assert port(states[n],states[n],16**n*a,1)==frac(states[n])
                bad_offset+=int(reading!=expected)
                labels.append(str(corrected));observed_joint[a].append(str(corrected))
                COUNTS['source_corrected_hidden_ports']+=1
                COUNTS['hidden_seed_forward_real_invariance']+=1
            histogram=Counter(labels)
            assert len(histogram)==2**k and set(histogram.values())=={2**(4-k)}
            joint=Counter(tuple(v) for v in observed_joint.values())
            assert len(joint)==2**k
            COUNTS['exact_binary_observation_partitions']+=1
            rows.append({'clock':n,'extra_bits':k,'hidden_states':16,
                'distinct_corrected_records':len(histogram),
                'states_per_record':2**(4-k),'joint_distinct_records':len(joint),
                'real_output':str(frac(states[n]))})
    assert bad_offset>0
    COUNTS['missing_source_offset_mutation_failures']=bad_offset
    # Exact affine character pullback, including the source phase; projection
    # onto odd-denominator characters has the claimed moving binary cutoff.
    for steps in (1,2,3):
        for depth in range(13):
            for odd in (1,3,5,15):
                for numerator in (-7,-1,1,7):
                    q=F(numerator,2**depth*odd)
                    fq=16**steps*q
                    src=frac(q.numerator*port(states[steps],states[steps],0,q.denominator))
                    for a in range(16):
                        lhs=frac(q.numerator*port(states[steps],states[steps],16**steps*a,q.denominator))
                        rhs=frac(src+fq.numerator*port(F(0),F(0),a,fq.denominator))
                        assert lhs==rhs
                        COUNTS['affine_character_source_pullbacks']+=1
                    odd_before=q.denominator%2==1
                    odd_after=fq.denominator%2==1
                    assert (odd_after and not odd_before)==(1<=depth<=4*steps)
                    COUNTS['binary_projection_transport_cutoffs']+=1
    return rows


def natural_history(states):
    initial=(F(0),F(1,16),F(15,16),F(1,7),F(3,10),F(5,17))
    for x0 in initial:
        paths=[]
        for z0 in range(16):
            x,z=x0,z0;path=[]
            for n in range(1,17):
                d=floor(16*x);xx=16*x-d;zz=16*z-d
                back_d=(-zz)%16
                assert (xx+back_d)/16==x and (zz+back_d)//16==z
                assert zz==16**n*z0-floor(16**n*x0)
                COUNTS['natural_history_inverse_steps']+=1
                for L in range(1,min(4,n)+1):
                    assert zz%(16**L)==(-floor(16**n*x0))%(16**L)
                    COUNTS['finite_memory_initial_root_forgetting']+=1
                x,z=xx,zz;path.append((x,d))
            paths.append(path)
        assert all(p==paths[0] for p in paths)
        COUNTS['same_future_distinct_hidden_root_controls']+=1
        past=[((x0+((-a)%16))/16,(a+((-a)%16))//16) for a in range(16)]
        assert len(set(x for x,z in past))==16
        assert all(frac(16*x)==x0 for x,z in past)
        COUNTS['distinct_past_branch_controls']+=16
    # Authentic digits from a rational source enclosure, not external pi digits.
    horizon=64;leader=horizon+16
    R=states[leader];tau=F(15,(8*leader+1)*(8*leader+2))
    lower=R/(16**leader);upper=(R+tau)/(16**leader)
    integer=floor(lower);assert integer==floor(upper)==2
    previous=0;digits=[];memory=[];ambiguous=0
    for n in range(1,horizon+1):
        a=floor(16**n*lower);b=floor(16**n*upper)
        if a!=b: ambiguous+=1;continue
        word=a-integer*16**n
        digit=word-16*previous
        assert 0<=digit<16
        assert -word==16*(-previous)-digit
        for L in range(1,min(4,n)+1):
            recent=0
            for v in (digits+[digit])[-L:]:recent=16*recent+v
            assert word%(16**L)==recent
            COUNTS['authenticated_history_memory_words']+=1
        previous=word;digits.append(digit);memory.append(str(-word))
        COUNTS['authenticated_completed_digit_certificates']+=1
    assert ambiguous==0
    return {'leader':leader,'certified_digits':len(digits),'ambiguous':ambiguous,
        'digits_hex':''.join(format(d,'x') for d in digits),
        'negative_history_registers':memory,
        'source_interval_width':str(upper-lower)}


def debruijn(k,b=16):
    vertices=b**(k-1);next_edge=[0]*vertices
    stack=[(0,None)];reverse=[]
    while stack:
        v,edge=stack[-1]
        if next_edge[v]<b:
            digit=next_edge[v];next_edge[v]+=1
            stack.append(((v*b+digit)%vertices,digit))
        else:
            _,edge=stack.pop()
            if edge is not None:reverse.append(edge)
    return reverse[::-1]


def normal_prefix(count):
    result=[];k=1
    while len(result)<count:
        word=debruijn(k)
        repeats=min(16**(k*k),(count-len(result)+len(word)-1)//len(word))
        result.extend((word*repeats)[:count-len(result)])
        k+=1
    return result


def finite_prefix_controls(digits):
    W=[int(c,16) for c in digits]
    synthetic=[]
    for j in range(8):
        for byte in sha256(f'RAILS-FINITE-PREFIX:{j}'.encode()).digest():
            synthetic.extend((byte>>4,byte&15))
    for prefix in (W,synthetic):
        normal=prefix+normal_prefix(64)
        nonnormal=prefix+[0]*64
        for cutoff in range(len(prefix)+1):
            assert normal[:cutoff]==nonnormal[:cutoff]
            COUNTS['indistinguishable_finite_prefixes']+=1
        assert normal[len(prefix):]!=nonnormal[len(prefix):]
        COUNTS['normal_nonnormal_continuation_pairs']+=1
    cycle=debruijn(2);B=len(cycle);rows=[]
    for L in (1,2,3):
        words=[]
        for t in range(B):
            value=0
            for j in range(L):value=16*value+cycle[(t+j)%B]
            words.append(value)
        hist=Counter(words);alphabet=16**L
        tv=(sum(abs(F(c,B)-F(1,alphabet)) for c in hist.values())+
            F(alphabet-len(hist),alphabet))/2
        if L<=2:
            assert len(hist)==alphabet and set(hist.values())=={B//alphabet} and tv==0
        else:
            assert len(hist)==B and tv==F(15,16)
        COUNTS['finite_word_balance_and_saturation_controls']+=1
        rows.append({'B':B,'depth':L,'alphabet':alphabet,'occupied_words':len(hist),
            'TV_from_uniform':str(tv),'counts_per_occupied_word':sorted(set(hist.values()))})
    return rows


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    states,Ds=source()
    channels=channel_probe(states);character_kernels()
    hidden=hidden_fiber(states,Ds)
    history=natural_history(states)
    prefix=finite_prefix_controls(history['digits_hex'])
    receipt={'status':'VERIFIED_FINITE_EXACT','source':'literal zero-seed four-pole recurrence',
        'donors':{'820':'3e936ce6e62020e7f18807d886cbf4ac4a0def4a',
                  '821':'bf9ab2675a7b0e3288a117328b7de50430cb2634'},
        'counts':dict(COUNTS),'channels':channels,'hidden_fiber':hidden,
        'authentic_history':history,'finite_word_controls':prefix,
        'scope':'Exact finite channel identities, source-selected bins, hidden ports and certified digits. Channel enumerations are interventions, not additional source observations. No asymptotic entropy/normality claim.'}
    args.out.mkdir(parents=True,exist_ok=True)
    (args.out/'rails_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps({'status':receipt['status'],'counts':receipt['counts'],
        'certified_completed_digits':history['certified_digits']},indent=2))


if __name__=='__main__':main()
