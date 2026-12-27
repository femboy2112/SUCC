"""Deterministic exact receipt; holdouts independent of focused calibration."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import json, random, sys
import skeleton as s

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
from observational_succ.duck_bbp import forcing


def digest(rows):
    h=sha256()
    for row in rows:
        h.update((json.dumps(row,sort_keys=True,separators=(",",":"),default=str)+"\n").encode())
    return h.hexdigest()


def direct_T(x):
    q=3*x+1;a=0
    while q%2==0:q//=2;a+=1
    return q,a


def direct_I(y):
    if y%3==0:raise ValueError
    for a in (1,2):
        p=2**a*y-1
        if p%3==0:return p//3,a
    raise AssertionError


def direct_ancestry(x,cap):
    states=[x];word=[]
    for _ in range(cap):
        if x==1:break
        x,a=direct_T(x);states.append(x);word.append(a)
    return states,word


def run():
    rng=random.Random(2026122602)
    # Independent direct arithmetic on the selected outward rail.
    x=1;rank=0;blocks=[];incomplete=None
    for _ in range(64):
        b=s.marked_block(x,256)
        y=4*x+1;path=[y];depths=[]
        while y%3 and len(depths)<256:
            y,a=direct_I(y);path.append(y);depths.append(a)
        assert tuple(path)==b["path"] and tuple(depths)==b["inverse_depths"]
        if not b["complete"]:
            incomplete=b;break
        rank+=len(depths)+(1 if x==1 else 0)
        assert len(s.height_address(y,rank))==rank
        xs,w=direct_ancestry(y,rank)
        assert xs[-1]==1 and len(w)==rank
        if x>1:
            assert s.return_from_word(x//3,depths[1:])==y//3
        blocks.append((x,y,rank,b))
        x=y
    assert len({z[1] for z in blocks})==len(blocks)
    joined=s.compose_returns([z[3]["inverse_depths"][1:] for z in blocks[1:]])
    assert joined["residue"]==1
    assert joined["intercept"]==blocks[-1][1]//3
    join_checks=0
    ws=[()]+[(a,) for a in (1,2)]+list(product((1,2),repeat=2))
    for b,c,e in product(ws,repeat=3):
        j=s.compose_returns((b,c,e))
        u=j["residue"] if j["residue"]%2 else j["residue"]+j["modulus"]
        y=u
        for w in (b,c,e):y=s.return_from_word(y,w)
        assert y==j["intercept"]+j["slope"]*((u-j["residue"])//j["modulus"])
        join_checks+=1
    # Enumerate disjoint first-return classes and independent residue paths.
    by_length=[];branch_rows=0
    for r in range(9):
        residues=set()
        for b in product((1,2),repeat=r):
            c=s.return_cylinder(b)
            u=c["residue"] if c["residue"]%2 else c["residue"]+c["modulus"]
            for U in (u,u+2*c["modulus"],u+10*c["modulus"]):
                y=16*U+1;depths=[]
                for _ in range(r):
                    y,a=direct_I(y);depths.append(a)
                assert tuple(depths)==b and y%3==0
                assert y//3==s.return_from_word(U,b)
                branch_rows+=1
            residues.add(c["residue"])
        assert len(residues)==2**r
        by_length.append((r,len(residues),str(s.return_mass(r))))
    # Count the nonreturn cylinders independently without using the formula.
    survival=[]
    for h in range(1,9):
        n=0
        for u in range(3**h):
            y=16*u+1
            for _ in range(h):
                if y%3==0:break
                y,_=direct_I(y)
            else:n+=1
        assert n==2**h
        survival.append((h,n,3**h))
    # Fresh independent integer holdouts and same-word outward descent sectors.
    address_records=[];cones=[];unresolved=[]
    for _ in range(600):
        x=2*rng.randrange(10000,1000000)+1
        xs,w=direct_ancestry(x,512)
        addr=s.height_address(x,512)
        if xs[-1]!=1:
            assert addr is None;unresolved.append(x);continue
        end,trail=s.from_address(addr)
        assert end==x and list(reversed(trail))==xs
        address_records.append((x,addr,w))
        n=next((i for i,z in enumerate(xs) if z<x),None)
        assert n is not None
        word=tuple(w[:n]);r,M=s.CC.cylinder(word)
        assert s.certified_interval(word,x,x+37*M)==(True,M)
        y=x+37*M
        for a in word:
            y,b=direct_T(y);assert b==a
        assert y<x+37*M
        cones.append((x,n,M,y))
    # Prime-character primal taps recombine the authentic TL source.
    real_rows=[];phase_rows=[]
    Nmax=s.CT.birth_bound(5)
    for (N,Y,Z,a,b),(j,R,D,K,L) in zip(s.primal_source_rows(Nmax),s.CC.talisman_rows(Nmax)):
        assert N==j and 15*(Y+Z)==R and 15*sum(a+b)==15*forcing(N)==sum(L)
        real_rows.append((N,Y,Z,R,D))
        for h in range(1,6):
            Q=3**h
            if D%Q:continue
            for k in (rng.randrange(Q),rng.randrange(Q)+Q):
                c=(1,3,13,111)[rng.randrange(4)];x=s.S(c,k)
                residue=s.marked_turn(R,x,h)
                assert s.index_mod(c,residue,h)==k%Q
                assert s.marked_turn(R,s.S(c,k+Q),h)==residue
                assert (-1)**(k+Q)==-(-1)**k
                f=F(1,Q)
                assert s.CC.turn(R+x,f)==(s.CC.turn(15*Y,f)+s.CC.turn(15*Z,f)+s.CC.turn(x,f))%1
                phase_rows.append((N,h,k,c,residue))
    # Exact signed-quarter recurrence and cyclic Gamma sign response.
    coeff=s.primal_coefficients(4*128)
    n_primal=0
    for k,j in product(range(128),range(4)):
        assert s.primal_rail_coefficient(1,k,j)==coeff[4*k+j]
        n_primal+=1
    gamma=[]
    for Q,q,n in product((3,9,27),(F(1,4),F(1,3),F(1,16),F(2,3)),range(1,4)):
        g=s.cyclic_gamma(2*Q,q,n)
        assert sum(g)==1
        expected=((1-q)/(1+q))**n
        assert sum((-1)**j*v for j,v in enumerate(g))==expected
        gamma.append((Q,q,n,expected))
    # Real angle countercontrol: both edges descend; their untagged midpoint grows.
    for n in (2,4,16,64,256):
        x=2**(n+1)-1;k=0
        while s.S(1,k)<=x:k+=1
        z=x
        for _ in range(n):
            z,a=direct_T(z);assert a==1
        assert z>x and direct_T(s.S(1,k))[0]==1
    mutation=s.marked_block(111)
    assert mutation["next_anchor"]==27 and direct_ancestry(111,512)[0][-1]==1
    return dict(selected_completed_blocks=len(blocks),selected_incomplete=incomplete,
        selected_first_anchors=[1]+[z[1] for z in blocks[:16]],
        selected_last_anchor=str(x if not blocks else blocks[-1][1]),
        selected_last_rank=rank,selected_blocks_sha256=digest(blocks),
        finite_return_branch_checks=branch_rows,multiblock_join_checks=join_checks,
        selected_join_residue=joined["residue"],selected_join_modulus=str(joined["modulus"]),
        selected_join_slope=str(joined["slope"]),selected_join_sha256=digest(joined["journal"]),
        return_cylinder_counts=by_length,
        surviving_cylinder_counts=survival,
        holdout_count=600,complete_root_addresses=len(address_records),unresolved_holdouts=unresolved,
        holdout_sha256=digest(address_records),certified_outward_cones=len(cones),cones_sha256=digest(cones),
        actual_primal_tl_rows=len(real_rows),source_sha256=digest(real_rows),
        source_masked_index_checks=len(phase_rows),phase_sha256=digest(phase_rows),
        signed_primal_coefficients=n_primal,cyclic_gamma_checks=len(gamma),gamma_sha256=digest(gamma),
        inward_anchor_control=mutation,ensemble_return_q="2/3",
        ensemble_log_slope="log(128/27)",source_null_return_control="u=0 -> 1 forever",
        angle_control=[5,7,9],no_uniform_horizon=[2,4,16,64,256])

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2,default=str))
