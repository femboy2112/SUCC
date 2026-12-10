#!/usr/bin/env python3
"""Exact original-source complementary-screen gluing probe; no asymptotic inference.

Uses only standard-library integer/Fraction arithmetic. Run:
    python gluing_probe.py --max-shell 512 --output gluing_receipt.json
"""
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import argparse, hashlib, json, platform

BBASE=16

def g(n):
    return F(60,8*n-7)-F(30,8*n-4)-F(15,8*n-3)-F(15,8*n-2)

def g_polynomial(n):
    return F(15*(120*n*n-89*n+16),(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))

def mod_inverse(a,m):
    return 0 if m==1 else pow(a,-1,m)

def decompose(r):
    A,q=r.numerator,r.denominator
    assert q%2==1
    E,Q=q,1
    for p in (3,5):
        while E%p==0:
            E//=p;Q*=p
    c=(A*mod_inverse(E,Q))%Q
    numer=A-c*E
    assert numer%Q==0
    tmp=numer//Q
    u=tmp%E
    z=(tmp-u)//E
    a,e=F(c,Q),F(u,E)
    assert r==z+a+e and 0<=a<1 and 0<=e<1
    return {'z':z,'a':a,'e':e,'c':c,'Q':Q,'u':u,'E':E}

def ord16(n):
    assert n
    a=0
    while n%16==0:
        n//=16;a+=1
    return a

def frac(x):
    return x-x.numerator//x.denominator

def b2(x):
    x=frac(x)
    return x*x-x+F(1,6)

def circle_dist(x,y):
    d=abs(frac(x-y))
    return min(d,1-d)

