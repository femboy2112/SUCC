"""Deterministic holdout receipt and exact-label schematic SVG.

Run from repository root: python research/.../probe.py --write
"""
import argparse
import json
from collections import Counter
from pathlib import Path
from random import Random
import sys
from math import cos,sin,pi

sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from observational_succ import ternary_charges as tc
from observational_succ.virtual_diagrams import WordDiagram
from observational_succ.quartic_coercivity import Bank
from observational_succ.cucc import Context


def literal(x,cap):
    # Independent integer step loop, no inherited diagram operations.
    states=[x]
    word=[]
    while x!=1 and len(word)<cap:
        x=3*x+1
        a=0
        while x%2==0:
            x//=2
            a+=1
        states.append(x)
        word.append(a)
    return states,word


def receipt():
    rnd=Random(271227)
    counts=Counter()
    for _ in range(512):
        y=2*rnd.randrange(1,10**5)+1
        if y%3==0:
            y+=2
        k=rnd.randrange(128)
        rows=tc.triple(y,k)
        for r in rows:
            x=r.state
            a=0
            z=3*x+1
            while z%2==0:
                z//=2
                a+=1
            assert (z,a)==(y,r.exponent)
            assert tc.rail_residue(y,r.index,7**3)==x%7**3
            counts["literal_rail_edges"]+=1
        for h,j in ((1,1),(3,3),(6,5)):
            k=rnd.randrange(10**30)
            for normalized in (False,True):
                r3=tc.rail_residue(y,k,3**h)
                r7=tc.normalized_seven(y,k,j) if normalized else tc.rail_residue(y,k,7**j)
                recovered,period=tc.joint_rank(y,h,j,r3,r7,normalized=normalized)
                assert recovered==k%period
                counts["large_rank_decodes"]+=1
    bank=Bank(((5,1),(7,1),(11,1)))
    for _ in range(512):
        x=2*rnd.randrange(1,10**6)+1
        states,word=literal(x,512)
        w=WordDiagram(tuple(word)).bind(x)
        assert w.states==tuple(states)
        a=tc.ChargeAddress.from_word(w.diagram)
        assert a.bind_endpoint(states[-1])==w
        assert tc.decode_binary_address(*tc.binary_address(x))==x
        counts["holdout_sources"]+=1
        counts["literal_odd_edges"]+=len(word)
        if states[-1]==1:
            idx=tc.root_indices(w)
            assert tc.root_world(idx)==w
            counts["root_membership_witnesses"]+=1
        else:
            counts["capped_nonroot_histories"]+=1
    # Explicit detector for incorrect independent-rank null model.
    P=tc.joint_period(5,3,2)
    assert tc.rank_character_sum(3,2,9,14)==P
    counts["shared_nontrivial_characters"] = 2
    root=tc.root_world((1,1,0,0,0))
    pkt=tc.paid_charge_tape(root,Context("source 7","receipt","odd-step"),bank,bank.epoch,2)
    dec=tc.recover_paid_address(5,11,1,bank,bank.residues(pkt["recovered"]["carries"][-1]),first_hit=True)
    assert dec==root
    aliases=tc.same_rank_alias(bank)
    return {"parent":"aca7719f02f743898dd315e803325955f0e061ad",
            "holdout_seed":271227,"counts":dict(counts),
            "klein_orbits":tc.klein_orbits(),
            "rail_5":[{"k":k,"x":r.state,"a":r.exponent,"phase":r.phase,
                       "cusp":r.state%7,"current":r.current,"relative_phase":r.relative_phase}
                      for k in range(6) for r in [tc.RailVertex(5,k)]],
            "pole_7":[{"x":r.state,"raw":r.state%7,"unit_mod7":r.seven_unit%7,
                       "phase":r.phase,"relative":r.relative_phase}
                      for k in range(3) for r in [tc.RailVertex(7,k)]],
            "paid_root_address":{"source":dec.source,"word":dec.diagram.word,
                                 "n":5,"V":11,"C":347,"bank":bank.modulus,"epoch":bank.epoch},
            "same_rank_alias":[{"source":w.source,"states":w.states,"word":w.diagram.word,
                                "carry":w.carries[-1],"residue":w.carries[-1]%bank.modulus}
                               for w in aliases],
            "scope":"Exact finite checks; no universal termination or physical QFT inference."}


