from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from activation import *

def run():
    rail_checks=0
    for x in range(1,256,2):
        p,j=rail_primitive(x)
        if j:continue
        for J in (1,3,6):
            partial=sum((atom_weight((rail_lift(x,i)-1)//2) for i in range(J)),Q())
            assert partial+rail_tail(x,J)==rail_mass(x)
            rail_checks+=1
    rows=[];paths=0;inverse_checks=0;aliases=0
    for L in range(6):
        lo,hi=endpoints(L);X=2*hi+1;size=2**L
        for n in range(9):
            rooted,mass,deckrows=shell_row(L,n)
            raw=[literal(2*k+1,n)[1][-1] for k in range(lo,hi+1)]
            assert rooted==sum(y==1 for y in raw)
            assert mass==sum((Q(1,3**depth(y,n)) for y in raw),Q())
            w=inverse_roots(X,n)
            assert {x for x in w if x>=2*lo+1}=={2*k+1 for k,y in zip(range(lo,hi+1),raw) if y==1}
            for x,word in w.items():assert literal(x,n)[0]==word and literal(x,n)[1][-1]==1
            paths+=len(deckrows);inverse_checks+=1
            rows.append(dict(shell=L,n=n,rooted=rooted,count=size,soft_mass=str(mass)))
    frontier=[]
    for l in range(7):
        lo,hi=endpoints(l)
        for h in range(1,13):
            hit,leaves=extraction_shell(l,h)
            expected=sum(first_extract(2*k+1,h)[0] for k in range(lo,hi+1))
            assert hit==expected
            frontier.append(dict(shell=l,level=h,extracted=hit,leaves=len(leaves)))
    # Verify moving aperture and global low-phase mass estimate on finite subsets.
    for n in range(21):
        for L in range(5):
            m=moving_depth(n,L)
            low=Q(0)
            for k in range(2**(L+1)-1):
                y=literal(2*k+1,n)[1][-1]
                d=depth(y,n)
                if m<=n:
                    assert (d<=n-m)==(y==1)
                    aliases+=1
                if y!=1 and d<=n//3:low+=atom_weight(k)
            assert low<=alias_bound(n,n//3)
    f,g,marks=weight_receipt(4,12)
    assert sum((shell_weight(l) for l in range(5)),Q())==1-tail(4)
    counts=[2**3-shell_row(3,n)[0] for n in (*range(9),64)]
    assert counts[-1]==0
    epoch,m,turns=paid_counts(counts,3)
    # An off-window source cannot be dropped merely because a predecessor cap is X.
    assert 7 in inverse_roots(7,5)
    # Delays 4^l in a synthetic fully-rooted ensemble give infinite first moment.
    assert sum((shell_weight(l)*4**l for l in range(10)),Q())==Q(15,2)
    alias=masked_family(first_birth(3,1),((3,1),),{0:0,1:3})
    assert all(turn==(Q(0),) for _,turn in alias.rows)
    rawmarks=[]
    for x,w,states in marks:
        a=Signal.word(w);rawmarks.append(dict(source=x,word=w,states=states,P=a.P,H=a.H,C=a.C,B=a.B,D=a.D))
    return dict(status="PASS: finite shell proofs and controls; universal discharge open",
                rail_mass_checks=rail_checks,shell_paths_checked=paths,inverse_shell_checks=inverse_checks,
                moving_aperture_checks=aliases,shell_rows=rows,extraction_frontier=frontier,
                gamma_weighted=[str(x) for x in f],ground_weighted=[str(x) for x in g],
                marked_source_count=len(marks),marked_sources=rawmarks,
                sample_census_cylinders=shell_row(3,4)[2],sample_extraction_cylinders=extraction_shell(3,4)[1],paid_counts=dict(epoch=epoch,depth=m,rows=turns))
if __name__=="__main__":print(json.dumps(run(),indent=2))
