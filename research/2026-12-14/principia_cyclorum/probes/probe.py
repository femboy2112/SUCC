"""Exact finite audits of 31, offset cycle moduli and pair phase factors."""
from collections import Counter, defaultdict
from fractions import Fraction
from math import comb, gcd, log2, cos, pi, log
from pathlib import Path
import csv, json

ROOT=Path(__file__).resolve().parent
C=Counter()
def v(x,p):
    assert x
    a=0
    while x%p==0:a+=1;x//=p
    return a
def factor(x):
    f={};p=2
    while p*p<=x:
        if x%p==0:
            a=v(x,p);f[p]=a;x//=p**a
        p+=1
    if x>1:f[x]=1
    return '*'.join(str(p)+(f'^{a}' if a>1 else '') for p,a in f.items()) or '1'
def path(x,shortcut):
    a=[x]
    while a[-1]!=1:
        y=a[-1]
        a.append((3*y+1)//2 if y%2 and shortcut else 3*y+1 if y%2 else y//2)
    return a
def offset(w,n):
    c=k=0
    for j in range(n):
        if w>>j&1:c=3*c+(1<<j);k+=1
    return k,c
def shortcut_rational(x):
    assert x.denominator%2
    return (3*x+1)/2 if x.numerator%2 else x/2
def primitive(w,n):
    return not any(n%d==0 and w==sum((w&((1<<d)-1))<<(i*d) for i in range(n//d)) for d in range(1,n))
def writecsv(name,rows):
    with (ROOT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader();w.writerows(rows)
def study(x=31):
    out={}
    for short in (False,True):
        a=path(x,short);k=e=c=0;h=0;rows=[]
        for i,y in enumerate(a):
            assert 2**e*y==3**k*x+c
            assert (sum(v(y,p)*log2(p) for p in (2,3)))>=0
            C['path_affine']+=1
            rows.append(dict(step=i,value=y,binary=format(y,'b'),factors=factor(y),v2=v(y,2),v3=v(y,3),
                 odd_count=k,division_count=e,offset=c,log2_slope=k*log2(3)-e,
                 log2_defect=h,log2_real_ratio=log2(y/x)))
            assert abs(log2(y/x)-(k*log2(3)-e+h))<1e-10;C['path_log_numeric']+=1
            if i+1<len(a):
                if y%2:
                    c=3*c+2**e;k+=1;h+=log2(1+1/(3*y))
                    if short:e+=1
                else:e+=1
        label='shortcut' if short else 'raw'
        writecsv('path31_'+label+'.csv',rows)
        out[label]={'path':a,'steps':len(a)-1,'peak':max(a),'peak_step':a.index(max(a)),
            'first_descent':next((i,z) for i,z in enumerate(a) if z<x),'odd_count':k,'division_count':e}
        if short:
            blocks=[];i=0
            while i<len(a)-1:
                assert a[i]%2
                m=v(a[i]+1,2);u=(a[i]+1)//2**m
                z=3**m*u-1;b=v(z,2);j=i+m+b
                assert a[i+m]==z and a[j]==z//2**b
                for t in range(m+1):
                    assert a[i+t]==3**t*2**(m-t)*u-1;C['odd_run_formula']+=1
                assert (2**b*a[j]+1)%(3**m)==0;C['ternary_block_pin']+=1
                if j<len(a)-1:
                    mnext=v(a[j]+1,2)
                    assert v(3**m*u+2**b-1,2)==b+mnext
                    C['next_run_resonance']+=1
                blocks.append(dict(start_step=i,end_step=j,start=a[i],odd_run=m,odd_unit=u,crest=z,even_run=b,end=a[j],
                    log2_slope=m*log2(3)-m-b,log2_defect=log2((z+1-1)/(a[i]*2**b))-(m*log2(3)-m-b)))
                i=j
            writecsv('path31_blocks.csv',blocks)
            out['blocks']=blocks
            out['join_27']=path(27,True).index(31)
            out['peak_ledger']=rows[a.index(max(a))]
            out['first_descent_ledger']=rows[out[label]['first_descent'][0]]
            out['terminal_ledger']=rows[-1]
            out['first_contracting_prefix']=next((r['step'],r['odd_count'],r['value']) for r in rows[1:] if 2**r['division_count']>3**r['odd_count'])
    return out
res=study()
# Iterative pyramid through depth 20, exact enumeration at each contracting node.
# Each element stores raw chronological parity integer, offset and weight.
row=[(0,0,0)]
central={};cycles=[];cyc_by_node=[];critical_histograms=[]
for n in range(1,21):
    h=1<<(n-1)
    row=[(w,c,k) for w,c,k in row]+[(w|h,3*c+h,k+1) for w,c,k in row]
    M=2**n
    powers=[3**k for k in range(n+1)]
    inv=[pow(a,-1,M) for a in powers]
    node_counts=Counter();center_fail=[];node_cycles=Counter();crit=max(i for i in range(n+1) if powers[i]<M);crit_D=M-powers[crit];crit_hist=Counter()
    for w,c,k in row:
        node_counts[k]+=1
        D=M-powers[k]
        if k==crit and crit>0:crit_hist[c%crit_D]+=1
        if n%2==0 and k==n//2:
            r=(-c*inv[k])%M or M
            if D*r<=c:center_fail.append(r)
            C['central_gate']+=1
        if D>0 and k:
            C['positive_cycle_modulus']+=1
            if c%D==0:
                x=c//D
                y=Fraction(x);s=0
                for j in range(n):
                    assert y.denominator==1 and y.numerator%2==(w>>j&1)
                    y=shortcut_rational(y)
                assert y==x;C['integer_cycle_replay']+=1
                cycles.append(dict(n=n,k=k,seed=x,word=''.join(str(w>>j&1) for j in range(n))))
                node_cycles[k]+=1
            if n<=14:
                b=w&1;rw=(w>>1)|(b<<(n-1));kr,cr=offset(rw,n)
                assert kr==k and 2*cr==3**b*c+b*D
                assert gcd(cr,D)==gcd(c,D);C['rotation_and_denominator']+=2
                x=Fraction(c,D)
                assert shortcut_rational(x)==Fraction(cr,D);C['rational_cycle_rotation']+=1
        if n<=11 and k:
            # repetition formula, valid also for expanding words
            w2=w|(w<<n);k2,c2=offset(w2,2*n)
            assert k2==2*k and c2==c*(M+powers[k]);C['repetition']+=1
    assert all(node_counts[k]==comb(n,k) for k in range(n+1));C['pascal_rows']+=n+1
    if n%2==0:
        central[str(n)]={'routes':comb(n,n//2),'failure_seeds':sorted(center_fail),
                         'max_threshold':str(Fraction(2**(n//2)*(3**(n//2)-2**(n//2)),M-3**(n//2)))}
    if crit>0:
        N=comb(n,crit);q=crit_D
        assert sum(crit_hist.values())==N
        tv=Fraction(sum(abs(z*q-N) for z in crit_hist.values())+(q-len(crit_hist))*N,2*N*q)
        critical_histograms.append({'n':n,'k':crit,'D':q,'D_factors':factor(q),'routes':N,'support':len(crit_hist),'zero_count':crit_hist[0],'TV':str(tv)})
        C['critical_histogram']+=1
    cyc_by_node.extend({'n':n,'k':k,'count':v0} for k,v0 in sorted(node_cycles.items()))
assert all(c['seed'] in (1,2) for c in cycles)
C['cycle_through_20_control']+=1
# Independent finite pair-split distributions: fixed adjacent pair weights.
# The words' mod-q histograms must equal the sum of independent two-choice convolutions.
for n in range(1,12):
    for q in (5,7,11,25,35,49):
        groups=defaultdict(Counter)
        for w in range(2**n):
            kw,c=offset(w,n)
            weights=tuple(((w>>(2*j))&3).bit_count() for j in range(n//2))
            tail=(w>>(n-1))&1 if n%2 else 0
            groups[(weights,tail)][c%q]+=1
        for (weights,tail),hist in groups.items():
            k=sum(weights)+tail;a=0;const=0;choices=[]
            for j,b in enumerate(weights):
                if b==1:
                    d=2**(2*j)*3**(k-a-1)
                    const+=d;choices.append(d)
                elif b==2:
                    const+=2**(2*j)*3**(k-a-1)+2**(2*j+1)*3**(k-a-2)
                a+=b
            if tail:const+=2**(n-1)
            dist=Counter({const%q:1})
            for d in choices:
                z=Counter()
                for t,num in dist.items():z[t]+=num;z[(t+d)%q]+=num
                dist=z
            assert dist==hist;C['pair_convolution']+=1
# For the deterministic white-point block lemma, test ALL frequencies on
# maximal-density patterns up to the declared sizes, independent of probability.
# No asymptotic modulus claim is based on this test.
for q in range(5,150):
    if gcd(q,6)>1:continue
    for d in (1,2):
        r=1
        while 3**(r-1)<q:r+=1
        eps=Fraction(1,2*(3**(4*d)+2**(4*d)))
        # Mix at the first or last index of each subblock; intervening nonmixed
        # pairs alternate weights 0 and 2, checking variable exponents.
        for layout in (0,1,2):
            loc=[j*d+(d-1 if layout==1 or (layout==2 and j%2) else 0) for j in range(r)]
            weights=[1 if j in loc else 2*(j%2) for j in range(r*d)]
            a=0;coeff=[];k=sum(weights)
            for j,b in enumerate(weights):
                if j in loc:coeff.append(pow(2,2*j,q)*pow(3,k-a-1,q)%q)
                a+=b
            for h in range(1,q):
                assert any(Fraction(min(h*d0%q,q-h*d0%q),q)>eps for d0 in coeff)
                C['white_block_finite']+=1
# Record finite near-critical cardinality/modulus ratios; no floating sign decisions.
near=[]
for n in range(2,81):
    k=max(i for i in range(n+1) if 3**i<2**n)
    if not k:continue
    D=2**n-3**k
    if n in (8,19,27,35,46,54,65,73,80) or comb(n,k)>D:
        near.append({'n':n,'k':k,'D':D,'routes':comb(n,k),'ratio':float(Fraction(comb(n,k),D))})
print(json.dumps({'checks':dict(C),'total_exact_invocations':sum(v0 for key,v0 in C.items() if key!='path_log_numeric'),
    'numeric_log_checks':C['path_log_numeric'],'path31':res,'central_nodes':central,'positive_cycle_nodes':cyc_by_node,
    'positive_cycle_routes':cycles,'near_critical':near,'critical_histograms':critical_histograms},indent=2,sort_keys=True))
