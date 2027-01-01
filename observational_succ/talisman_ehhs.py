"""Two-sided encoded arithmetic thermofield horizon (EHHS toy model).

All amplitudes are specified finite mathematical states. Root Schmidt data
are supplied by Fluxus; source Gamma generates the declared code pad.
No gravitational solution, physical temperature or measured quantum state.
"""
from collections import defaultdict,Counter
from fractions import Fraction as F
from itertools import product
from math import prod
from observational_succ.talisman_entanglement import nat_address,decode_address,zigzag,lag_one,silent_parameter
from observational_succ.talisman_perfect_bridge import (
    eisenstein_deck,affine_ports,phase_exponent,recover,entropy_one_tree)
from observational_succ.talisman_carry_coherence import temporal_spectrum,phase_prefix,chronological_pad
from observational_succ.talisman_horizon_reconstruction import bipolar_volume

LEAF=None
STAR=(None,None,None)

def distribution(p):
    p=tuple(map(F,p))
    if not p or any(x<=0 for x in p) or sum(p)!=1:raise ValueError("positive normalized Schmidt support")
    return p

def bridge(ell,region,coefficient=0):
    """Canonical TFD of the exact Fluxus spectrum, with explicit support.
    A nonzero ESX phase is supported only for chronological prefix cuts.
    """
    R=tuple(sorted(set(region)))
    if type(coefficient) is not int:raise ValueError("signed phase coefficient")
    if coefficient:
        if R!=tuple(range(len(R))):raise ValueError("phase spectrum paid only for prefix")
        S=phase_prefix(ell,len(R),coefficient)
        factors=None
    else:
        S=temporal_spectrum(ell,R)
        factors=tuple(z for c in S["coordinates"] for z in c["bit_factors"])
    p=distribution(S["weights"])
    k=1
    while 3**k<=len(p):k+=1
    d=eisenstein_deck(k)
    # Natural basis index is separate from source address and the quantum label.
    labels=[]
    for i,w in enumerate(p):
        s=divmod(i,d.moduli[1])
        bit=tuple((i>>j)&1 for j in range(len(factors)-1,-1,-1)) if factors is not None else None
        if bit is not None:
            assert prod((f[z] for f,z in zip(factors,bit)),start=F(1))==w
            path=[];j=0
            for coord,C in enumerate(S["coordinates"]):
                a=b=0
                for h in C["cuts"]:
                    a^=bit[j];b^=bit[j+1];j+=2
                    path.append((coord,h,(a,a+b)))
            sector=tuple(path)
        else:sector=S["sectors"][i][0]
        labels.append(dict(mark=nat_address((12,ell,sum(1<<j for j in R),zigzag(coefficient),i)),index=i,logical=s,innovation=bit,sector=sector,probability=w))
    return dict(chronological_level=ell,region=R,coefficient=coefficient,spectrum=S,weights=p,
                code_level=k,deck=d,basis=tuple(labels),factors=factors)

def modular_bit(p):
    """Exact transition strengths. beta=1 by definition of modular energy."""
    a,b=distribution(p)
    if a<b:raise ValueError("ordered innovation probabilities")
    eta2=4*a*b
    return dict(probabilities=(a,b),boltzmann_ratio=b/a,energy_gap_log_argument=a/b,
                two_sided_xx_squared=eta2,dephased_xx_squared=F(0),
                chsh_squared=4*(1+eta2),dephased_same_witness_squared=F(4)/(1+eta2),
                mirror_flip_squared=(b/a,a/b))

def mirror_matrix_element(p,i,j):
    """For O=|i><j| on left, M= sqrt(p_j/p_i) |j><i| on right.
    Return exact squared amplitude and matrix indices (positive root).
    """
    p=distribution(p)
    if not 0<=i<len(p) or not 0<=j<len(p):raise ValueError("support")
    return dict(row=j,column=i,squared_amplitude=p[j]/p[i])

def _walk(tree,path=()):
    if tree is None:
        yield path,False
        return
    if not isinstance(tree,tuple) or len(tree)!=3:raise ValueError("full rooted ternary code tree")
    yield path,True
    for i,c in enumerate(tree):yield from _walk(c,path+(i,))

