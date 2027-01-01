"""Reproduce exact receipts and the schematic Klein-map/fractal illustration."""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
import json
from math import cos, sin, pi
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from observational_succ import klein_collatz as K
from observational_succ.black_sun_collatz import shortcut_step
from observational_succ.cucc import Context
from observational_succ.ascensio_observers import first_birth


def run():
    vertices,edges,faces=K.farey_map()
    layers,tree=K.inverse_tree(18)
    assert all(shortcut_step(x)==y for x,y,b,d in tree)
    bank=K.PrimeSeam(8*3*5,7,11)
    ctx=Context("all_positive_integer_seed_classes","2026-12-27","marked-shortcut")
    lefts,rights=defaultdict(set),defaultdict(set)
    for x in range(1,bank.modulus+1):
        l=K.report(x,3,bank,ctx,"low");r=K.report(x,3,bank,ctx,"high")
        key=(l.word,l.shared)
        lefts[key].add(l);rights[key].add(r)
    joins=0
    for key in sorted(lefts):
        for l,r in product(lefts[key],rights[key]):
            K.sew_reports(l,r);joins+=1
    assert joins==bank.modulus
    group=K.affine_group_mod(385)
    signs=sorted({K.slope_triad(m,k) for m,k in product(range(12),repeat=2)})
    word=K.WordMark((0,1,0,1,1,0))
    ports={p:K.talisman_port(4,p,1,word.carry) for p in (5,7,11)}
    r=next(r for r in range(385) if all(r%p==v for p,v in ports.items()))
    assert K.recover_carry(6,3,r,385)==word
    congruences=0
    for n in range(6):
        M=K.tower_modulus(n)
        for x in range(6*M):
            assert K.refined_step(x,6*M,M)==shortcut_step(x+6*M)%M
            congruences+=1
    assert congruences==391902
    return {
        "scope":"exact finite arithmetic controls, geometry justified in manuscript; no universal orbit claim",
        "farey":{"vertices":vertices,"edges":edges,"faces":faces,"counts":[len(vertices),len(edges),len(faces)],"euler":len(vertices)-len(edges)+len(faces)},
        "tower":{"moduli":[K.tower_modulus(n) for n in range(6)],"paid_congruence_checks":congruences,"basis_units_conjugation":K.WordMark((0,1)).conjugate_basis_certificate()},
        "tree":{"depth":18,"counts":[len(level) for level in layers],"edges":tree,"total_edges":len(tree),"first_eight":layers[:9],"cusp_count":sorted(Counter(x%7 for level in layers for x in level).items())},
        "three_sectors":{"bank":[bank.low,bank.seam,bank.high],"horizon":3,"full_seed_classes":bank.modulus,"seam_fibers":len(lefts),"sewn_pairs":joins,"private_view_counts":[sum(map(len,lefts.values())),sum(map(len,rights.values()))]},
        "quadratic":{"signs":signs,"joint_slopes":len({a for a,b in group}),"joint_affine_order":len(group),"independent_order":20*42*110,"seven_affine_order":len(K.affine_group_mod(7)),"seven_log_two":[K.seven_log_two(d) for d in range(1,8)]},
        "borwein":[{"m":m,"deficit":str(K.borwein_deficit(m))} for m in range(2,10)],
        "carry":{"word":word.bits,"matrix":word.matrix,"bounds":K.carry_interval(6,3),"epoch":4,"talisman_ports":ports,"unwrapped_residue":r,"gamma":K.gamma_port((0,word.carry,-word.carry,7),2,385),
                 "births":[[p,first_birth(p)] for p in (3,5,7,11,13,19,29)]},
        "hostile":{"unpaid_base":[[1,shortcut_step(1)],[8,shortcut_step(8)]],"phase_only_word":[1,1,0,0],"phase_only_affine":K.affine_word_mod(K.WordMark((1,1,0,0)),7),"phase_only_literal":K.literal_history(3,4)[0],"rank_alias_carries":[K.WordMark((0,1)).carry,K.WordMark((1,0)).carry]}
    }


PALETTE=("#33cfaf","#6ca7ff","#b6a1ff","#f27fb1","#fb976f","#e9cf66","#87d78a")


