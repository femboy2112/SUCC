"""Deterministic exact receipt and actual chronological plot."""
import argparse
import importlib.util
import json
import sys
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
from random import Random

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[2]))
from observational_succ import chronological_flux as cf
from observational_succ.virtual_diagrams import WordDiagram
from observational_succ.quartic_coercivity import Bank
from observational_succ.cucc import Context

spec=importlib.util.spec_from_file_location("flux_native_reserve",HERE.parent/"principia_reservae_causalis"/"reserve.py")
rc=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=rc
spec.loader.exec_module(rc)


def literal(source,n):
    x=source
    states=[x]
    word=[]
    v=0
    c=0
    carries=[c]
    for _ in range(n):
        z=3*x+1
        a=0
        while z%2==0:
            a+=1
            z//=2
        c=3*c+2**v
        v+=a
        x=z
        states.append(x)
        word.append(a)
        carries.append(c)
    return states,word,carries


def world(source,n):
    xs,a,c=literal(source,n)
    w=WordDiagram(tuple(a)).bind(source)
    assert w.states==tuple(xs) and w.carries==tuple(c)
    return w


def receipt():
    rnd=Random(271254)
    counts=Counter()
    bank=Bank(((5,1),(7,1),(11,1)))
    for j in range(256):
        x=2*rnd.randrange(1,2**40)+1
        w=world(x,32)
        rows=cf.chronological_flux(w)
        s=cf.summary(w)
        independent=rc.renewal(w.states,w.diagram.word)
        for r,(bi,bo,ci,co,renew) in zip(rows,independent):
            assert (r.fuel_in,r.fuel_out,r.renewal)==(bi,bo,renew)
            assert r.phase==(2 if r.a%2 else 1)
            assert r.reserve_delta==2-r.a
            counts["literal_odd_edges"]+=1
        assert s["odd"]==sum(a%2 for a in w.diagram.word)
        assert s["renewal"]==sum(v[-1] for v in independent)
        counts["holdout_sources"]+=1
        if j<32:
            packet=cf.paid_flux(w,Context(str(x),"holdout","odd steps"),bank,bank.epoch,(-2,0,1,3)[j%4])
            assert packet["decoded"]==w
            counts["native_paid_histories"]+=1
    rc.uniform_carry_constants()
    seven=Bank(((7,1),))
    aliases,lanes=cf.flux_alias(seven)
    paid=Bank(((5,1),))
    w=world(10087,57)
    ctx=Context("10087","first reserve 26","odd steps")
    generic=cf.paid_flux(w,ctx,paid,paid.epoch,1)
    first=cf.paid_flux(w,ctx,paid,paid.epoch,1,first_reserve=26)
    assert generic["decoded"] is None and first["decoded"]==w
    assert rc.literal(10087,26)==(True,w.diagram.word,w.states)
    # Actual first-passage 27 from earlier RC.
    w27=world(27,32)
    b27=cf.no_descent_budget(w27,Q(2))
    aliases7=[{"x":a.source,"word":a.diagram.word,"carry":a.carries[-1]} for a in aliases]
    free=[]
    for n in (8,32,96):
        u=WordDiagram((1,)*n).bind(2**(n+1)-1)
        t=cf.summary(u)
        assert t["odd"]==n and t["expansion"]==0 and t["odd_weight"]<Q(1,u.source)
        free.append({"source":u.source,"n":n,"odd":t["odd"],"odd_weight":str(t["odd_weight"])})
    return {"parent":"c445a2a014304dad90b77685015ee92fa87ae143",
            "holdout_seed":271254,"counts":dict(counts),
            "first_passage_advantage":{"source":w.source,"endpoint":w.states[-1],"N":57,"V":88,
                "reserve":26,"carry":w.carries[-1],"word":w.diagram.word,"bank":5,"epoch":paid.epoch,
                "generic_q_bound":5,"first_passage_q_bound":4,"summary":cf.summary(w)},
            "source_27":b27,"alias_7":{"lanes":lanes,"sources":aliases7},
            "free_rails":free,"conditional_tail_example":cf.tail_certificate(100,Q(1051,1000)),
            "scope":"Finite checks and conditional mathematical inequalities, not a universal termination result."}


def diagram():
    w=world(10087,57)
    rows=cf.chronological_flux(w)
    odd=[0];debt=[0];reserve=[0]
    for r in rows:
        odd.append(odd[-1]+r.odd_sector)
        debt.append(debt[-1]+2*r.k)
        reserve.append(r.reserve)
    out=['<svg xmlns="http://www.w3.org/2000/svg" width="980" height="610" viewBox="0 0 980 610">',
         '<rect width="980" height="610" fill="#101827"/>',
         '<g font-family="DejaVu Sans,sans-serif" fill="#f1f5f9">']
    def t(x,y,s,size=16,color="#f1f5f9",anchor="middle"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{s}</text>')
    def rect(x,y,width,height,fill):
        out.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="12" fill="{fill}"/>')
    t(490,37,"Fixed-source chronological trit flux",25)
    t(490,65,"Actual source 10087 • first reserve 26 at cut 57 • endpoint 51191",15,"#a9bad3")
    # Chart from source path; geometry only uses float scaling.
    left,top,width,height=75,110,810,290
    maxy=max(odd)+4
    for n in range(0,maxy,10):
        y=top+height*(1-n/maxy)
        out.append(f'<line x1="{left}" y1="{y}" x2="{left+width}" y2="{y}" stroke="#334155"/>')
        t(left-12,y+5,str(n),12,"#a9bad3","end")
    for n in (0,10,20,30,40,50,57):
        x=left+width*n/57
        t(x,423,str(n),12,"#a9bad3")
    t(480,445,"Chronological odd-step cut",13,"#a9bad3")
    for seq,col,name in ((odd,"#5eead4","Odd arrival O"),(debt,"#fbbf24","Shell debt 2K"),(reserve,"#c4b5fd","Reserve r")):
        points=" ".join(f"{left+width*i/57:.2f},{top+height*(1-v/maxy):.2f}" for i,v in enumerate(seq))
        out.append(f'<polyline points="{points}" fill="none" stroke="{col}" stroke-width="2.5"/>')
        t(900,top+height*(1-seq[-1]/maxy)+5,str(seq[-1]),15,col,"start")
    for i,(label,col) in enumerate((("O","#5eead4"),("2K","#fbbf24"),("r","#c4b5fd"))):
        x=305+120*i
        out.append(f'<line x1="{x}" y1="92" x2="{x+24}" y2="92" stroke="{col}" stroke-width="3"/>')
        t(x+31,97,label,14,col,"start")
    rect(35,471,910,112,"#1e293b")
    t(245,500,"Generic quotient bound",15)
    t(245,535,"q ≤ 5   →   M > 5",21,"#fbbf24")
    t(725,500,"First-passage quotient bound",15)
    t(725,535,"q ≤ 4   →   M = 5",21,"#5eead4")
    t(490,568,"Native Talisman: three supplied lanes decode the complete history and carry",14,"#a9bad3")
    out.append("</g></svg>")
    return "\n".join(out)+"\n"


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    args=p.parse_args()
    data=json.dumps(receipt(),sort_keys=True,indent=2,default=str)+"\n"
    if args.write:
        (HERE/"receipt.json").write_text(data)
        (HERE/"flux.svg").write_text(diagram())
    else:
        print(data,end="")