def layout(left,right,context=0):
    """Node/leaf addresses include side and path; no unlabeled rewiring."""
    paths=tuple((side,path,internal) for side,t in enumerate((left,right)) for path,internal in _walk(t))
    return dict(nodes=tuple((s,p) for s,p,n in paths if n),
                boundary=tuple((s,p) for s,p,n in paths if not n),
                marks=tuple(nat_address((13,context,s,*p)) for s,p,n in paths if not n))

def _majority(tree,side,R,path=()):
    if tree is None:return int((side,path) in R),0,()
    child=tuple(_majority(c,side,R,path+(i,)) for i,c in enumerate(tree))
    m=sum(c[0] for c in child);flag=int(m>=2);cost=min(m,3-m)
    trace=tuple(r for c in child for r in c[2])+((side,path,flag,cost),)
    return flag,cost+sum(c[1] for c in child),trace

def cut(left,right,R,d,p,*,weights=False):
    """Exact all-Renyi spectrum, encoded nonmaximal bridge plus flat bonds.
    Spectrum represented by weight/multiplicity pairs without large arrays.
    """
    p=distribution(p)
    if type(d) is not int or d<3 or d%2==0 or len(p)>d:raise ValueError("odd code dimension admits support")
    B=layout(left,right)["boundary"];R=frozenset(R)
    if not R<=set(B):raise ValueError("unknown boundary leaf")
    l,n,L=_majority(left,0,R);r,m,M=_majority(right,1,R);k=n+m;f=d**k
    crossing=l!=r;spec=tuple((q/f,f) for q in p) if crossing else ((F(1,f),f),)
    assert sum(x*v for x,v in spec)==1
    ans=dict(region=tuple(sorted(R)),left_authorized=bool(l),right_authorized=bool(r),
             flat_bonds=k,bridge=crossing,rank=f*(len(p) if crossing else 1),
             spectrum=spec,purity=sum(x*x*v for x,v in spec),trace=L+M)
    if weights:ans["weights"]=tuple(x for x,n in spec for _ in range(n))
    return ans

def brute_purity(left,right,R,d,p):
    """Independently enumerate all vertex assignments, exact weighted cut."""
    p=distribution(p);P=sum(x*x for x in p);lay=layout(left,right);R=set(R);nodes=lay["nodes"];B=lay["boundary"]
    if not R<=set(B):raise ValueError("unknown boundary")
    vals=[]
    for v in product((0,1),repeat=len(nodes)):
        label=dict(zip(nodes,v));label.update((a,int(a in R)) for a in B)
        edges=sum(label[s,path]!=label[s,path[:-1]] for s,path in (*nodes,*B) if path)
        cross=label[(0,())]!=label[(1,())]
        vals.append(F(1,d**edges)*(P if cross else 1))
    return max(vals)

def encoded_rows(left,right,code_level,p,*,signed_phase=True,source_pad=None,context=0):
    """Exact support of the constructed pure boundary state. Recurrences
    retain every logical port and pad mark; probability is squared amplitude.
    The named source pad is phase-corrected before the explicit ESX gate.
    """
    d=eisenstein_deck(code_level);p=distribution(p);lay=layout(left,right,context)
    if len(p)>d.size:raise ValueError("logical support exceeds physical group")
    elems=d.elements();nodes=lay["nodes"];B=lay["boundary"]
    marks=None
    if source_pad is not None:
        if source_pad["level"]!=code_level:raise ValueError("mismatched source pad")
        source_rows=source_pad["rows"]
        marks={r["pad"]:r for r in source_rows}
        if (set(marks)!=set(elems) or len(source_rows)!=d.size or
            any(r["probability"]!=F(1,d.size) or decode_address(r["mark"])!=(9,0,code_level,r["character"])
                or source_pad["total"].phase(r["character"])!=r["phase"] for r in source_rows)):
            raise ValueError("incomplete or altered native pad")
    rows={}
    for i,w in enumerate(p):
        s=divmod(i,d.moduli[1])
        for j,pads in enumerate(product(elems,repeat=len(nodes))):
            bank=dict(zip(nodes,pads));ports={};local=[];e=0
            def visit(tree,side,path,x):
                nonlocal e
                if tree is None:ports[side,path]=x;return
                t=bank[side,path];c=(1 if side==0 else -1)*(1+sum(path)) if signed_phase else 0
                a=affine_ports(d,x,t);z=phase_exponent(d,x,t,c)
                e+=z;sp=marks[t] if marks is not None else None
                local.append((side,path,x,t,c,z,sp["phase"] if sp else None,
                              (-sp["phase"])%1 if sp else None,sp["mark"] if sp else None))
                for k,ch in enumerate(tree):visit(ch,side,path+(k,),a[k+1])
            visit(left,0,(),s);visit(right,1,(),s)
            row=tuple(ports[a] for a in B)
            assert row not in rows
            rows[row]=dict(mark=nat_address((14,context,code_level,int(signed_phase),i,j)),logical_index=i,
                           probability=w/d.size**len(nodes),phase=e%d.moduli[0],local=tuple(local))
    assert sum(v["probability"] for v in rows.values())==1
    return rows

