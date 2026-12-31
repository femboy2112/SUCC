"""Deterministic exact tree geometry and actual marked source readouts."""
from collections import Counter
from dataclasses import asdict,is_dataclass
from fractions import Fraction
from hashlib import sha256
from itertools import product
import argparse,json,sys
sys.set_int_max_str_digits(0)
from observational_succ.talisman_perfect_bridge import *
from observational_succ.talisman_entanglement import lag_one,entropic_atlas
from observational_succ.talisman_riemann_zappa import native_atlas
from observational_succ.talisman_transcendence import conductor_tower,odd_cofinal
from observational_succ.talisman_origin_rigidity import raw_word

def cv(x):
    if isinstance(x,Fraction):return str(x)
    if is_dataclass(x):return cv(asdict(x))
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [cv(v) for v in x]
    return x

def digest(x):
    return sha256(json.dumps(cv(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()

def run(full=False,epochs=(6,7,9)):
    shapes=(Tree(1,()),Tree(2,((0,2,1,1),)),Tree(3,((0,0,1,3),(1,1,2,2))),
            Tree(4,((0,0,1,2),(0,1,2,3),(0,3,3,0))),
            Tree(4,((0,1,1,0),(1,2,2,1),(2,3,3,2))))
    d=Deck((3,));networks=[]
    for nr,T in enumerate(shapes):
        B=T.boundary();coeff=tuple((-1)**i*(i+1) for i in range(T.nodes))
        rows=tree_marked_rows(d,T,coeff,origin=nr);ph={x:r['phase'] for x,r in rows.items()}
        zero=tree_rows(d,T);tape=[];one=[];checked=0
        for bits in product((0,1),repeat=len(B)):
            I=tuple(i for i,v in enumerate(bits) if v);R=tuple(B[i] for i in I)
            c=cut_orientation(T,R);k=c['cut'];r=subgroup_rank(zero,I)
            assert r==d.size**k
            if k==1:one.append(R)
            if T.nodes<=3 or sum(i*i for i in I)%17==0:
                assert phase_purity(ph,I,3)==Fraction(1,r);checked+=1
            tape.append((I,c,r))
        root,parents=entropy_one_tree(B,one,B[0])
        record=dict(tree=T,rows=len(rows),boundary=B,cut_hist=Counter(c['cut'] for I,c,r in tape),
                    all_cuts=len(tape),exact_phase_checks=checked,recovered_splits=len(parents)+1,
                    mark_digest=digest(rows),cut_digest=digest(tape),bell_projection_norm2=Fraction(1,d.size**(2*(T.nodes-1))))
        if full:record.update(marked_rows=rows,cut_tape=tape,entropy_one=one)
        networks.append(record)
    native={}
    for m in epochs:
        n=native_atlas(m);h=n.raw
        cells={}
        for ell in (1,2,3,4):
            d=eisenstein_deck(ell)
            rail=[mark_deck(0,0,w.clock,w.D,w.D-w.remainder,ell) for w in n.words]
            data=[pad_statistics(d,Counter(r['residue'] for r in rail[k:k+h.L])) for k in range(0,len(rail),h.L)]
            pairs=[]
            for a,b,cut in h.pairs:
                x,y=rail[a-h.start],rail[b-h.start]
                w,z=n.words[a-h.start],n.words[b-h.start]
                raw=z.D*w.remainder-w.D*z.remainder
                assert raw%d.moduli[0]==exterior(d,x['residue'],y['residue'])
                pairs.append((x['mark'],y['mark'],raw,cut,raw%d.moduli[0]))
            row=dict(deck=d.moduli,radical=radical(d),rail_digest=digest(rail),pair_digest=digest(pairs),
                min_charge=min(s['charge'] for s in data),max_charge=max(s['charge'] for s in data),
                mean_charge=sum(s['charge'] for s in data)/len(data),
                min_fidelity_lower=min(s['fidelity_lower'] for s in data),cells=len(data),pairs=len(pairs))
            if full:row.update(rail=rail,marked_pairs=pairs,statistics=data)
            cells[ell]=row
        E=entropic_atlas(h.labels,h.L,h.M,h.H,start=h.start);assert E.long==h.charges
        native[m]=dict(source_digest=digest(n),B=h.B,L=h.L,H=h.H,M=h.M,dyadic_full=E.full,
                       dyadic_debt=E.debt,dyadic_long=E.long,decks=cells)
        if full:native[m]['complete_source']=n
    pp=[]
    for x in (1,3,27,703,10087):
        t=lag_one(x,96);d=eisenstein_deck(3)
        rail=[mark_deck(1,x,i,B,2*B-C,3) for i,y,P,H,C,B in t['frames']]
        turns=[(a['mark'],b['mark'],exterior(d,a['residue'],b['residue'])) for a,b in zip(rail,rail[1:])]
        r=dict(source=x,recharge=t['recharge'],signed_loss=t['signed_loss'],correction=t['correction'],
               tape_digest=digest(t),mark_digest=digest(rail),turn_digest=digest(turns))
        if full:r.update(tape=t,rail=rail,turns=turns)
        pp.append(r)
    collapse=[]
    for ell in (2,3,4,5,6):
        d=eisenstein_deck(ell);q,Q=d.moduli
        birth,_,force=odd_cofinal(q);assert force.denominator%q==0
        tower=conductor_tower(birth+12)
        words=[raw_word(t.n,t.D,t.scaled,16) for t in tower[birth:]]
        rail=[mark_deck(0,0,w.clock,w.D,w.D-w.remainder,ell) for w in words]
        stat=pad_statistics(d,Counter(r["residue"] for r in rail))
        assert all(r["residue"][0]==0 for r in rail)
        assert stat['charge']>=q and stat['fidelity_upper']<=Fraction(1,q)
        collapse.append(dict(level=ell,moduli=d.moduli,witness_birth=birth,stats=stat,rail_digest=digest(rail)))
    controls=dict(conductor_collapse=collapse,coherent=decoded_bell_witness(Deck((3,)),2),
                  dephased=decoded_bell_witness(Deck((3,)),2,dephased=True),
                  biased=pad_statistics(Deck((3,)),{(0,):4,(1,):1,(2,):1}))
    return cv(dict(networks=networks,native=native,ping_pong=pp,controls=controls))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--full',action='store_true');p.add_argument('--epochs',nargs='+',type=int,default=(6,7,9));a=p.parse_args()
    print(json.dumps(run(a.full,a.epochs),sort_keys=True,indent=2))
