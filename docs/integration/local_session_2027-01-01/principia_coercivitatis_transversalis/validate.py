#!/usr/bin/env python3
"""Independent receipt/tape replay, without running probe.py or source()."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
import sys,gzip,json
sys.set_int_max_str_digits(0)
P=Path(__file__).resolve().parent
r=json.loads((P/'receipt.json').read_text())
with gzip.open(P/'carry_tape.json.gz','rt') as f:t=json.load(f)
assert len(t['records'])==r['carry_tape_rows']
groups=defaultdict(list)
for row in t['records']:groups[row[0]].append(row)
num=0
for b,e in r['epochs'].items():
    B=int(b);M=e['M'];L=e['L'];H=e['H']
    start=e['checkpoints'][str(B-1)];end=e['checkpoints'][str(2*B-1)]
    qc,qd,eps=[int(start[k]) for k in ('qc','qd','seam')]
    for expected,(_,n,ic,id_,en,icorr) in enumerate(groups[B],B):
        assert n==expected and B<=n<2*B
        assert en in (0,1) and icorr==id_+en-16*eps
        Q_old=qc+qd+eps
        qc=16*qc+ic;qd=16*qd+id_;eps=en
        assert qc+qd+eps==16*Q_old+ic+icorr
        num+=1
    assert (qc,qd,eps)==tuple(int(end[k]) for k in ('qc','qd','seam'))
    for ck in e['checkpoints'].values():
        C,D,U=map(F,(ck['C'],ck['Dlane'],ck['U']))
        den,an,qc,qd,Q,R,eps=map(int,(ck['conductor'],ck['numerator'],ck['qc'],ck['qd'],ck['Q'],ck['R'],ck['seam']))
        assert den%2 and C+D==U==F(an,den)
        assert qc==M*C//1 and qd==M*D//1 and Q==M*U//1==qc+qd+eps
        assert 0<=R<den and R==M*an-den*Q
    st=e['stats'];A={int(k):v for k,v in st['transverse_pair_diffs'].items()}
    assert sum(A.values())==st['total_pairs'] and A.get(0,0)==st['kernel_zero']
    last=None
    for v in st['levels']:
        K=v['K'];F_r=F(v['charge']);G=F(v['full_charge']);E=F(v['debt'])
        assert G-F_r==E and F_r==F(2*M*K*sum(x for k,x in A.items() if k%K==0),B*L)
        assert F_r<=F(v['bound']) and G>=F(st['levels'][0]['charge'])
        assert E<=F(M*K*(2*H+1),L)
        if last is not None:assert G-last==F(v['haar_increment'])>=0
        last=G
    for p,o,u in e['bank']:
        for a in e['cross_stage_resonant_witnesses']:
            if a[0]!=p:continue
            _,l,i,j,sa,sb,ca,cb=a
            assert l==o and i<2*u+1<=j and j-i==o and sa==sb and ca==0 and cb!=0
        assert e['rank_cross_paid'].get(str(p),0)<=L*L//4
assert num==r['carry_tape_rows']
print('Independent stored tape/receipt replay passed:',num,'signed transitions,',len(groups),'epochs')