def direct_weighted_blocks(rows,indices,root):
    """Independent pure amplitude matrix certificate. Every support block
    must be a full rectangle with rank-one magnitude AND phase minors.
    Its weight is its exact Schmidt eigenvalue. No floating eigenvalues.
    """
    I=set(indices);n=len(next(iter(rows)))
    if not I<=set(range(n)):raise ValueError("invalid cut")
    left=defaultdict(dict);right=defaultdict(set)
    for r,v in rows.items():
        a=tuple(x for j,x in enumerate(r) if j in I);b=tuple(x for j,x in enumerate(r) if j not in I)
        left[a][b]=(v["probability"],v["phase"]);right[b].add(a)
    unseen=set(left);weights=[]
    while unseen:
        a0=unseen.pop();B=set(left[a0]);b0=next(iter(B));A=set().union(*(right[b] for b in B))
        assert all(set(left[a])==B for a in A) and all(right[b]==A for b in B)
        w00,e00=left[a0][b0];w=F(0)
        for a in A:
            wa,ea=left[a][b0]
            for b in B:
                x,e=left[a][b];wb,eb=left[a0][b]
                assert x*w00==wa*wb and (e+e00-ea-eb)%root==0
                w+=x
        unseen.difference_update(A);weights.append(w)
    assert sum(weights)==1
    return tuple(sorted(weights))

