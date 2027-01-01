"""Deterministic exact receipts and a combinatorial worldline SVG, --write to regenerate."""
from dataclasses import asdict,is_dataclass
from fractions import Fraction as Q
from html import escape
from pathlib import Path
from random import Random
import argparse,json,sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[2]))
from observational_succ import virtual_diagrams as vd
from observational_succ.cucc import actual_word
from observational_succ.quartic_coercivity import expanded,recover_mark


def jsonable(x):
    if isinstance(x,Q):return str(x)
    if is_dataclass(x):return jsonable(asdict(x))
    if isinstance(x,dict):return {k:jsonable(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [jsonable(v) for v in x]
    return x


def holdout():
    rng=Random(202612271150)
    bank=vd.Bank(((5,1),(7,1),(11,1)))
    seen=set()
    count=0
    pole_divisible=set()
    for i in range(512):
        x=2**32+2*rng.randrange(1,2**31)+1
        if x in seen:raise AssertionError("holdout collision")
        seen.add(x)
        line=vd.actual_worldline(x,20)
        w=line.diagram
        assert actual_word(x,20)==(w.word,line.states[-1])
        assert expanded(w.word).matrix==w.matrix
        f=vd.Frame(tuple(Q(rng.randrange(-50,50),3) for _ in line.states))
        external=tuple(rng.randrange(-50,51) for _ in line.states)
        whole,_=vd.crt_character(w,x,external,bank,f)
        assert whole.exponent==sum(a*b for a,b in zip(external,line.states))%bank.modulus
        term,ins,last=vd.diagram_terms(w,x,f)
        assert term+sum(ins)+last==line.states[-1]
        for row in vd.pole_records(line):
            count+=1
            pole_divisible.update(p for p,v in zip((5,7,11),row.good_prime_depths) if v)
        for row,y in zip(vd.observer_anchors(line),line.states):
            assert row.coordinate==Q(3*(y+1),2)
    return dict(seed_of_holdouts=202612271150,distinct_positive_sources=len(seen),
                executed_accelerated_arrows=count,all_three_good_prime_nonunit_controls=sorted(pole_divisible),
                scope="fixed finite horizons; no asymptotic conclusion")


def receipt():
    line=vd.actual_worldline(7,5)
    w=line.diagram
    f=vd.Frame.constant(5,-1)
    bank=vd.Bank(((5,1),(7,1),(11,1)))
    phase,parts=vd.crt_character(w,7,(0,0,0,0,0,1),bank,f)
    j,j0,b=vd.frame_charges(line,f)
    ward=vd.localized_ward(line,f,tuple(int((x+1)%3==0) for x in line.states[:-1]))
    ghost=vd.WordDiagram((2,3))
    wrong=vd.Frame((Q(0),Q(0),Q(11)))
    q=vd.actual_worldline(165,17)
    pole_pkt=vd.paid_anchors(q,bank,4,3)
    restored=recover_mark(165,27,17,bank,bank.residues(pole_pkt["endpoints"][-1]))
    return jsonable(dict(
        scope="finite exact arithmetic, not physical Feynman amplitudes or termination proof",
        source_example=dict(source=7,word=w.word,states=line.states,matrix=w.matrix,carry=line.carries,
                            frame=f,frame_forces=f.forcing(w),shifted_source_terms=vd.diagram_terms(w,7,f),
                            ordinary_charges=j0,shifted_charges=j,boundary=b,localized_ward=ward,
                            raw_flux=vd.finite_flux(line),pole_records=vd.pole_records(line),
                            anchors=vd.observer_anchors(line),phase=phase,factor_phases=parts,
                            paid_dressed=vd.paid_diagram(line,f,2,bank,4),
                            paid_anchor=vd.paid_anchors(line,bank,4,2)),
        ghost=dict(word=ghost.word,formal_cycle=vd.formal_cycle(ghost),
                   true_loop=vd.loop_rule(ghost,(0,0,0),23,wrong),
                   false_loop=vd.loop_rule(ghost,(0,0,0),23,wrong,endpoint_shift=11),
                   translated_odd_denominator=vd.cycle_frame_denominator(ghost,Q(7,23))),
        band_control=dict(source=165,states=q.states,word=q.diagram.word,ranks=(27,17),
                          restored_endpoint=restored.state,restored_carry=restored.carry,
                          earlier_descent=q.states[1],paid_anchor_packet=pole_pkt),
        holdout=holdout()))


def draw():
    """Exact labelled diagram, not an isometry or a particle experiment."""
    world=vd.actual_worldline(7,5)
    w=world.diagram
    f=vd.Frame.constant(5,-1)
    source,terms,boundary=vd.diagram_terms(w,7,f)
    xs=[90,254,418,582,746,910]
    out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 650" width="1000" height="650">',
         '<title>Native arithmetic worldline, observer shifts, carried pole pair</title>',
         '<desc>Exact diagram of accelerated Collatz from 7 to 1, with ordinary and expansion-pole coordinate vertices and a false frame trace control.</desc>',
         '<rect width="1000" height="650" rx="18" fill="#10182a"/>',
         '<defs><marker id="arrow" markerWidth="9" markerHeight="9" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#75b7f1"/></marker></defs>']
    def t(x,y,label,size=16,color="#e5edf7",anchor="start",weight="normal"):
        out.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{color}">{escape(str(label))}</text>')
    def path(s,stroke,width=2,dash=""):
        out.append(f'<path d="{s}" stroke="{stroke}" stroke-width="{width}" fill="none" {dash}/>')
    def circle(x,y,color):
        out.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{color}"/>')
    t(42,40,"Arithmetic worldline · full carry · two observer frames",25,weight="bold")
    t(42,65,"Actual source 7, marked valuation word (1, 1, 2, 3, 4); no hidden trajectories",15,"#acbad0")
    for row,yy,color in [("Ordinary frame x",130,"#75b7f1"),("Expansion pole frame u=x+1",300,"#75b7f1")]:
        t(42,yy-32,row,18,color,weight="bold")
        path(f"M{xs[0]} {yy} H{xs[-1]+14}",color,3,'marker-end="url(#arrow)"')
        for i,x in enumerate(xs):
            circle(x,yy,color)
            state=world.states[i]+int(yy==300)
            t(x,yy+25,state,17,anchor="middle",weight="bold")
            if i:
                mid=(xs[i-1]+x)//2
                a=w.word[i-1]
                t(mid,yy-10,f"a={a} · {w.gains[i-1]}",13,"#c9d7e7","middle")
                k=w.sources[i-1] if yy==130 else f.forcing(w)[i-1]
                if k:
                    path(f"M{mid-15} {yy+75} q28 -9 9 -24 q-20 -14 10 -27 l8 -24","#c598f0",2.4)
                    t(mid-15,yy+90,str(k),14,"#c598f0","middle")
                else:t(mid,yy+50,"free",13,"#78d4be","middle")
        if yy==130:t(42,yy+111,"Ordinary affine insertions 1/2ᵃ; complete C=347, A=243, B=2048.",14,"#acbad0")
        else:t(42,yy+111,"Shifted terminal contributions: 243/256 + 9/256 + 9/64 + 7/8 = 2; restore x=u−1.",14,"#acbad0")
    path("M40 430 H960","#35445c",1.5)
    t(42,459,"Pullback observer anchors",19,weight="bold")
    ar=vd.observer_anchors(world)[-1]
    # This panel is schematic, explicitly not metric; exact values printed.
    path("M95 520 H590","#6c819d",2)
    for x,c in [(150,"#78d4be"),(340,"#c598f0"),(560,"#75b7f1")]:circle(x,520,c)
    t(150,508,"Expansion",14,"#78d4be","middle");t(150,544,str(ar.expansion),14,anchor="middle")
    t(340,508,"Discharge",14,"#c598f0","middle");t(340,544,str(ar.discharge),14,anchor="middle")
    t(560,508,"Source",14,"#75b7f1","middle");t(560,544,"7",14,anchor="middle")
    t(42,580,f"Exact separation = {ar.separation}; affine coordinate = {ar.coordinate}; endpoint 1",14,"#acbad0")
    t(42,605,"Positions schematic; all labels and marked gains exact.",13,"#8396b1")
    t(667,459,"Cyclic frame control",19,weight="bold")
    path("M774 485 C630 485 630 563 774 563 C919 563 919 485 774 485","#c598f0",2.5)
    t(774,516,"(2,3) · M=23",15,anchor="middle");t(774,537,"physical trace 0",15,"#78d4be","middle",weight="bold")
    t(667,590,"Naive shifted closure: 23 false loops",13,"#ffb783")
    t(667,609,"Retain endpoint frame transport.",13,"#acbad0")
    out.append("</svg>")
    return "\n".join(out)+"\n"


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    opt=parser.parse_args()
    for p,content in ((HERE/"receipt.json",json.dumps(receipt(),indent=2,sort_keys=True)+"\n"),(HERE/"worldline.svg",draw())):
        if opt.write:p.write_text(content)
        elif p.read_text()!=content:raise SystemExit("mismatch: "+str(p))
        print("PASS",p.name)
if __name__=="__main__":main()
