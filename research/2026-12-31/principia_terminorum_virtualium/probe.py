"""Full marked receipts: stdlib, exact arithmetic, no sampled phase or zeros."""
from dataclasses import asdict, is_dataclass
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import base64, gzip, hashlib, json, sys

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
from observational_succ.virtual_termini import *
from observational_succ.talisman_transcendence import conductor_tower

HERE=Path(__file__).resolve().parent

def encode(x):
    if isinstance(x,F): return [x.numerator,x.denominator]
    if is_dataclass(x): return asdict(x)
    raise TypeError(type(x))

def payload():
    native=origin_prefix(SOURCE,97)
    T=conductor_tower(97);verify_tower(T)
    assert native["gamma"]==tuple(F(t.scaled,t.D) for t in T[1:])
    ranks=[]
    for h in range(1,5):
        for hidden in combinations(range(4),h):
            for q in range(h+1):
                for L in range(h-q+1):
                    clocks=(2,7,13,31)[:L]
                    z=solve_completion({i:SOURCE[i] for i in range(4) if i not in hidden},
                                       moments(SOURCE,q),contact_from_gamma(native,clocks))
                    if q+L==h:
                        assert z["particular"]==SOURCE
                        counter=None
                    else:
                        c=polynomial_countermodel(hidden,q,clocks)
                        assert any(c) and not any(moments(c,q))
                        assert all(force(c,n)==0 for n in clocks)
                        counter=dict(shift=c,alternate=vecadd(SOURCE,c),
                                     holdout=tuple((n,force(c,n)) for n in (43,67,97)))
                        assert all(y for n,y in counter["holdout"])
                    ranks.append(dict(h=h,q=q,L=L,solution=z,counter=counter))
    charts=[((0,1,2),1,(),5,8,16,8,0),
            ((0,1),1,(),5,8,16,8,0),
            ((0,),2,(),13,12,256,6,1),
            ((0,),1,(2,7),13,12,256,6,1),
            ((),3,(),75,12,256,6,0),
            ((1,3),0,(7,31),75,12,256,6,0)]
    atlases=[]
    for f,q,ns,start,N,M,L,H in charts:
        a=frame_atlas(f,q,contact_from_gamma(native,ns),start,N,M,L,H)
        atlases.append(dict(frame=f,q=q,start=start,N=N,M=M,L=L,H=H,atlas=a))
    assert atlases[0]["atlas"]["atlases"][-1]==atlases[1]["atlas"]["atlases"][-1]
    assert atlases[2]["atlas"]["atlases"][-1]==atlases[3]["atlas"]["atlases"][-1]
    assert atlases[4]["atlas"]["atlases"][-1]==atlases[5]["atlas"]["atlases"][-1]
    # Original marked journal for boundary/residual/full arrays; no reset.
    rails=[]
    for f,q,ns,start,N,M,L,H in charts:
        sec=section(f,q,contact_from_gamma(native,ns))
        for key in ("explicit","boundary","residual"):
            rails.append(dict(frame=f,q=q,key=key,rail=marked_rail(sec[key],start-1,N)))
        rails.append(dict(frame=f,q=q,key="complete",rail=marked_rail(SOURCE,start-1,N)))
    # Smooth charts and exact closed loop, changing the section as well as weights.
    weights=((1,F(1,3),F(2,5),0),(F(1,2),1,F(1,5),F(3,4)),
             (F(3,8),F(7,8),1,F(1,8)))
    w=[weighted_section(x,(2,3)) for x in weights]
    differential=[weighted_differential(w[i],w[(i+1)%3]) for i in range(3)]
    assert tuple(map(sum,zip(*(z["dc"] for z in differential))))==(0,)*4
    mixed=w+[weighted_section(weights[0],(0,1))]
    transported=tuple(vecsub(mixed[(i+1)%4]["completion"],mixed[i]["completion"])
                      for i in range(4))
    assert tuple(map(sum,zip(*transported)))==(0,)*4
    A=lambda a:projection(a,(0,1),1)
    B=lambda a:projection(a,(1,2),1)
    u,v=B(A(SOURCE)),A(B(SOURCE))
    loop=dict(A=A(SOURCE),B=B(SOURCE),BA=u,AB=v,lossy_difference=vecsub(u,v),
              paid_residuals=(vecsub(SOURCE,u),vecsub(SOURCE,v)),
              contact=tuple((n,force(u,n),force(v,n)) for n in (1,43,97)))
    assert vecadd(u,loop["paid_residuals"][0])==SOURCE==vecadd(v,loop["paid_residuals"][1])
    echo=[]
    families=[SOURCE,section((0,1),1)["residual"],section((0,),2)["residual"],
              polynomial_countermodel(range(4),3,()),(1,0,0,0)]
    for a in families:
        for B in (65,257,1024,4099):
            for mode in (1,B):
                for C in (2,4):
                    if mode>B**(residual_bound(a)["q"]+1):continue
                    echo.append(residual_echo(a,B,C,mode))
    controls=[]
    for name,fn in [
        ("bad moment/contact",lambda:solve_completion({0:4,1:-2,2:-1},(1,),((7,forcing(7)),))),
        ("duplicate clock",lambda:solve_completion({},(0,),((7,forcing(7)),(7,forcing(7))))),
        ("false source contact",lambda:frame_atlas((0,),1,((2,forcing(2)+1),),5,8,16,8)),
        ("unpaid future",lambda:frame_atlas((0,),1,((98,forcing(98)),),5,8,16,8)),
        ("zero residual horizon",lambda:residual_echo((0,0,0,0),100,2,1))]:
        try: fn()
        except ValueError as e:controls.append((name,str(e)))
        else:raise AssertionError("mutation survived: "+name)
    counts=dict(rank_cases=len(ranks),unique_cases=sum(x["counter"] is None for x in ranks),
                ambiguous_cases=sum(x["counter"] is not None for x in ranks),
                atlases=len(atlases),marked_pairs=sum(len(z["atlas"]["pairs"]) for z in atlases),
                clock_rows=sum(len(z["atlas"]["rows"]) for z in atlases),
                nonzero_seam_rows=sum(bool(r["seam"]) for z in atlases for r in z["atlas"]["rows"]),
                seam_two_rows=sum(r["seam"]==2 for z in atlases for r in z["atlas"]["rows"]),
                seam_omission_label_changes=sum(r["unwrapped"][-2]%z["M"]!=r["word"].residue
                                                for z in atlases for r in z["atlas"]["rows"]),
                stage_cancellation_pairs=sum(any(abs(v)<sum(abs(a[j]) for a in r["increments"])
                                                 for j,v in enumerate(r["net"]))
                                             for z in atlases for r in z["atlas"]["pairs"]),
                rail_journals=len(rails),critical_echoes=len(echo),rejected_controls=len(controls))
    return dict(counts=counts,native=native,tower=T,ranks=ranks,atlases=atlases,rails=rails,
                weighted=mixed,differential=differential,transported=transported,loop=loop,
                echo=echo,controls=controls)

def raw_bytes(p):return (json.dumps(p,default=encode,sort_keys=True,separators=(",",":"))+"\n").encode()

if __name__=="__main__":
    p=payload();raw=raw_bytes(p);gz=gzip.compress(raw,mtime=0);b64=base64.b64encode(gz).decode()
    sha=lambda x:hashlib.sha256(x).hexdigest()
    parts=[b64[i:i+64000] for i in range(0,len(b64),64000)]
    receipt=dict(counts=p["counts"],raw_bytes=len(raw),raw_sha256=sha(raw),
                 gzip_bytes=len(gz),gzip_sha256=sha(gz),parts=len(parts))
    if "--write" in sys.argv:
        for old in HERE.glob("carry.b64.part-*"):old.unlink()
        for i,part in enumerate(parts):(HERE/f"carry.b64.part-{i:03}").write_text(part+"\n")
        (HERE/"RECEIPT.json").write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
    else:
        assert raw==gzip.decompress(base64.b64decode("".join(
            x.read_text().strip() for x in sorted(HERE.glob("carry.b64.part-*")))))
        assert receipt==json.loads((HERE/"RECEIPT.json").read_text())
    print(json.dumps(receipt,indent=2,sort_keys=True))