def render():
    vertices,edges,faces=K.farey_map()
    layers,tree=K.inverse_tree(18)
    parts=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1240 700" width="1240" height="700" role="img" aria-label="Klein Farey map and exact inverse Collatz tree, colored by integer cusp modulo seven">',
           '<rect width="1240" height="700" fill="#0f1825" rx="16"/>',
           '<g font-family="DejaVu Sans,Arial,sans-serif" fill="#e0eefc">',
           '<text x="28" y="38" font-size="23" font-weight="bold">Klein-quartic causal atlas</text>',
           '<text x="28" y="65" font-size="13" fill="#9cbbd4">Exact Farey adjacency • exact first-hit inverse branches • common residue colors</text>',
           '<text x="28" y="103" font-size="16" font-weight="bold">24 cusps / 84 edges / 56 faces</text>',
           '<text x="495" y="103" font-size="16" font-weight="bold">Inverse Collatz tree · depth 18</text>',
           '<line x1="470" y1="90" x2="470" y2="605" stroke="#50647c" opacity=".6"/>']
    pos={}
    labels={}
    colors={}
    # The three cusps c=0 have distinct seven-neighbor rings. For a/c
    # with c in 1,2,3, choose the central cusp ±c^-1/0.
    for c,(cx,cy) in zip((1,2,3),((235,220),(118,444),(352,444))):
        v0=K.canonical_vertex(pow(c,-1,7),0);pos[v0]=(cx,cy);labels[v0]=f"{v0[0]}/0";colors[v0]="#7690aa"
        for j in range(7):
            a=j*pow(c,-1,7)%7
            v=K.canonical_vertex(a,c)
            pos[v]=(cx+73*sin(j*2*pi/7),cy-73*cos(j*2*pi/7))
            labels[v]=str(a) if c==1 else f"{a}/{c}"
            colors[v]=PALETTE[a] if c==1 else "#7690aa"
    assert set(pos)==set(vertices)
    integer_cusps={K.canonical_vertex(a,1) for a in range(7)}
    infinity=K.canonical_vertex(1,0)
    for u,v in edges:
        x,y=pos[u];X,Y=pos[v]
        focus=u in integer_cusps|{infinity} and v in integer_cusps|{infinity}
        parts.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{X:.2f}" y2="{Y:.2f}" stroke="{ "#45c6b8" if focus else "#657c97"}" stroke-opacity="{".8" if focus else ".27"}" stroke-width="{1.8 if focus else 1}"/>')
    for v,(x,y) in pos.items():
        parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="12" fill="{colors[v]}"/><text x="{x:.2f}" y="{y+4:.2f}" text-anchor="middle" fill="#0f1825" font-size="10" font-weight="bold">{labels[v]}</text>')
    children=defaultdict(list)
    depth={1:0}
    for x,y,b,d in tree:
        children[y].append(x);depth[x]=d
    ys={}
    counter=0
    def layout(x):
        nonlocal counter
        if children[x]: ys[x]=sum(layout(z) for z in children[x])/len(children[x])
        else: ys[x]=counter;counter+=1
        return ys[x]
    layout(1)
    def xy(v): return 510+700*depth[v]/18,132+445*ys[v]/max(1,counter-1)
    for x,y,b,d in tree:
        sx,sy=xy(y);tx,ty=xy(x)
        parts.append(f'<path d="M{sx:.2f},{sy:.2f} L{tx:.2f},{ty:.2f}" stroke="{ "#e4a45d" if b else "#56b9b4"}" stroke-opacity=".66" stroke-width="1.1" fill="none"/>')
    for x in depth:
        px,py=xy(x)
        radius=3.4 if depth[x]<7 else 2.0
        parts.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="{radius}" fill="{PALETTE[x%7]}"/>')
        if depth[x]<6:
            parts.append(f'<text x="{px+4:.2f}" y="{py-6:.2f}" font-size="10">{x}</text>')
    for i,col in enumerate(PALETTE):
        x=28+37*i
        parts.append(f'<circle cx="{x+6}" cy="590" r="5" fill="{col}"/><text x="{x+15}" y="594" font-size="11">{i}</text>')
    parts.extend(['<text x="28" y="621" fill="#9cbbd4" font-size="12">Colors = integer cusp class mod 7.</text>',
                  '<text x="28" y="640" fill="#9cbbd4" font-size="12">Fan around 1/0 highlighted; layout is combinatorial.</text>',
                  '<line x1="496" y1="611" x2="523" y2="611" stroke="#56b9b4" stroke-width="2"/><text x="531" y="615" font-size="12">even inverse 2y</text>',
                  '<line x1="674" y1="611" x2="701" y2="611" stroke="#e4a45d" stroke-width="2"/><text x="709" y="615" font-size="12">odd inverse (2y−1)/3, if legal</text>',
                  f'<text x="495" y="641" fill="#9cbbd4" font-size="12">{len(tree)+1} distinct positive integer nodes; root cycle trimmed. Projection colors do not identify full histories.</text>',
                  '<text x="28" y="674" font-size="11" fill="#9cbbd4">PRINCIPIA QUARTICAE CAUSALIS · SUCC · no metric surface embedding or Collatz termination claim.</text>',
                  '</g></svg>'])
    svg="\n".join(parts)+"\n"
    ET.fromstring(svg)
    return svg


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",action="store_true")
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    data=run()
    receipts={"receipt.json":json.dumps(data,indent=2,sort_keys=True)+"\n","klein_collatz.svg":render()}
    if args.write:
        for name,value in receipts.items(): (HERE/name).write_text(value,encoding="utf-8")
    elif args.check:
        for name,value in receipts.items():
            if (HERE/name).read_text(encoding="utf-8")!=value: raise SystemExit(f"stale {name}")
        print("PASS: exact receipt and SVG reproduced")
    else:
        print(json.dumps({k:v for k,v in data.items() if k not in ("farey","tree")},sort_keys=True))