def diagram():
    # Geometric coordinates are only layout; every label derives from exact arithmetic.
    out=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="680" viewBox="0 0 1000 680">',
         '<rect width="1000" height="680" fill="#101827"/>',
         '<defs><marker id="tip" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0 0L7 3L0 6" fill="#5eead4"/></marker></defs>',
         '<g font-family="DejaVu Sans, sans-serif" fill="#f0f4fa">']
    def t(x,y,s,size=16,color="#f0f4fa",anchor="middle"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{s}</text>')
    def line(x1,y1,x2,y2,color="#5eead4",dash="",arrow=False):
        out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2" stroke-dasharray="{dash}"'+(' marker-end="url(#tip)"' if arrow else '')+'/>')
    def node(x,y,s,color):
        out.append(f'<circle cx="{x}" cy="{y}" r="19" fill="{color}" stroke="#dbeafe"/>')
        t(x,y+6,s,15)
    t(500,36,"Threefold charge on the Klein quartic",25)
    t(500,63,"Exact marked inverse arrows • seven-cusp projection • chronological source retained",14,"#b6c6df")
    t(250,105,"Rooted inverse diagram",18)
    node(250,145,"1","#334155")
    node(250,224,"5","#0e7490")
    line(250,204,250,166,arrow=True);t(283,187,"a=4",12)
    xs=[85,250,415]
    for i,r in enumerate(tc.triple(5,0)):
        x=xs[i]
        line(x,319,250,245,arrow=True)
        node(x,339,str(r.state),"#ad6813" if r.phase==0 else "#0e7490")
        t(x,310,f"a={r.exponent}",12)
        t(x,381,f"phase {r.phase} · cusp {r.state%7}",12,"#b6c6df")
    for i,r in enumerate(tc.triple(5,3)):
        x=xs[i]
        t(x,420,str(r.state),18,"#c4b5fd")
        t(x,442,f"a={r.exponent}",12)
        line(x,388,x,402,"#a78bfa","4 4")
    t(250,474,"The second triple consists of siblings, not descendants.",12,"#b6c6df")
    t(750,105,"Seven-cusp link at infinity",18)
    points=[(750+135*sin(2*pi*i/7),275-135*cos(2*pi*i/7)) for i in range(7)]
    for i,(x,y) in enumerate(points):
        X,Y=points[(i+1)%7]
        line(x,y,X,Y,"#8ea2bb")
        line(x,y,750,275,"#52647f","3 5")
    for i in (3,6,4):
        x,y=points[i];X,Y=points[(4*i+1)%7]
        line(x,y,X,Y,"#a78bfa","5 5")
    for i,(x,y) in enumerate(points):
        node(x,y,str(i),"#7655c6" if i in (3,6,4) else "#334155")
    node(750,275,"∞","#334155")
    t(750,460,"R: 3 → 6 → 4 → 3 (projective slope labels)",14,"#c4b5fd")
    t(750,482,"24 primitive cusps: eight genuine order-3 orbits",13,"#b6c6df")
    out.append('<rect x="35" y="520" width="930" height="120" rx="12" fill="#1e293b"/>')
    t(500,550,"J(k) = 2y ω^X(k)  ;  J(k) + J(k+1) + J(k+2) = 0",21)
    t(500,581,"For parent 5: 10(1,0) + 10(0,1) + 10(-1,-1) = (0,0)",16,"#5eead4")
    t(500,610,"The Klein link is a finite correspondence projection, not an embedding of the infinite tree.",13,"#b6c6df")
    out.append("</g></svg>")
    return "\n".join(out)+"\n"


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    data=json.dumps(receipt(),indent=2,sort_keys=True)+"\n"
    if args.write:
        here=Path(__file__).parent
        (here/"receipt.json").write_text(data)
        (here/"rail.svg").write_text(diagram())
    else:
        print(data,end="")
