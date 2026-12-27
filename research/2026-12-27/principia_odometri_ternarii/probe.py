from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from odometer import *

def literal(x):
    t=3*x+1;a=0
    while t%2==0:t//=2;a+=1
    return a,t

def run():
    address_checks=phase_checks=metric_checks=clock_checks=weight_checks=seam_checks=0
    for x in range(1,2000,2):
        y,j=address(x);assert literal(x)==(a0(y)+2*j,y)
        assert point(y,j)==x;address_checks+=1
    for y in (1,5,7,11,13,17,19):
        for m in range(1,5):
            L=3**m;r=[residue(y,j,m) for j in range(L)]
            assert sorted(r)==list(range(L))
            for j,z in enumerate(r):
                assert index(y,z,m)==j
                assert index(y,z,m-1)==j%(L//3)
                assert residue(y,j+L,m+1)==(residue(y,j,m+1)+L)%(3*L)
                phase_checks+=1
            for j,k in ((0,1),(0,L),(2,L+2),(1,L-1)):
                assert v(point(y,j)-point(y,k),3)==v(j-k,3);metric_checks+=1
        for m in range(4):
            total=Q(0)
            for j in range(3**m):
                s=shell(y,m,j);total+=Q(s["weight"])
                assert rail_count(y,m,j,100000)==sum(1 for h in range(100) if h%3**m==j and point(y,h)<=100000)
                if m:
                    par=shell(y,m-1,j%3**(m-1))
                    assert s["x"]%par["L"]==par["residue"]
                weight_checks+=1
            assert total==Q(1,2**a0(y))*Q(4,3)
        for X in (1,3,17,1000,1000000):
            n,m=aperture(y,X)
            assert n==sum(point(y,j)<=X for j in range(100))
            assert len({residue(y,j,m) for j in range(n)})==n
            if m:assert len({residue(y,j,m-1) for j in range(n)})<n
    for y in (1,5,7,11,13,17):
        for j in range(8):
            r=rail_clock(y,j)
            assert r["x"]==point(y,j)
            x=r["x"];w=[]
            while x!=1:
                a,x=literal(x);w.append(a)
            assert tuple(w)==r["word"];clock_checks+=1
            assert translate(1,y,j)==point(y,j)
            for z in (1,5,7):assert translate(y,z,j)==point(z,j)
    table=[]
    for j in range(10):
        R,S=rail_clock(1,j),rail_clock(5,j)
        assert S["x"]==Q(5*R["x"]+1,2)
        assert S["clock"]==dict(H=2,M=2,V=2*j+5,G=0,D=2*j+1)
        if j:assert R["clock"]==dict(H=1,M=1,V=2*j+2,G=0,D=2*j)
        table.append(dict(j=j,R=R,S=S))
    # All admissible output units witnessed when binary valuation unresolved.
    seam_examples=[]
    for b in range(1,6):
        for r in range(1,2**b,2):
            for m in range(1,4):
                for t in range(3**(m-1)):
                    outputs=seam(r,b,t,m)
                    for z in outputs:
                        row=seam_witness(r,b,t,m,z);seam_checks+=1
                        if b==3 and r==5 and m==2 and t==1:seam_examples.append(row)
    ng=[];charges=[]
    for y,N in ((5,27),(1,7),(7,53),(5,3413)):
        g=newton_gamma(y,N,4);ng.append(g)
        for row in g["rows"]:charges.extend((row["q"],row["J"]))
    # Actual signed negative Newton digit, no exponent underflow.
    for jj in range(3,6):
        s=lift(5,3,0,jj,True)
        if s["d"]==-1:negative=s;break
    else:raise AssertionError("negative witness absent")
    # Canonical congruence can keep refining a nonmember; valuation and real gate differ.
    fixed=[dict(m=m,j=index(5,7,m),x=point(5,index(5,7,m))) for m in range(5)]
    assert all(r["x"]!=7 for r in fixed) and fixed[-1]["j"]>fixed[0]["j"]
    epoch,turns=paid_ternary(charges+[0,9],2);assert turns[-1][2]==turns[-2][2]=="0"
    pe,point_turns=paid_ternary([point(5,j) for j in range(18)],2)
    assert pe==epoch
    for j,x,turn in point_turns:assert index(5,int(Q(turn)*9),2)==j%9
    assert point_turns[0][2]==point_turns[9][2]
    gamma_rows=[rail_gamma(y,5,L) for y in (1,5,7) for L in (1,3,9)]
    nest=[]
    for x in range(1,200,2):nest.append(nesting(x))
    assert nesting(17)["merge"]==5 and nesting(9)["merge"]==11
    trees=[];tree_checks=0
    for B in range(11):
        tree=inverse_budget(B);brute=set()
        for x in range(1,2**B+1,2):
            y=x;V=0
            while y!=1 and V<=B:
                a,y=literal(y);V+=a
            if y==1 and V<=B:brute.add(x)
            tree_checks+=1
        assert set(tree)==brute
        trees.append(dict(B=B,count=len(tree),leaf_count=sum(x%3==0 for x in tree)))
    return dict(status="PASS: exact ternary odometer and native rail intertwining",
                address_checks=address_checks,phase_checks=phase_checks,metric_checks=metric_checks,
                clock_checks=clock_checks,weight_checks=weight_checks,seam_checks=seam_checks,
                table=table,negative=negative,nonmember=fixed,paid_epoch=epoch,turns=turns,point_turns=point_turns,
                newton=ng,gamma_rails=gamma_rows,seam_examples=seam_examples,
                nesting=[nesting(x) for x in (7,11,17,9)],nesting_checks=len(nest),tree_checks=tree_checks,trees=trees,
                triple_shells=[shell(5,2,j) for j in range(9)])
if __name__=="__main__":print(json.dumps(run(),separators=(",",":")))
