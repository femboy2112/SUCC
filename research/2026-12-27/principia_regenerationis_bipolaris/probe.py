from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from regeneration import *

def literal(x):
    t=3*x+1;a=0
    while t%2==0:t//=2;a+=1
    return a,t

def literal_growth(x):
    a,y=literal(x)
    if a==1:return "A",y
    if a==2 and x!=1:
        a,z=literal(y)
        if a==1:return "B",z
    return None

def literal_prefix(x,n):
    for _ in range(n):
        r=literal_growth(x)
        if r is None:return False
        x=r[1]
    return True

def run():
    checks=0;motifs=0;repetition_examples=[];cylinders=0;reverse_checks=0
    for x in range(1,400,2):
        assert literal_growth(x)==grow(x)
        checks+=1
        for length in range(1,4):
            for w in map("".join,product("AB",repeat=length)):
                if x==1:continue
                q=motif(x,w);t=q["repeat"]
                assert repeat_replay(x,w,t) is not None
                assert repeat_replay(x,w,t+1) is None
                motifs+=1
    for length in range(1,8):
        seen=set();out=[]
        for w in map("".join,product("AB",repeat=length)):
            row=cylinder(w,True);r=row["source"];z=row["endpoint"]
            assert r%3==2 and z%3==2
            for x in (r,r+row["source_period"],r+2*row["source_period"]):
                t=x
                for c in w:
                    d,u=literal_growth(t);assert d==c;t=u
                assert t==(row["H"]*x+row["C"])//row["P"]
                for c in w[::-1]:
                    d,t=previous_growth(t);assert d==c
                assert t==x
                cylinders+=1
            mod=3*row["H"];r3=z%mod
            for r0,m0 in out:
                assert (r3-r0)%min(mod,m0)!=0
            out.append((r3,mod))
        # ternary reverse selection independently tested on finite addresses
    for z in range(1,400,2):
        q=previous_growth(z)
        expected=[]
        for c,p,h,d in (("A",2,3,1),("B",8,9,7)):
            r,rem=divmod(p*z-d,h)
            if not rem and r>0 and r%2==1 and r%3==2 and literal_growth(r)==(c,z):expected.append((c,r))
        assert len(expected)<=1 and q==(expected[0] if expected else None)
        reverse_checks+=1
    depths=0;max_depth=0
    for x in range(3,10002,2):
        if x%3!=2:continue
        r=reverse_depth(x);max_depth=max(max_depth,r["depth"])
        move=grow(x)
        if move is not None:
            _,z=move;assert reverse_depth(z)["depth"]==r["depth"]+1
            depths+=1
    # Growth motifs can be arbitrarily repeated at varying sources.
    for w in ("A","B","AB","AAB","ABB","ABBA"):
        for n in (1,2,3,5):
            row=cylinder(w*n);r=row["source"];q=motif(r,w)
            assert q["repeat"]>=n
            repetition_examples.append(q)
    caps=[]
    for n in range(1,11):
        for ternary in (False,True):
            rec=count_capped(n,10001,ternary)
            brute=sum(literal_prefix(x,n) for x in range(1,10002,2) if not ternary or x%3==2)
            assert rec["count"]==brute
            caps.append(dict(ternary_source=ternary,**rec))
    traces=[prefix(x,100) for x in (3,7,9,27,41,31,55,97,1749)]
    assert traces[3]["word"]=="ABAAA" and traces[3]["rows"][1]["source_q"]==0
    assert any(r["source_q"]==0 for r in traces[3]["rows"][2:])
    lanes=[q for r in traces for v in r["gamma_inputs"] for q in v]
    epoch,turns=paid_ternary(lanes+[0,9],2)
    assert turns[-1][2]==turns[-2][2]=="0"
    scan=scan_suffix(1000001)
    assert [(r["y"],r["z"],r["admissible"]) for r in scan["hits"]]==[(3,5,False),(41,31,True)]
    sources=coincidence_sources(41,1,12)
    for i,x in enumerate(sources):
        assert source_check(x)
        a,y=actual_step(x);b,z=actual_step(y)
        assert (a,y,b,z)==(1+2*i,41,2,31)
    direct=[x for x in range(3,10002,2) if source_check(x)]
    assert direct==[x for x in sources if x<=10001]
    # Verify actual 27 full chronological and paired signals, not fitted counts.
    x=27;states=[x];w=[]
    while x!=1:
        a,x=literal(x);w.append(a);states.append(x)
    s=Signal.word(w);s.native();assert len(w)==41 and sum(a!=2 for a in w)==31
    assert backward(1,w)[-1]==27
    return dict(status="PASS: regeneration and self-indexed suffixes",
                growth_checks=checks,motif_checks=motifs,cylinder_checks=cylinders,
                reverse_checks=reverse_checks,depth_checks=depths,max_reverse_depth=max_depth,caps=caps,repetition_examples=repetition_examples,
                traces=traces,paid_epoch=epoch,turns=turns,suffix_scan=scan,
                rail=sources,direct_source_scan=direct,
                trajectory27=dict(states=states,w=w,P=s.P,H=s.H,C=s.C,B=s.B,D=s.D))
if __name__=="__main__":print(json.dumps(run(),separators=(",",":")))
