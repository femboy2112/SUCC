"""Exact finite checks; the general coverage proof is in README.md."""
import itertools
import json
from pathlib import Path
import sys
from math import comb
from fractions import Fraction as Q
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
from rigidity import *
from observational_succ.ascensio_observers import masked_family

def literal_step(x):
    a=0
    y=3*x+1
    while y%2==0:
        y//=2
        a+=1
    return a,y

def literal_connected(m,pairs):
    """Alternate implementation: iterative component propagation."""
    reached={0}
    pairs=tuple(pairs)
    while True:
        before=len(reached)
        for i,j in pairs:
            if i in reached or j in reached:
                reached.update((i,j))
        if len(reached)==before:
            return reached

def fail(fn):
    try:
        fn()
    except ValueError:
        return
    raise AssertionError("negative control accepted")

def run():
    one,two,D,G,comm,trans=affine_generators()
    assert one.affine(3)==5 and one.affine(7)==11
    assert two.affine(1)==1 and two.affine(9)==7
    action=one
    for a in range(1,15):
        assert action==Affine23.word((a,))
        action=action.then(D)
    words=0
    for n in range(4):
        for w in itertools.product((1,2,3,6),repeat=n):
            x,y,states,A=word_occurrence(w)
            P,H=2**A.V,3**A.n
            for t in (1,3):
                xx,yy,ss,AA=word_occurrence(w,t)
                assert AA==A and xx-x==2*P*t and yy-y==2*H*t
                V=0
                for i in range(n+1):
                    assert ss[i]-states[i]==2**(A.V-V+1)*3**i*t
                    if i<n:
                        assert literal_step(ss[i])==(w[i],ss[i+1])
                        V+=w[i]
            words+=1
    moduli=tuple(range(1,161))+(189,243,256,343,385,625,1001)
    counts=0
    max_lift=0
    for m in moduli:
        edges=phase_edges(m,200)
        tree=quotient_tree(m,edges)
        assert len(tree)==m
        assert len(literal_connected(m,(e.pair(m) for e in edges)))==m
        for e in edges:
            assert literal_step(e.x)==(e.a,e.y)
            assert min(idx(e.x),idx(e.y))>=200
            max_lift=max(max_lift,e.x,e.y)
        counts+=len(edges)
    # Remove hub edges: the cospans alone do not always cover the projected graph.
    assert len(quotient_tree(19,phase_edges(19)[:38]))==16
    # Even an apparently continuous quotient path is not an actual path.
    e=Edge.at(3)
    late=Edge.at(5).lift(7,idx(5)+1)
    assert e.y!=late.x and idx(e.y)%7==idx(late.x)%7
    p=MarkedPath(diagonal(e.x,"alias",0),(e.a,))
    q=MarkedPath(diagonal(late.x,"alias",0),(late.a,))
    fail(lambda:p.then(q))
    # Polynomial windows, including z-nilpotents, repeated unit roots and
    # irreducible factors. All arithmetic over exact finite fields.
    windows=[]
    for g in [(-2,1,0,1),(-1,1,-1,1),(0,0,-2,1,0,1),
              (0,0,-1,3,-3,1),(-1,0,0,1)]:
        for p in (2,3,5,7):
            m,floor,edges=finite_polynomial_edges(g,p)
            rank=polynomial_rank(g,p,edges)
            assert rank==len(g)-2
            # Separate dense multiplication-by-z recurrence, test exponentiation.
            d=len(g)-1
            v=[1]+[0]*(d-1)
            for k in range(150):
                assert tuple(v)==monomial_mod(k,g,p)
                c=v[-1]
                v=[(-c*g[0])%p]+[(v[i-1]-c*g[i])%p for i in range(1,d)]
            windows.append({"g":list(g),"p":p,"order":m,"floor":floor,"rank":rank})
    integral=[]
    for n,d,L in [(0,6,100),(3,4,0),(6,6,0),(0,8,1000),(4,6,500)]:
        es=phase_edges(32,L)+phase_edges(27,L)+phase_edges(25,L)+tuple(e for k in range(n) for e in sibling_pair(k,max(n,L)))
        ind=lattice_index((e.jet(n,d) for e in es),n+d)
        assert ind==1
        integral.append({"low_coefficients":n,"taylor_orders":d,"tail_floor":L,"index":ind})
    # Alternating jet evaluation at z=0 uses binomial, not ordinary derivative,
    # coefficients. Test exact sign and the path interval factorization.
    for e in phase_edges(21,0):
        i,j=idx(e.x),idx(e.y)
        v=tuple(comb(i,k)-comb(j,k) for k in range(1,max(i,j)+1))
        assert sum((-1)**k*c for k,c in enumerate((0,)+v))==int(i==0)-int(j==0)
        if i!=j:
            assert sum((1 if i>j else -1) for _ in range(min(i,j),max(i,j)))==i-j
    # Uniformly short coefficient-window witnesses with unwrapped tail defect.
    count_short=0
    for k in (1,2,8,117):
        for N in (1,7,30,100,10000):
            chain=coefficient_witness(k,N)
            assert len(chain)<=4
            got={i:c for i,c in boundary_coefficients(chain).items() if i<N}
            expected={0:-1,**({k:1} if k<N else {})}
            assert got==expected
            assert all(literal_step(e.x)==(e.a,e.y) for _,e in chain)
            count_short+=1
    # Non-Collatz two-component control: every fixed finite cyclic window
    # can be spanned within a high consecutive monochromatic block.
    assert block_map(0)==0 and block_map(32)==32
    assert block_component(0)!=block_component(32)
    for k in range(1,4096):
        assert block_component(k)==block_component(block_map(k))
    for m in (3,8,19,49,125):
        high=2**((m+1).bit_length()+6)
        pairs=tuple((k%m,block_map(k)%m) for k in range(high+1,high+m+1))
        assert len(literal_connected(m,pairs))==m
    epoch=native_receipt(phase_edges(21,5)[:10])
    fail(lambda: masked_family(epoch-1,((3,2),(7,1)),{"seed":3}))
    return {"status":"PASS: exact finite checks; no universal Collatz termination asserted",
            "word_cylinders":words,"short_coefficient_witnesses":count_short,"moduli":len(moduli),"residue_vertices":sum(moduli),
            "actual_edge_witnesses":counts,"max_lift":max_lift,
            "polynomial_windows":windows,"integral_joint_lattices":integral,
            "talisman_epoch":epoch,
            "hostile_controls":["hub-edge ablation leaves 16/19 vertices",
              "projected path cannot be sewn at its unequal integer lifts",
              "two-component block graph has full finite cyclic windows",
              "native unwrapped target and premature admission rejected"]}

if __name__=="__main__":
    print(json.dumps(run(),indent=2))
