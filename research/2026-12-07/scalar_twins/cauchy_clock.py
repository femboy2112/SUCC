"""Exact checks of the projective BBP clock, jet ranks, and replay horizon."""
from fractions import Fraction as Q
from itertools import combinations, permutations
import json
from math import comb, prod


LANES = (1, 4, 5, 6)
WEIGHTS = (4, -2, -1, -1)
NODES = tuple(7-j for j in LANES)


def clock(n):
    return Q(1, 8*n+7)


def lane(tau, d):
    return 1/(1-d*tau)


def moment(k, center=7):
    return sum(c*(center-j)**k for j,c in zip(LANES, WEIGHTS))


def det(rows):
    n=len(rows)
    total=0
    for ordering in permutations(range(n)):
        inversions=sum(i>j for i,j in combinations(ordering,2))
        total+=(-1)**inversions*prod(rows[k][j] for k,j in enumerate(ordering))
    return total


def alternant(taus, ds):
    num=prod(v-u for u,v in combinations(taus,2))*prod(v-u for u,v in combinations(ds,2))
    return num/prod(1-u*v for u in taus for v in ds)


def rectangle(table,a,b,j,k):
    return table[a][j]*table[b][k]/(table[a][k]*table[b][j])


def check_gauge():
    clocks=(0,1,4,31,129)
    coords=tuple(8*n for n in clocks)
    taus=tuple(clock(n) for n in clocks)
    original=[[Q(c,x+j) for j,c in zip(LANES,WEIGHTS)] for x in coords]
    twin=[[lane(tau,d) for d in NODES] for tau in taus]
    assert all(original[i][j]==taus[i]*twin[i][j]*WEIGHTS[j]
               for i in range(len(clocks)) for j in range(4))
    checks=0
    for a,b in combinations(range(len(clocks)),2):
        for j,k in combinations(range(4),2):
            ratio=rectangle(twin,a,b,j,k)
            assert ratio==rectangle(original,a,b,j,k) and ratio>1
            checks+=1
    # The local gauge is fixed from a single row and column.
    rows=[original[i][0]/twin[i][0] for i in range(len(clocks))]
    cols=[original[0][j]/(rows[0]*twin[0][j]) for j in range(4)]
    assert all(rows[i]*cols[j]*twin[i][j]==original[i][j]
               for i in range(len(clocks)) for j in range(4))
    mutated=[row.copy() for row in twin]
    mutated[2][2]+=Q(1,11)
    assert rectangle(mutated,0,2,0,2)!=rectangle(original,0,2,0,2)
    return checks


def check_jets():
    moments=[moment(i) for i in range(4)]
    for d,w in zip(NODES,WEIGHTS):
        poly=[1]
        for other in NODES:
            if other!=d:
                poly=[a-other*b for a,b in zip([0]+poly,poly+[0])]
        assert sum(a*b for a,b in zip(poly,moments))==w*prod(d-e for e in NODES if e!=d)
    for k in range(40):
        assert moment(k+4)==12*moment(k+3)-47*moment(k+2)+72*moment(k+1)-36*moment(k)
    zeros={}
    for center in (7,8):
        zeros[center]={}
        for p in (37,43,73):
            zeros[center][p]=[k for k in range(p-1) if moment(k,center)%p==0]
    assert zeros=={7:{37:[0],43:[0,15],73:[0,36]},
                   8:{37:[0,8,31],43:[0,18,23,25,30],73:[0]}}
    for k in range(505):
        assert moment(k,8)==sum(comb(k,i)*moment(i,7) for i in range(k+1))
        assert all(moment(k,7)%p==0 for p in (37,43,73))==(k%252==0)
        assert all(moment(k,a)%p==0 for a in (7,8) for p in (37,43,73))==(k%504==0)
    return moments,zeros


def check_ranks():
    checks=0
    for n in (8,315,2048,4096):
        for times in [list(range(n,n+4)),[n,2*n,3*n,4*n]]:
            taus=list(map(clock,times))
            for size in range(1,5):
                for group in combinations(taus,size):
                    for cols in combinations(NODES,size):
                        actual=det([[lane(t,d) for d in cols] for t in group])
                        assert actual==alternant(group,cols) and actual!=0
                        checks+=1
            for depth in range(7):
                matrix=[[sum((t*d)**k for k in range(depth+1)) for d in NODES] for t in taus]
                size=min(depth+1,4)
                assert det([r[:size] for r in matrix[:size]])!=0
                if size<4:
                    assert det(matrix)==0
    for nearby in (True,False):
        exponent=2 if nearby else 1
        for size in range(1,5):
            def volume(n):
                times=range(n,n+4) if nearby else (n,2*n,3*n,4*n)
                return max(abs(alternant(taus,cols)) for taus in combinations(map(clock,times),size)
                           for cols in combinations(NODES,size))
            predicted=Q(1,2**(exponent*size*(size-1)//2))
            ratio=volume(4096)/volume(2048)
            assert Q(97,100)<ratio/predicted<Q(103,100)
    return checks


def check_horizons():
    cases=[]
    for start in (17,96,257,4096):
        for depth in (3,4,9):
            tau=clock(start)
            scale=tau*(6*tau)**(depth+1)
            true_state,twin_state,elapsed=Q(0),Q(0),0
            while true_state-twin_state<Q(1,64):
                n=start+elapsed
                real=sum(Q(w,8*n+j) for w,j in zip(WEIGHTS,LANES))
                t=clock(n)
                jet=t*sum(moment(k)*t**k for k in range(depth+1))
                assert real>jet
                true_state,twin_state=16*true_state+real,16*twin_state+jet
                elapsed+=1
                error=true_state-twin_state
                assert Q(5,2)*16**(elapsed-1)*scale<=error
                assert error<=Q(16,15)*16**(elapsed-1)*4*scale/(1-6*tau)
            assert Q(1,64)<=error<Q(1,2)
            circle=(true_state%1-twin_state%1)%1
            assert min(circle,1-circle)==error
            cases.append(dict(start=start,degree=depth,first_visible_after=elapsed))
    return cases


if __name__=="__main__":
    weights,modular=check_jets()
    print(json.dumps(dict(rectangles=check_gauge(),minors=check_ranks(),moments=weights,
                          modular_zero_slots=modular,first_visible=check_horizons()),indent=2))
