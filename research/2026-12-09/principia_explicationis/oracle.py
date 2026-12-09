"""Independent literal-pole recurrence oracle for neutral folds and remembered bit."""
from fractions import Fraction
from collections import defaultdict
import json

def v2(a):
    if not a:
        return float('inf')
    return (abs(a)&-abs(a)).bit_length()-1

def forcing(n,sign):
    if sign==1:
        return Fraction(60,8*n-7)-Fraction(30,8*n-4)-Fraction(15,8*n-3)-Fraction(15,8*n-2)
    return -Fraction(60,8*n-6)-Fraction(30,8*n-5)-Fraction(30,8*n-4)+Fraction(15,2*(8*n-1))

def modq(x,m):
    return x.numerator*pow(x.denominator,-1,m)%m

counts={'positive_source_transitions':0,'fold_cells':0,'fold_members':0,'chiral_checks':0,'past_bit_cells':0,'past_bit_members':0,'past_bit_cross_branch':0}
# The literal forward zero-seed recurrence at enough precision; no stationary-window evaluator.
k=19; M=1<<k; D=[0]; H=[0]; p=q=0
for n in range(1,2048):
    p=(16*p+modq(forcing(n,1),M))%M
    q=(16*q+modq(forcing(n,-1),M))%M
    D.append((p+q)%M); H.append(((p-q)%M)//2)
    counts['positive_source_transitions']+=1
rows=[]; example=None
for r in range(1,5):
    for s in (3,5,7):
        m=2+2*r+s; ell=m-3-r; T=ell+1
        fibers=defaultdict(list)
        for x in range(1<<r,1<<T,1<<(r+1)):
            fibers[D[x]%(1<<m)].append(x)
            counts['fold_members']+=1
        for d,xs in fibers.items():
            assert len(xs)==4
            bits=defaultdict(list)
            for x in xs: bits[(H[x]>> (r+1))&1].append(x)
            assert set(bits)=={0,1}
            for ys in bits.values():
                assert len(ys)==2 and len({x%(1<<ell) for x in ys})==1
                counts['chiral_checks']+=1
            counts['fold_cells']+=1
            if r>=2:
                for a in range(1,r):
                    lag=1<<a; t=r+a+4
                    past=defaultdict(list)
                    for x in xs: past[(D[x-lag]>>t)&1].append(x)
                    assert set(past)=={0,1}
                    assert sorted(sorted(ys) for ys in past.values())==sorted(sorted(ys) for ys in bits.values())
                    for u in bits[0]:
                        for v in bits[1]:
                            assert v2((D[u-lag]-D[v-lag])%M)==t
                            counts['past_bit_cross_branch']+=1
                    counts['past_bit_cells']+=1
                    counts['past_bit_members']+=len(xs)
                    if r==4 and s==7 and a==1 and 16 in xs:
                        example={'current_neutral_bits':m,'current_neutral_value':d,'possible_clock_residues': sorted({x%(1<<ell) for x in xs}),'clock_modulus':1<<ell,'remembered_lag':lag,'past_bit_index_zero_based':t,'past_bits_by_clock':{str(ys[0]%(1<<ell)):bit for bit,ys in past.items()}}
        rows.append({'r':r,'m':m,'ell':ell,'T':T,'fibers':len(fibers)})
assert example
print(json.dumps({'counts':counts,'rows':rows,'example':example,'scope':'Exact literal rational poles reduced in a forward recurrence; finite modular replay only.'},indent=2,sort_keys=True))