def run(max_shell):
    counts=Counter()
    state={}
    r=F(0)
    zprev=0
    for n in range(1,2*max_shell+4):
        gn=g(n)
        assert gn==g_polynomial(n)
        counts['independent_forcing_identities']+=1
        r=16*r+gn
        s=decompose(r)
        counts['literal_source_steps']+=1
        if n%2==1 and n>=3:
            B=(n-1)//2
            M=16**B
            s.update({'n':n,'r':r,'v':s['z']%M,
                      'w':(s['z']+s['c']*mod_inverse(s['Q'],M))%M})
            assert (s['w']-s['c']*mod_inverse(s['Q'],M))%M==s['v']
            counts['crt_screen_identities']+=1
            state[B]=s
        zprev=s['z']
    D={}
    for B in range(1,max_shell+1):
        x,y=state[B],state[B+1]
        N=x['n']
        d=y['z']-256*x['z']
        df=256*(x['a']+x['e'])+16*g(N+1)+g(N+2)-(y['a']+y['e'])
        assert F(d)==df
        assert -1<=d<=517
        if B>=4: assert -1<=d<=512
        D[B]=d
        counts['current_fraction_vs_integer']+=1
        assert (256*x['v']+d)%(16**(B+1))==y['v']
        counts['actual_aperture_gluing']+=1
        assert frac(16*F(x['v'],16**B)+F(d,16**(B+1)))==F(y['v'],16**(B+1))
        counts['real_normalized_gluing']+=1
        if B>=2:
            lock_error=(-d)%(16**(B+1))
            assert (lock_error==0)==(d==0)
            counts['lock_source_error_identity']+=1
        if (-d)%(16**(B+1))!=d%(16**(B+1)):
            assert (256*x['v']-d)%(16**(B+1))!=y['v']
            counts['wrong_current_sign_detected']+=1
        if (16*x['v']+d)%(16**(B+1))!=y['v']:
            counts['wrong_clock_multiplier_detected']+=1
        wrongx=(x['w']+x['c']*mod_inverse(x['Q'],16**B))%(16**B)
        wrongy=(y['w']+y['c']*mod_inverse(y['Q'],16**(B+1)))%(16**(B+1))
        if (256*wrongx+d)%(16**(B+1))!=wrongy:
            counts['wrong_primary_sign_detected']+=1
    for B in range(2,max_shell+1):
        memory=sum(256**(B-1-j)*D[j] for j in range(B//2,B))%(16**B)
        assert memory==state[B]['v']
        counts['finite_current_memory']+=1
    # Every representative of small apertures, then an explicit nonuniform sample
    # of larger apertures. These are finite algebraic controls, not digit-law tests.
    for B0 in range(1,17):
        M0=16**B0
        deltas=set(range(min(M0,256)))
        deltas.update(16**a for a in range(B0))
        deltas.update(15*16**a for a in range(B0))
        for delta in sorted(deltas):
            alt=(state[B0]['v']+delta)%M0
            threshold=B0 if delta==0 else 2*B0-ord16(delta)
            for B in range(B0,2*B0+2):
                expected=(state[B]['v']+256**(B-B0)*delta)%(16**B)
                assert alt==expected
                counts['initial_difference_transport']+=1
                if B>=threshold: assert alt==state[B]['v']
                else: assert alt!=state[B]['v']
                counts['sharp_extinction_times']+=1
                alt=(256*alt+D[B])%(16**(B+1))
    # Arbitrary injected errors: exact variation-of-constants and the causal cutoff.
    for B0 in (1,3,7):
        delta=16**(B0-1)+1
        alt=(state[B0]['v']+delta)%(16**B0)
        errors={j:(j*j+7*j+3)%(16**(j+1)) for j in range(B0,65)}
        for B in range(B0,65):
            rhs=256**(B-B0)*delta+sum(256**(B-1-j)*errors[j] for j in range(B0,B))
            assert (alt-state[B]['v'])%(16**B)==rhs%(16**B)
            counts['driven_error_transport']+=1
            if B>=2*B0:
                recent=sum(256**(B-1-j)*errors[j] for j in range(B//2,B))
                assert rhs%(16**B)==recent%(16**B)
                counts['error_memory_cutoff']+=1
            alt=(256*alt+D[B]+errors[B])%(16**(B+1))
    # Independent parity reindexing and bounded-depth real readout.
    for B in range(2,max_shell+1):
        k=B//2
        factor=1 if B%2==0 else 16
        last=k if B%2==0 else k+1
        full=sum((F(D[k+r],256**(r+1)) for r in range(last)),F(0))*factor
        V=F(state[B]['v'],16**B)
        assert frac(full)==V
        counts['parity_local_decoder']+=1
        for Llocal in range(1,min(9,k+1)):
            short=sum((F(D[k+r],256**(r+1)) for r in range(Llocal)),F(0))*factor
            assert circle_dist(short,V)<=F(factor*517,255*256**Llocal)
            counts['finite_local_decoder_bounds']+=1
            end=state[k+Llocal]
            start=state[k]
            pulse=sum((F(16*g(state[k+r]['n']+1)+g(state[k+r]['n']+2),256**(r+1))
                       for r in range(Llocal)),F(0))
            current=sum((F(D[k+r],256**(r+1)) for r in range(Llocal)),F(0))
            assert current==start['a']+start['e']+pulse-(end['a']+end['e'])/256**Llocal
            counts['infinite_decoder_finite_telescope']+=1
    # Directly recompute selected CRT states after fixed dyadic seed changes.
    for B in (2,4,8,16,32,64):
        orig=state[B];N=orig['n'];M=16**B
        for rseed in (1,B,B+1,B+2,N):
            seed=F(1,16**rseed)
            changed=decompose(orig['r']+16**N*seed)
            assert changed['a']==orig['a'] and changed['e']==orig['e']
            delta=16**(N-rseed)
            assert (changed['z']-orig['z'])%M==delta%M
            counts['dyadic_seed_exact_readouts']+=1
            if rseed<=B+1: assert changed['z']%M==orig['v']
            else: assert changed['z']%M!=orig['v']
            counts['sharp_dyadic_aperture_boundary']+=1
    # Tail-current seed authentication: exact positive dyadic controls and
    # bounded non-dyadic mutation observations (the universal theorem is in text).
    seed_results=[]
    for seed,is_dyadic in ((F(1),True),(F(1,16),True),(F(1,16**5),True),
                           (F(3,16**4),True),(F(1,3),False),(F(1,7),False),(F(5,37),False)):
        matches=mismatches=0
        for B in range(4,64):
            n=state[B]['n']
            x=decompose(state[B]['r']+16**n*seed)
            y=decompose(state[B+1]['r']+16**(n+2)*seed)
            ds=y['z']-256*x['z']
            if ds==D[B]:matches+=1
            else:mismatches+=1
            if is_dyadic: assert ds==D[B]
            counts['seed_tail_current_comparisons']+=1
        if not is_dyadic: assert mismatches>0
        seed_results.append({'seed':str(seed),'dyadic':is_dyadic,'matches':matches,'mismatches':mismatches})
    # Source transport checked against a later exact rational leader R_L. Its
    # interval to completed beta is paid separately by the theorem's tau_L.
    transport=[]
    for B in (2,4,8,16,32,64,128,256):
        if B+1 not in state or B>max_shell: continue
        x=state[B]
        L=2*B+3
        leader=state[B+1]['r']
        approx=leader/F(16**(L-(B+1)))
        V=F(x['v'],16**B)
        err=circle_dist(V,approx)
        tail_L=F(15,(8*L+1)*(8*L+2))/16**(L-(B+1))
        bound=F(2,16**B)+F(15,(8*x['n']+1)*(8*x['n']+2))/16**B
        assert err+tail_L<=bound
        counts['rational_leader_transport_bounds']+=1
        transport.append({'B':B,'scaled_error_upper_numerator':(err+tail_L).numerator,
            'scaled_error_upper_denominator_bits':(err+tail_L).denominator.bit_length()})
    # Small exact all-pair Green transfer against an independently later leader.
    for B in (2,4,8,16):
        L=4*B+3
        leader=state[(L-1)//2]['r']
        vs=[F(state[j]['v'],16**j) for j in range(B,2*B)]
        ys=[frac(leader/F(16**(L-(j+1)))) for j in range(B,2*B)]
        JV=sum((b2(a-b) for a in vs for b in vs),F(0))/(B*B)
        JY=sum((b2(a-b) for a in ys for b in ys),F(0))/(B*B)
        tail=F(15,(8*L+1)*(8*L+2))
        error_ys=sum(tail/F(16**(L-(j+1))) for j in range(B,2*B))/B
        explicit=2*(2+F(15,25*26))*F(1,16**B)/(B*(1-F(1,16)))
        assert abs(JV-JY)+2*error_ys<=explicit
        counts['all_pair_green_transport']+=1
        counts['direct_bernoulli_pair_kernels']+=2*B*B
    # Finite current-block Green energy, with source-tail certification.
    for start,K in ((2,4),(4,8),(16,8)):
        for Llocal in (1,2,3):
            leaderB=start+K+Llocal+2
            leaderstate=state[leaderB]
            leaderN=leaderstate['n']
            leader=leaderstate['r']
            tauleader=F(15,(8*leaderN+1)*(8*leaderN+2))
            samples=[];decoded=[];errors=[]
            for k in range(start,start+K):
                nk=state[k]['n']
                xp=leader/F(16**(leaderN-nk))-state[k]['z']
                ep=tauleader/F(16**(leaderN-nk))
                samples.append(xp);errors.append(ep)
                decoded.append(sum((F(D[k+r],256**(r+1)) for r in range(Llocal)),F(0)))
            Jactualproxy=sum((b2(a-b) for a in samples for b in samples),F(0))/(K*K)
            Jdecoded=sum((b2(a-b) for a in decoded for b in decoded),F(0))/(K*K)
            bound=2*(2+F(15,25*26))/256**Llocal
            assert abs(Jactualproxy-Jdecoded)+2*sum(errors)/K<=bound
            counts['current_block_green_certificate']+=1
            counts['direct_bernoulli_pair_kernels']+=2*K*K
            for k in range(start,start+K-1):
                j=k-start
                xp,xq=samples[j],samples[j+1]
                m=xp.numerator//xp.denominator
                mq=xq.numerator//xq.denominator
                digit=(256*frac(xp)).numerator//(256*frac(xp)).denominator
                assert D[k]==digit+256*m-mq
                counts['finite_carry_coboundary']+=1
                if ((xp+errors[j]).numerator//(xp+errors[j]).denominator==m and
                    (xq+errors[j+1]).numerator//(xq+errors[j+1]).denominator==mq and
                    (256*(frac(xp)+errors[j])).numerator//(256*(frac(xp)+errors[j])).denominator==digit):
                    counts['certified_completed_carry_digits']+=1
                else:
                    counts['carry_digit_seam_abstentions']+=1
    # Source-blind coalescence countercontrol. D_j=1 yields a period-two limiting
    # real screen, despite precisely the same finite-forgetting law.
    alt0,alt1=0,7
    for B in range(1,65):
        if B>=2:
            assert alt0==alt1
            V=F(alt0,16**B)
            target=F(1 if B%2==0 else 16,255)
            assert circle_dist(V,target)==F(1,255*16**B)
            assert int(16*V) in (0,1)
            counts['biased_periodic_current_controls']+=1
        alt0=(256*alt0+1)%(16**(B+1))
        alt1=(256*alt1+1)%(16**(B+1))
    # Nonperiodic, nonnormal current control built independently from
    # Thue-Morse digits. Finite checks calibrate the explicit proof in the text.
    def tm(n): return n.bit_count()%2
    digits=[tm(n) for n in range(130)]
    prefixes=[0]
    for digit in digits: prefixes.append(16*prefixes[-1]+digit)
    for B in range(1,64):
        n=2*B+1
        current=16*digits[n]+digits[n+1]
        assert current in (0,1,16,17)
        assert prefixes[n+2]-256*prefixes[n]==current
        v=prefixes[n]%(16**B)
        nv=prefixes[n+2]%(16**(B+1))
        assert (256*v+current)%(16**(B+1))==nv
        counts['nonperiodic_biased_current_gluing']+=1
    for n in range(4096):
        vp=((n+1)&-(n+1)).bit_length()-1
        assert (tm(n+1)-tm(n))%2==(1+vp)%2
        counts['thue_morse_difference_identity']+=1
    assert counts['wrong_current_sign_detected']>0
    assert counts['wrong_clock_multiplier_detected']>0
    assert counts['wrong_primary_sign_detected']>0
    currents=[D[B] for B in range(1,max_shell+1)]
    return {
        'status':'VERIFIED_FINITE','python':platform.python_version(),
        'max_shell':max_shell,'arithmetic':'Python int and fractions.Fraction only',
        'scope':'Exact source, CRT, current and gluing identities; no normality or asymptotic decay inference.',
        'counts':dict(sorted(counts.items())),
        'current_min':min(currents),'current_max':max(currents),'seed_tail_controls':seed_results,
        'current_zeros':[B for B in D if D[B]==0],
        'first_32_currents':currents[:32],
        'current_tape_sha256':hashlib.sha256(json.dumps(currents,separators=(',',':')).encode()).hexdigest(),
        'initial_screen':{'B':1,'v':state[1]['v']},
        'gamma_3':[121643419,23546985],'gamma_9':[18463811939,27402594219],
        'mutations':'wrong current sign, wrong multiplier, wrong primary sign detected; initial residue errors correctly disappear',
        'limitations':['Full root regression suite is not run by this standalone probe.',
          'Positive finite density of nonzero current is not an asymptotic theorem.',
          'Fixed-period current control changes the authentic source current.',
          'Independent algorithmic checks do not constitute an external mathematical referee.']
    }

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--max-shell',type=int,default=512)
    p.add_argument('--output',default='gluing_receipt.json');a=p.parse_args()
    if a.max_shell<64: p.error('--max-shell must be at least 64 for fixed controls')
    result=run(a.max_shell)
    result['source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    Path(a.output).write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,indent=2,sort_keys=True))
