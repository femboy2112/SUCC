"""Reproducible exact hostile/positive probes; compact receipt."""
from itertools import product
from fractions import Fraction as F
from collections import Counter
import json,random
import potestas as P

def probe():
    z=P.graded_powerset()
    out=dict(ranks=z["ranks"],walsh_shells=z["shells"],xor_pairs=0,chronological_counts={})
    for a,b in product(P.BITS,repeat=2):P.boolean_product(a,b);out["xor_pairs"]+=1
    for n in range(1,13):
        p=P.chronological_power(n)
        expected=Counter(P.mark("".join(b)) for b in product("01",repeat=n))
        assert p==expected and len(p)==2**n and set(p.values())=={1}
        for A,k,C in p:assert P.mark(P.recover_word(A,k,C)["bits"])==(A,k,C)
        out["chronological_counts"][n]=len(p)
    # Actual seed/terminal, even boundaries not projected out.
    out["all_blocks"]=[P.chronology([b]) for b in P.BITS]
    a=P.chronology(("1000","1100","1100","1010"),source=112741)
    b=P.chronology(("1100","1010","1001","1000"),source=112755)
    assert (a["A"],a["k"],a["terminal"])==(b["A"],b["k"],b["terminal"])==(16,7,3763)
    assert a["C"]-b["C"]==14*3**7
    out["rank_endpoint_alias"]=[a,b]
    # Exact two-cell full enumeration, arithmetic independent scalar oracle.
    out["scalar_exhaust"]=[]
    for J,s in product((0,1,7,100,10000),(F(1),F(-2),F(3,2))):
        chart={"J":J,"t":2};q=P.Q;gco=P.CC.coefficients(s,3);count=0
        for a,b in product(P.BITS,repeat=2):
            v=(a,b,P.ZERO);A=[]
            for j in range(3):
                A.append(sum((gco[j-l]*q**(j-l)*sum((F(8*(J+l)+p,8*(J+j)+p)*int(bit)
                              for p,bit in zip(P.LANES,v[l])),F()) for l in range(j+1)),F()))
            g=[(u-w)/15 for u,w in zip(A,A[1:])]
            d=P.decode_gamma(chart,g,A[0],s)
            assert d["blocks"]==(a,b);count+=1
        out["scalar_exhaust"].append(dict(J=J,s=s,count=count,gap=P.noise_gap(J,1,s)))
    rng=random.Random(20261226);out["raw_holdouts"]=[]
    for J,s,q,rank in [(0,F(4),P.Q,False),(33,F(-4),P.Q,False),(117,F(11,3),F(1,21),False),
                       (24,F(13),P.Q,True),(211,F(-7,2),F(1,19),False)]:
        blocks=tuple(rng.choice(P.BITS) for _ in range(7))
        v=P.gamma_probe(J,blocks,s,q,rank)
        out["raw_holdouts"].append(dict(J=J,s=s,q=q,rank_tape=rank,blocks=blocks,
                     decoded=v["decode"]["blocks"],carry=v["chronology"]["C"]))
    # Original source raw Gamma, not merely scalar comparator: conjugated product.
    a=P.I.source_chart(2,3);s=F(3,2)
    x=P.encode(a,("1100","0001","0110"));y=P.encode(a,("1010","1110","0111"))
    g=lambda w:P.R.raw_gamma(a,w,s)["output"]
    assert P.transport_product(a,g(x),g(y),s)==g(P.point_product(a,x,y))
    assert P.point_product(a,g(x),g(y))!=g(P.point_product(a,x,y))
    out["conjugated_product_control"]=True
    a=P.I.source_chart(0,2);x=P.encode(a,("1000","0100"));joint=P.multi_age_grade(a,x,1)
    cell=joint[1]["1100"];assert cell["total"] and not cell["common"]
    out["mixed_age_control"]=cell
    out["ports"]=[]
    for b in P.BITS:
        v=P.talisman_port([b]);out["ports"].append(dict(word=b,k=v["chronology"]["k"],C=v["recovered"],
               depth=v["depth"],clock=v["source_port"]["clock"],residue=v["residue"]))
    v=P.talisman_port(("1000","1000"));out["ports"].append(dict(word=v["word"]["bits"],k=v["chronology"]["k"],
               C=v["recovered"],depth=v["depth"],clock=v["source_port"]["clock"],residue=v["residue"]))
    c=P.coupled_probe(11,("1000","1000"),F(-3,2));g=c["gamma"];t=c["talisman"]
    out["end_to_end"]=dict(blocks=g["decode"]["blocks"],source=g["chronology"]["source"],
         terminal=g["chronology"]["terminal"],carry=t["recovered"],clock=t["source_port"]["clock"],
         anchor=g["anchor"])
    return out
if __name__=="__main__":print(json.dumps(probe(),default=str,indent=2,sort_keys=True))
