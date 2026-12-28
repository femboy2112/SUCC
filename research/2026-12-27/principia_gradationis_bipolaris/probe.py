"""Exact finite controls; deliberately distinguishes ternary grade from history."""
from pathlib import Path
import sys,json,itertools
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from gradation import *
def literal(x):
    n=3*x+1;a=0
    while n%2==0:n//=2;a+=1
    return a,n
def conv_ref(values,w,alpha,rho,grade):
    # Independent coefficient recurrence and direct sum of segment valuations.
    c=[Q(1)]
    for k in range(1,len(values)):c.append(c[-1]*Q(rho)*(Q(alpha)+k-1)/k)
    return tuple(sum((c[i-j]*values[j] for j in range(i+1)
                      if sum(w[j:i])%2==grade),Q()) for i in range(len(values)))
def run():
    checks=dict(edge=0,chart=0,composition=0,metric=0,trivial_child=0,
                gamma=0,graded_product=0,terminal=0,minimal=0,prescribed=0,valence=0)
    for x in range(1,4000,2):
        a,y=literal(x)
        assert actual_step(x)==(a,y) and chi(y)==sign(a)
        assert literal(4*x+1)==(a+2,y);checks["edge"]+=1
    seeds=(1,3,5,7,9,13,21,53,85,113,213)
    for s,t in itertools.product(seeds,repeat=2):
        for j in range(6):
            row=chart_receipt(s,t,j);checks["chart"]+=1
            for u in (1,3,85):
                assert chart(t,u,row["z"])==chart(s,u,row["x"])
                assert row["phase"]*chart_receipt(t,u,j)["phase"]==chart_receipt(s,u,j)["phase"]
                checks["composition"]+=1
            if s!=t:
                d=row["x"]-row["z"]
                assert v(d,3)==v(s-t,3) and v(d,2)==v(s-t,2)+2*j
                checks["metric"]+=1
    for k,j in itertools.product(range(12),range(10)):
        x=trivial_child(k,j);y=point(1,k)
        if x is None:assert y%3==0
        else:assert literal(x)==(a0(y)+2*j,y)
        checks["trivial_child"]+=1
    # actual sources with diverse grades and signed carry, including zero-length cut.
    histories=[gamma_receipt(x,20) for x in (1,3,7,9,15,19,27,31,41,53,85,113,213,853)]
    for r in histories:
        w=r["w"];m=len(w)+1;vals=tuple(Q((-1)**i*(i+2),i+1) for i in range(m))
        for alpha,beta,rho in itertools.product((Q(-1),Q(1),Q(3,2)),(Q(1,2),Q(1)),(Q(1),Q(3),Q(-2,3))):
            E,O=gamma_sectors(vals,w,alpha,rho)
            assert (E,O)==(conv_ref(vals,w,alpha,rho,0),conv_ref(vals,w,alpha,rho,1))
            EE,OE=gamma_sectors(E,w,beta,rho);EO,OO=gamma_sectors(O,w,beta,rho)
            assert gamma_sectors(vals,w,alpha+beta,rho)==(add(EE,OO),add(OE,EO))
            checks["gamma"]+=2;checks["graded_product"]+=1
        for i in range(m):
            l=Signal.word(w[:i]);s=Signal.word(w[i:]);assert l.then(s)==Signal.word(w)
            assert phases(w[:i])[-1]*phases(w[i:])[-1]==phases(w)[-1]
    # Every terminal cylinder at a fixed word: all residues in depth n.
    for n in range(1,5):
        for w in itertools.product((1,2,3,4),repeat=n):
            r,H=terminal_cylinder(w)
            for z in range(H):
                y=z+H*(100+(z%2==0)) # adjust to odd below
                if y%2==0:y+=H
                try:states=decode_terminal(w,y)
                except ValueError:assert z!=r
                else:
                    assert z==r and tuple(literal(x) for x in states[:-1])==tuple(zip(w,states[1:]))
                checks["terminal"]+=1
    # Minimal alphabet injects into ternary cylinders, direct exhaustive decoder.
    minimal_counts=[]
    for n in range(1,9):
        words={terminal_cylinder(w)[0]:w for w in itertools.product((1,2),repeat=n)}
        assert len(words)==2**n
        for r in range(3**n):
            try:w=canonical_decode(r,n)
            except ValueError:assert r not in words
            else:assert w==words[r]
            checks["minimal"]+=1
        minimal_counts.append(dict(n=n,count=len(words),space=3**n))
    # Any grade tape can occur ending at a fixed compatible terminal.
    marks=[]
    for y in (1,5,7,11,85,341):
        for n in range(1,7):
            for g in itertools.product((0,1),repeat=n-1):
                row=prescribe_grades(y,g+(int(chi(y)==-1),))
                assert all(x>1 for x in row["states"][:-1])
                checks["prescribed"]+=1
                if n==4 and y in (1,5):marks.append(row)
    # Exact weighted character masses; independently split the first 3 terms.
    valences=[]
    for y in range(1,1000,2):
        if y%3==0:continue
        m=valence_weights(y)
        # Independent geometric cycle using literal valuation.
        q={c:Q() for c in (0,1,-1)}
        for j in range(3):
            x=point(y,j);a,_=literal(x)
            q[chi(x)]+=Q(1,2**a)
        q={c:z/sum(q.values()) for c,z in q.items()}
        assert m==q and abs(m[1]-m[-1])<=Q(5,7) and m[0]>=Q(1,21)
        checks["valence"]+=1
        if y in (1,7,13):valences.append(dict(y=y,weights={str(c):str(z) for c,z in m.items()}))
    assert len({str(valence_weights(y)) for y in (1,7,13)})==3
    # Paid native Talisman read: masked points, same-y aliases distinct raw carry.
    tape=[]
    for y in (1,5,85):
        for j in range(18):
            x=point(y,j);a,z=actual_step(x)
            tape.append((y,j,x,a,point(y,j),chi(z)))
    epoch,turns=paid_ternary([row[2] for row in tape]+[row[0] for row in tape],2)
    for k,(y,j,x,a,_,c) in enumerate(tape):
        assert index(y,int(Q(turns[k][2])*9),2)==j%9
        assert chi(int(Q(turns[len(tape)+k][2])*9))==c==sign(a)
    assert turns[0][2]==turns[9][2] and tape[0][2]!=tape[9][2]
    # same terminal and same length, opposite total grade; actual integer histories.
    rivals=[gamma_receipt(x,2) for x in (3,113)]
    assert rivals[0]["states"][-1]==rivals[1]["states"][-1]==1
    assert rivals[0]["phases"][-1]!=rivals[1]["phases"][-1]
    # on binary clock coordinate, ordinary even/odd shift is the special case
    vals=(1,2,3,4,5,6);w=(1,)*5
    E,O=gamma_sectors(vals,w,1,3)
    assert E==conv_ref(vals,w,1,3,0) and O==conv_ref(vals,w,1,3,1)
    assert O[2]!=0 # odd sector nonzero; products need not vanish
    # rank-two odd operator squared nonzero, not supercommutative.
    q=(1,0,0);w=(1,1)
    _,o=gamma_sectors(q,w,1,1);_,oo=gamma_sectors(o,w,1,1)
    assert oo==(0,0,1)
    return dict(status="PASS: graded Gamma and ternary character transport",checks=checks,
                histories=histories,minimal_counts=minimal_counts,grade_samples=marks,
                epoch=epoch,paid_turns=turns,tape=tape,rivals=rivals,valences=valences,
                intertwiners=[chart_receipt(s,t,3) for s,t in ((1,3),(1,85),(3,85),(1,113),(3,113))])
if __name__=="__main__":print(json.dumps(run(),separators=(",",":")))