def inverse_geometry(boundary,purities,d):
    """Complete exact purity function recovers a strictly nonflat bridge
    with 1/d<P<1 and the unlabeled internal four-valent topology.
    """
    B=frozenset(boundary);allsets={frozenset(a for a,v in zip(boundary,z) if v) for z in product((0,1),repeat=len(B))}
    if set(purities)!=allsets or purities[frozenset()]!=1 or purities[B]!=1:
        raise ValueError("complete pure-state bipartitions required")
    if any(not 0<p<=1 or purities[B-R]!=p for R,p in purities.items()):raise ValueError("invalid pure spectra")
    proper={R:p for R,p in purities.items() if R and R!=B};P=max(proper.values())
    central=tuple(R for R,p in proper.items() if p==P)
    if not F(1,d)<P<1 or len(central)!=2 or central[0]!=B-central[1]:
        raise ValueError("bridge not uniquely distinguished")
    # Reject inconsistent purity tape, not merely compatible split list.
    for p in purities.values():
        ok=False
        for k in range(len(B)+1):
            if p in (F(1,d**k),P/d**k):ok=True;break
        if not ok:raise ValueError("outside weighted spectrum family")
    splits=tuple(R for R,p in proper.items() if p in (P,F(1,d)))
    anchor=min(B);U,parents=entropy_one_tree(tuple(B),splits,anchor)
    central_clade=B-central[0] if anchor in central[0] else central[0]
    children=defaultdict(list)
    for C,A in parents.items():children[A].append(C)
    def edge_weight(C):return P if C==central_clade else F(1,d)
    def predict(R):
        def rec(C):
            if len(C)==1:return tuple(F(int((next(iter(C)) in R)==bool(s))) for s in (0,1))
            vals=[(Z,rec(Z)) for Z in children[C]]
            return tuple(prod((max(x*(edge_weight(Z) if j!=s else 1) for j,x in enumerate(row)) for Z,row in vals),start=F(1)) for s in (0,1))
        v=rec(U);t=int(anchor in R)
        return max(x*(edge_weight(U) if j!=t else 1) for j,x in enumerate(v))
    if any(predict(R)!=w for R,w in purities.items()):raise ValueError("split tree does not realize full purity tape")
    return dict(bridge_purity=P,central=tuple(sorted(tuple(sorted(R)) for R in central)),
                rooted=U,parents=parents,edge_splits=len(splits)//2)

def radiation(left,right,order,d,p):
    """Unitary output routing schedule only: 'radiation' comprises released
    left leaves. No assumption of black-hole dynamics or random emission.
    """
    B=layout(left,right)["boundary"];L={x for x in B if x[0]==0}
    R={x for x in B if x[0]==1};order=tuple(order)
    if set(order)!=L or len(order)!=len(L):raise ValueError("complete left release order")
    seen=set();rows=[]
    for i in range(len(order)+1):
        g=cut(left,right,seen,d,p);both=cut(left,right,seen|R,d,p)
        outside=cut(left,right,R,d,p)
        # I_alpha is not claimed to be a general quantum Renyi MI; here
        # von Neumann MI follows the exact entropy coefficient cancellation.
        assert g["flat_bonds"]+outside["flat_bonds"]==both["flat_bonds"]
        factor=int(g["bridge"])+int(outside["bridge"])-int(both["bridge"])
        assert factor==2*int(g["left_authorized"])
        rows.append(dict(released=i,region=g["region"],authorized=g["left_authorized"],
                         bridge_entropy_coefficient=factor,flat_bonds=g["flat_bonds"],
                         purity=g["purity"],rank=g["rank"]))
        if i<len(order):seen.add(order[i])
    return tuple(rows)

def rank_budget(initial_rank,quantum_moves,fresh_factor_dimensions):
    """Necessary capacity inequality for local isometries/branchwise local
    operations and moved quantum subsystems. Distinct output factors must
    be independently certified; a mark alone cannot certify factorization.
    """
    moves=tuple(quantum_moves);factors=tuple(fresh_factor_dimensions)
    if type(initial_rank) is not int or initial_rank<1 or any(type(d) is not int or d<1 for d in moves):
        raise ValueError("positive dimensions")
    if len({a for a,d in factors})!=len(factors) or any(type(d) is not int or d<1 for a,d in factors):
        raise ValueError("duplicate or invalid output factor address")
    cap=initial_rank*prod(moves);need=prod(d for a,d in factors)
    return dict(rank_upper=cap,required_rank=need,necessary_condition=need<=cap,
                factorization="must be independently authenticated")

def native_recharge(x,N,cap=4):
    """Actual PP signed correction capacities, not fresh EPR certificates."""
    T=lag_one(x,N);out=[]
    for e in T["edges"]:
        if not e[-1]:continue
        V=bipolar_volume(e[-1],cap,2*cap)
        out.append(dict(mark=nat_address((15,x,e[0])),raw_edge=e,volume=V,
                        fresh_factor=False,uncensored_inert=4**V["inert_contrast"]))
    assert sum(z["volume"]["inert_contrast"] for z in out)==T["recharge"]
    return dict(tape=T,rows=tuple(out),freshness="unverified")


def decode_basis(tree,side,values,deck,path=(),*,signed_phase=True):
    """Authorized recursive decoder on basis labels; explicit inverse phases
    and erased-mask records. Does not measure an unknown logical state.
    """
    if tree is None:
        k=(side,path)
        return (deck.canonical(values[k]),()) if k in values else (None,())
    children=tuple(decode_basis(ch,side,values,deck,path+(j,),signed_phase=signed_phase) for j,ch in enumerate(tree))
    available=[j for j,(z,r) in enumerate(children) if z is not None]
    journal=tuple(a for z,r in children for a in r)
    if len(available)<2:return None,journal
    i,j=available[:2];c=(1 if side==0 else -1)*(1+sum(path)) if signed_phase else 0
    s,z,inv=recover(deck,i+1,j+1,children[i][0],children[j][0],c)
    erased=3-i-j
    if len(available)==3:assert z==children[erased][0]
    return s,journal+((side,path,(i,j),erased,z,inv),)
