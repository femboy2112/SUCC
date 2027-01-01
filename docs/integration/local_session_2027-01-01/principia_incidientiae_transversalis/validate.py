#!/usr/bin/env python3
"""Independent stored-receipt/tape replay and causal renewal probe."""
import json,gzip,sys
from fractions import Fraction as F
from collections import defaultdict,Counter
from pathlib import Path
from math import lcm
sys.set_int_max_str_digits(0)
P=Path(__file__).resolve().parent

def literal(n):
    den=[8*n-7+i for i in range(8)]
    S=[4,0,0,-2,-1,-1,0,0];A=[0,-2,0,-1,0,F(-1,2),0,F(-1,4)]
    return tuple(sum(F(v,d) for v,d in zip(coefs,den)) for coefs in (S,A))

def replay(r,t):
    tape=defaultdict(list)
    for row in t['rows']:tape[row[0]].append(row)
    total=0;saved={}
    for b,e in r['epochs'].items():
        B=int(b);D=int(e['D']);Q=int(e['P']);M=e['M']
        S=A=0
        for n in range(1,B+1):
            f,g=literal(n);df=D*f;dg=D*g;assert df.denominator==dg.denominator==1
            S=16*S+int(df);A=16*A+int(dg)
        x=(S,A);assert x==tuple(map(int,e['checkpoints']['actual'][b]))
        orig=x;alt=tuple(map(int,e['checkpoints']['lock'][b]))
        old=int(e['old']);o=list(map(int,e['offset_numerators']))
        assert tuple(y-x for x,y in zip(orig,alt))==tuple(D//old*j for j in o)
        assert all((y-x)%Q==0 for x,y in zip(orig,alt))
        def w(z):
            S,A=z;s=M*S//D;c=M*A//D;d=M*(S-A)//D;return(s,c,d,s-c-d)
        def vec(z):return z[0],z[1],z[0]+4*z[1]
        birth={n:-D//p for p,o,n in e['bank']}
        paths={'actual':{B:orig},'lock':{B:alt}}
        for n,row in enumerate(tape[B],B+1):
            assert row[:2]==[B,n];g=birth.get(n,0)
            f=tuple(int(D*v) for v in literal(n))
            af=(f[0],f[1],f[0]+4*f[1]);impulse=(0,g,4*g)
            for j,model in enumerate(('actual','lock')):
                z=paths[model][n-1];v=tuple(16*x+y for x,y in zip(z,f));paths[model][n]=v
                for k,(a,c) in enumerate(zip(vec(z),vec(v))):
                    qa,ra=divmod(a,Q);qc,rc=divmod(c,Q)
                    kap,rem=divmod(16*ra+impulse[k],Q)
                    assert (af[k]-impulse[k])%Q==0
                    assert row[2+k]==kap and rem==rc and qc==16*qa+(af[k]-impulse[k])//Q+kap
                oldw=w(z);neww=w(v)
                assert row[5+4*j:9+4*j]==[*(neww[i]-16*oldw[i] for i in range(3)),neww[3]]
            total+=1
        for model in ('actual','lock'):
            assert paths[model][2*B-1]==tuple(map(int,e['checkpoints'][model][str(2*B-1)]))
            a=e[model];assert a['mixed_pairs']==a['mixed_lines']==a['exact_mixed_vectors']
            assert a['mixed_pairs']<=a['direction_capacity_sum']
            assert F(a['Grect'])-F(a['debt'])==F(a['Frect'])
            G=[F(x['G']) for x in e['haar'][model]];assert G==sorted(G)
        if B in (256,512):saved[B]=paths
    assert total==r['carry_rows']==len(t['rows'])
    print('independent source/carry replay passed',total,'rows')
    return saved

def tail_enclose(B,terms):
    G=16**terms;scale=G;lo=[0,0]
    for n in range(B+1,B+terms+1):
        scale//=16
        for i,f in enumerate(literal(n)):
            assert abs(f)<1
            lo[i]+=scale*f.numerator//f.denominator
    return G,[v-1 for v in lo],[v+terms+1 for v in lo]

def norm_bound(lo,hi,den):
    q1=(2*lo+den)//(2*den);q2=(2*hi+den)//(2*den)
    if q1!=q2:
        assert hi-lo<den//8
        return den//2-(hi-lo)-1,(den+1)//2
    a=lo-q1*den;b=hi-q1*den
    return (0 if a<=0<=b else min(abs(a),abs(b))),max(abs(a),abs(b))

def renewal(B,e,paths):
    D=int(e['D']);L=e['L'];M=e['M'];H=e['H'];K=32
    G,lo,hi=tail_enclose(B,e['tail_terms']+20);den=D*G
    w=(F(1,M)+F(16*L,(8*B+1)*(8*B+2)*(8*B+3)),F(1,K)+F(2*L,(8*B+2)*(8*B+3)))
    assert max(w)<F(1,17) and M*w[0]<2 and K*w[1]<2
    result={}
    for model,path in paths.items():
        box=[((path[B][i]%D)*G+lo[i]*D,(path[B][i]%D)*G+hi[i]*D) for i in range(2)]
        thresholds=[tuple(v/16**j for v in w) for j in (0,1,2,3)]
        counts=[0]*4;runs=raw=0;maxrun=0;hit_tests=0
        thintails=[0]*3;uppers=[]
        for start in range(B,2*B,L):
            for lag in range(H+1,L):
                lengths=[];run=0
                for a in range(start,start+L-lag):
                    b=a+lag;fac=16**(b-B)-16**(a-B)
                    nb=[norm_bound(fac*lo,fac*hi,den) for lo,hi in box]
                    hit=[]
                    for j,(ts,ta) in enumerate(thresholds):
                        yes=all(F(z[1],den)<=v for z,v in zip(nb,(ts,ta)))
                        no=any(F(z[0],den)>v for z,v in zip(nb,(ts,ta)))
                        assert yes or no,('unresolved cylinder',B,model,a,b,j)
                        hit.append(yes);counts[j]+=yes
                    hit_tests+=1
                    s,t=path[a];v,u=path[b]
                    match=(M*(s%D)//D==M*(v%D)//D and K*(t%D)//D==K*(u%D)//D)
                    raw+=match
                    assert not match or hit[0]
                    if hit[0]: run+=1
                    elif run:lengths.append(run);run=0
                if run:lengths.append(run)
                runs+=len(lengths);maxrun=max(maxrun,max(lengths,default=0))
                for j in (1,2,3):thintails[j-1]+=sum(max(0,t-j) for t in lengths)
        for j in (1,2,3):
            assert thintails[j-1]<=counts[j] and raw<=counts[0]<=j*runs+counts[j]
            # upper square census at refined aperture; overlapping interval bins only increase bound
            full=0;ambig=0
            for start in range(B,2*B,L):
                N=Counter()
                for n in range(start,start+L):
                    fac=16**(n-B);tags=[]
                    for (l,h),a in zip(box,(M*16**j,K*16**j)):
                        l=fac*l*a//den;h=fac*h*a//den
                        assert h-l<=1
                        tags.append([v%a for v in range(l,h+1)])
                    ambig+=int(any(len(t)>1 for t in tags))
                    for s in tags[0]:
                        for t in tags[1]:N[s,t]+=1
                full+=sum(v*v for v in N.values())
            assert 2*counts[j]<=25*full
            uppers.append(dict(j=j,full_square_upper=full,ambiguous_bins=ambig))
        result[model]=dict(K=K,raw=raw,proximity_counts=counts,runs=runs,maxrun=maxrun,thin_run_tails=thintails,upper_scores=uppers,hit_tests=hit_tests)
        print('renewal',B,model,'raw',raw,'hits',counts,'runs',runs,'maxrun',maxrun)
    return result

if __name__=='__main__':
    r=json.loads((P/'receipt.json').read_text())
    with gzip.open(P/'carry_tape.json.gz','rt') as f:t=json.load(f)
    paths=replay(r,t)
    checks={str(B):renewal(B,r['epochs'][str(B)],path) for B,path in paths.items()}
    (P/'renewal_receipt.json').write_text(json.dumps(checks,indent=1))
