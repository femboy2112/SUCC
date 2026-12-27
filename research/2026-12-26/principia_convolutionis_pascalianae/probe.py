"""Exact recursive Pascal receipt. Finite tests, not universal termination."""
from itertools import product
from fractions import Fraction as F
from collections import Counter
from math import comb
import random,json
import pascal as P

def probe():
    out={"hierarchy":[],"gamma_shapes":[],"native_gamma":[],"mixed_ports":[]}
    for n in range(13):
        h=P.hierarchy(n);actual=P.full_marks(n,h)
        direct=Counter(P.P.mark("".join(b)) for b in product("01",repeat=n))
        assert actual==direct and len(actual)==2**n
        for m in range(n+1):
            assert P.grade_conv(P.hierarchy(m),P.hierarchy(n-m),m)==h
            for k in range(n+1):
                law=P.cut_law(m,n-m,k)
                assert sum(law.values())==1
        # Every mark replay; independent direct parity path.
        for mark in actual:
            w=P.P.recover_word(*mark)["bits"];assert P.replay(w)["mark"]==mark
        out["hierarchy"].append(P.reference(n))
    rng=random.Random(20261226);out["seam_holdouts"]=[]
    for n in (4,8,13,21,32):
        bits="".join(rng.choice("01") for _ in range(n))
        a=P.tree(bits);b=P.tree(bits,split=lambda n:1);c=P.tree(bits,split=lambda n:n-1)
        assert a["mark"]==b["mark"]==c["mark"] and a["path"]==b["path"]==c["path"]
        for m in range(n+1):assert P.split_mark(*a["mark"],m)["total"]==a["mark"]
        out["seam_holdouts"].append(dict(bits=bits,mark=a["mark"],seam=a["seam"],path=a["path"]))
    a=P.seam(P.P.mark("0"),P.P.mark("001"));b=P.seam(P.P.mark("0"),P.P.mark("100"))
    assert a["combined_low"]==b["combined_low"] and a["combined_high"]!=b["combined_high"]
    out["quotient_alias"]=[a,b]
    for n,s,t in [(4,1,2),(7,F(1,2),F(3,2)),(8,-3,3),(6,-2,F(1,3)),(0,0,0)]:
        z=P.gamma_sew(n,s,t)
        out["gamma_shapes"].append(dict(n=n,s=s,t=t,weights=z["weights"],coefficient=z["coefficient"],cuts=z["cuts"]))
    law=P.multi_cut_weights(7,(F(1,2),F(3,2),2))
    coarse=Counter()
    for (a,b,c),w in law.items():coarse[a+b,c]+=w
    assert dict(coarse)==P.multi_cut_weights(7,(2,2))
    out["multi_cut"]=[dict(lengths=k,weight=v) for k,v in law.items()]
    for J,t,s,q,m in [(0,3,1,P.Q,1),(11,5,3,P.Q,3),(23,6,-3,P.Q,4),(65,5,F(3,2),F(1,7),2),(117,6,F(-2,3),F(1,9),4),(4,3,0,P.Q,2)]:
        a=P.I.source_chart(J,t);x=[F(rng.randrange(-10,11),rng.randrange(1,9)) for _ in a["denominators"]]
        z=P.gamma_cut(a,x,s,q,m);assert P.R.raw_gamma(a,z["raw"]["output"],-F(s),q)["output"]==x
        if s and z["stream"]:
            stream=P.gamma_integer_tree(int(s),q,P.raw_rows(x),split=lambda n:1)
            assert stream["output"]==z["full"] and stream["state"]==z["stream"]["state"]
        out["native_gamma"].append(dict(J=J,t=t,s=s,q=q,cut=m,cross=z["seam"],anchor=z["anchor"],
                        state=z["stream"]["state"] if z["stream"] else None))
    out["hankel"]=[]
    for s in (1,2,3,4,-1,-2,-3,-4,F(1,2),F(3,2),F(-1,2)):
        ranks=[P.I.rank(P.hankel(s,P.Q,n)) for n in range(1,9)]
        expected=[min(n,abs(s)) if type(s) is int else n for n in range(1,9)]
        assert ranks==expected;out["hankel"].append(dict(s=s,ranks=ranks))
    for bits,e in [("11001010",4),("101110001010",8),("1111",0),("0000",2),("10001000",0),("10001000",5)]:
        r=P.mixed_port(bits,e);src=r["source_port"]
        out["mixed_ports"].append(dict(bits=bits,e=e,d=r["ternary_depth"],only_d=r["ternary_only_depth"],
              clock=src["clock"] if src else None,C=r["recovered_carry"],source=r["recovered_source"],
              terminal=r["tree"]["terminal"],binary=r["binary"],ternary=r["ternary"]))
    e=P.end_to_end(19,("1100","1010"),F(3,2),4)
    out["end_to_end"]=dict(blocks=e["gamma"]["decode"]["blocks"],carry=e["port"]["recovered_carry"],
        source=e["port"]["recovered_source"],terminal=e["port"]["tree"]["terminal"],
        depth=e["port"]["ternary_depth"],clock=e["port"]["source_port"]["clock"],anchor=e["cut"]["anchor"])
    return out
if __name__=="__main__":print(json.dumps(probe(),default=str,sort_keys=True,indent=2))
