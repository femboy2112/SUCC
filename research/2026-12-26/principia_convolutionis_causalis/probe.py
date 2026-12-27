"""Deterministic integer/rational receipt; no universal inference from scan."""
from pathlib import Path
import sys,json
from fractions import Fraction as F
from itertools import product
from math import comb
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
import convolution as c
from observational_succ.duck_bbp import forcing

def run():
    out={}; counts={}
    words=[w for n in range(1,7) for w in product(range(1,5),repeat=n)]
    for w in words:
        n,A,C,P,X=c.mark(w)
        assert c.explicit(w)==C and c.decode(n,A,C)==w
        lo,hi=c.extremes(n,A);assert lo<=C<=hi
        x,dx,y,dy=c.lattice(w)
        assert c.itinerary(x,n)[0]==w and c.itinerary(x+dx,n)[1][-1]==y+dy
        assert c.margin(w,x)==c.margin_convolution(w,x)==2**A*(x-y)
        for j in range(n+1):
            assert c.glue(w[:j],w[j:])==c.lattice(w)
            counts['split_gluing']=counts.get('split_gluing',0)+1
    counts['words']=len(words)
    selected=[(1,1,2),(2,3,1),(1,)*9,(4,)*6,(3,1,5,2,1),()]
    for w in selected:
        X,p,f=c.endpoints(w)
        assert c.order(1,3,p)==X==c.order(1,F(1,3),f,False)
        for s,q in product([F(1,2),F(1),F(3),F(7,3)],[F(1,2),F(1,3),F(1,16)]):
            a,b,d=c.cut_defect(w,s,q)
            assert a==c.mark(w)[2] and b-a==d and (d>0)==bool(w)
            assert c.order(-s,3,c.order(s,3,X))==X
            counts['gamma_cuts']=counts.get('gamma_cuts',0)+1
    for j,R,D,K,lanes in c.talisman_rows(96):
        assert sum(lanes)==15*forcing(j)
        for w in selected:
            for h in [F(1,K),F(-3,7),F(5,24),F(1,2),F(1,D),F(2,29)]:
                expected=c.turn(c.apply(w,R),h)
                assert expected==c.pullback_turn(w,R,h)
                for a in range(len(w)+1):
                    assert expected==c.turn(c.apply(w[a:],c.apply(w[:a],R)),h)
                    counts['character_cut_checks']=counts.get('character_cut_checks',0)+1
            x=c.cylinder(w)[0];m=c.margin(w,x);r=c.masked_report(R,m,D)
            assert r==F(m,D)%1
            counts['masked_reports']=counts.get('masked_reports',0)+1
            if D>2*abs(m):
                assert c.signed_decode(int(r*D),D,abs(m))==m
                counts['signed_decodes']=counts.get('signed_decodes',0)+1
    out['selected_examples']={}
    for x in [3,7,15,23,25,27,29,31,53,97,871,6171,837799]:
        n=0;y=x;w=[];A=0
        while y>=x and n<300:
            y,a=c.step(y);w.append(a);n+=1;A+=a
        out['selected_examples'][x]={'n':n,'end':y,'A':A,'margin':str(c.margin(w,x))}
    # Scan first coefficient crossing, distinct from arbitrary crossing counterexample.
    found=bad=unseen=maxn=0
    for x in range(3,300000,2):
        y=x;p=q=1;w=[]
        for n in range(1,301):
            y,a=c.step(y);p*=2**a;q*=3;w.append(a)
            if p>q:
                found+=1;maxn=max(maxn,n);bad+=y>=x
                break
        else:unseen+=1
    out['first_coefficient_crossing_scan']={'odd_seeds':149999,'limit_steps':300,'found':found,'not_descent':bad,'unseen':unseen,'max_n':maxn}
    w,xs=c.itinerary(165,17)
    assert 2**sum(w)>3**17 and xs[-1]==167
    out['slope_only_counterexample']={'x':165,'w':w,'trajectory':xs,'A':sum(w),'C':c.mark(w)[2],'margin':c.margin(w,165)}
    for n in range(4,201,4):
        assert c.low_sum_mass(n,7*n//4)<=F(823543,884736)**(n//4)
        x=2**(n+1)-1;w,xs=c.itinerary(x,n)
        assert w==(1,)*n and min(xs)==x
    out['gamma_tail_checks']=50
    out['cut_example']=[str(v) for v in c.cut_defect((1,1,2),1,F(1,16))]
    out['counts']=counts
    return out
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
