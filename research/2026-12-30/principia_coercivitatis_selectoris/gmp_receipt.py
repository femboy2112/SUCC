"""Reduce exact GMP carry packets to certified rank intervals. For a complete
expanded tape pipe native_full directly to a file; no checkpoint is discarded
from the SHA-256. Each S record losslessly reconstructs the state.
"""
import hashlib,json,sys
from fractions import Fraction as F
from observational_succ.talisman_selector_coercivity import *
from observational_succ.talisman_chronological import epoch
from observational_succ.duck_bbp import source_tail_budget

rows={}
for m in (14,15,16):
    B,L,K=epoch(m);M=256
    rows[B]=dict(B=B,L=L,M=M,h=2,p=[],w=[],lo=F(0),hi=F(0),pairs=0,
                 worst=F(0),seams=0,ties=0,ranks=hashlib.sha256())
digest=hashlib.sha256();n=0;checkpoints=[]
for data in sys.stdin.buffer:
    digest.update(data);s=data.decode().split()
    if s[0]=="C":
        checkpoints.append(int(s[1]))
        # Actual checkpoint arithmetic verified directly in C++.
        continue
    assert s[0]=="S" and int(s[1])==n+1;n+=1
    if len(s)==6:continue
    assert len(s)==9
    v,w,seam=map(int,s[6:]);assert 0<=v<2**48 and 0<=w<256 and seam==0
    B=1<<(n.bit_length()-1);r=rows[B];L=r["L"];M=r["M"];h=r["h"]
    r["p"].append(v);r["w"].append(w);r["seams"]+=seam
    if len(r["p"])==L:
        lo,hi,marks=interval_score(r["p"],M);r["lo"]+=lo;r["hi"]+=hi
        r["worst"]=max(r["worst"],hi);r["ties"]+=L-len(set(r["p"]))
        r["ranks"].update((repr((n-L+1,r["p"],marks))+"\n").encode())
        w=r["w"];pairs=2*sum(w[i]==w[j] for i in range(L) for j in range(i+h+1,L))
        assert F(M*pairs,L*L)<=charge_bound(hi,L,M)
        r["pairs"]+=pairs;r["p"]=[];r["w"]=[]
assert n==131086 and checkpoints==[0]+list(range(8192,131073,8192))+[131086]
out=[]
for B,r in rows.items():
    L=r["L"];M=r["M"];q,eta=parameters(L,M)
    lo,hi=r["lo"]*L/B,r["hi"]*L/B
    f=tail_factor(L,M,four_pole_tail_drift(B,L))
    out.append(dict(B=B,L=L,M=M,H=r["h"],q=q,eta=str(eta),score_interval=[str(lo),str(hi)],
        bound=str(charge_bound(hi,L,M)),ordered_long=r["pairs"],charge=str(F(M*r["pairs"],B*L)),
        signed_current_upper=str(charge_bound(hi,L,M)-F((L-3)*(L-2),L*L)),
        tail_factor=str(f),completed_interval=[str(lo/f),str(hi*f)],seams=r["seams"],
        worst_cell_upper=str(r["worst"]),tied_precision_floors=r["ties"],rank_digest=r["ranks"].hexdigest()))
print(json.dumps(dict(rows=out,source_digest=digest.hexdigest(),end=n,checkpoints=checkpoints),indent=2))
