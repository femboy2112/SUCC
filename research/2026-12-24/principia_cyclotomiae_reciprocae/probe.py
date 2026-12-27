from pathlib import Path
import importlib.util
import json
from collections import Counter
from cyclotomic import *

def mod(name,p):
    s=importlib.util.spec_from_file_location(name,p);v=importlib.util.module_from_spec(s);s.loader.exec_module(v);return v

def run():
    root=Path(__file__).resolve().parents[3]
    Dk=mod("cy_duck",root/"observational_succ/duck_bbp.py")
    E=mod("cy_bernoulli",root/"research/2026-12-23/principia_bernoulli_euler/probe.py")
    lane_rows=[]
    for n in range(80):
        x=lanes(n)
        assert force(n)==Dk.forcing(n+1)
        assert [Q(z["phase2"]) for z in x]==[0,Q(1,2),0,Q(1,2)]
        assert [z["odd_orientation"] for z in x]==[1, (2*n+1)%4,1,3]
        assert sum((Q(z["phaseodd"])+z["deck"] for z in x),Q())+1==force(n)
        assert force(n).denominator%2==1
        if n in (0,1,2,7,23,79):
            lane_rows.append(dict(n=n,source=str(force(n)),lanes=x,
              twists=[twist_lane(n,a,g) for a,c in LANES for g in (1,2,5)]))
    clean=lanes(17)
    perm=clean[:];perm[-1],perm[-2]=perm[-2],perm[-1]
    assert sum(Q(r["numerator"],r["denominator"]) for r in perm)==force(17)
    assert verify_lanes(17,clean) and not verify_lanes(17,perm)
    bad=[dict(r) for r in clean];bad[1]["odd_orientation"]=(-bad[1]["odd_orientation"])%4
    assert not verify_lanes(17,bad)
    kernels=[]
    for D in (1,2,3,4,5,7,8,12,16,21,32,45,64,105):
        K=kernel_grid(D);assert K==laplace_grid(D)
        assert K[0]==Q(1,6)*(1-Q(1,D*D))
        assert sum(K,Q())==0
        rr=[0,1%D,(D//2)%D,(D-1)%D]
        ss=[]
        for d in divs(D):
            v=primitive(rr,D,d)
            assert v==sector_kernel_energy(rr,D,d)
            assert v>=0 and (v==0 if d==1 else v<=Q(j2(d),6*D*D))
            if d>1:assert mobius_kernel(D,d,0)==Q(j2(d),6*D*D)
            ss.append([d,str(v)])
        assert sum(Q(s) for d,s in ss)==green_finite(rr,D)
        for m in divs(D):
            a,b,c=budget(rr,D,m)
            parent=E.budget([Q(r,D) for r in rr],[Q()]*len(rr),m)
            assert c==Q(parent["center_transverse"])
        kernels.append(dict(D=D,rows=rr,sectors=ss,trace=str(K[0])))
    fibers=[]
    for D in (4,7,12,16,28,45):
        f=order_fibers(D,16)
        assert sum(map(len,f.values()))==D
        assert (len(f)==D)==(gcd(D,16)==1)
        fibers.append(dict(D=D,map=f))
    # Frobenius permutes order sectors but does not preserve weighted Green.
    a=green_finite([0,1],7);b=green_finite([0,2],7)
    assert gcd(16,7)==1 and a!=b
    marked=[]
    for t in (Q(0),Q(1,4),Q(3,7),Q(1)):
        z=exact_marked_trace(t)
        assert z[0]==4-2*t**3-t**4-t**5
        assert z[1]==z[3]==-t**4+t**5
        assert z[2]==2*t**3-t**4-t**5
        marked.append(dict(t=str(t),trace=list(map(str,z))))
    native=[]
    for J,ns in ((2,[0,1,2]),(7,[0,1,3,6]),(13,[2,5,9,12]),(29,[3,11,19,26])):
        D,rows=grid(J,ns)
        p=[r["residue"] for r in rows]
        es=[Q(r["error"]) for r in rows]
        for r in rows:
            n=r["n"];lo,hi=Dk.tail_interval(n,J-n)
            assert Q(r["raw"])==Dk.lifted_orbit(n)+lo
            assert Q(r["error"])==hi-lo
        selections=[d for d in (1,2,3,4,5,7,8,12,16,24,32,48,64,81) if D%d==0]
        s=[[d,str(primitive(p,D,d))] for d in selections]
        retained=green_finite(p,D)-sum((Q(v) for d,v in s),Q())
        assert all(Q(v)>=0 for d,v in s) and retained>=0
        folds=[]
        for m in (2,4,8,16):
            a,b,c=budget(p,D,m)
            parent=E.budget([Q(r,D) for r in p],es,m)
            assert c==Q(parent["center_transverse"])
            folds.append(dict(m=m,finite_fold=str(b),transverse=str(c),bounds=parent["transverse"]))
        native.append(dict(J=J,D=str(D),rows=rows,selected=s,unresolved_sectors=str(retained),folds=folds))
    refinements=[]
    for D,L in ((4,3),(7,4),(12,5),(21,2)):
        rr=[0,1,D-1]
        a,b,c=refinement_check(rr,D,L)
        refinements.append(dict(D=D,L=L,rows=rr,energy=[str(a),str(b)],alias_constant=str(c)))
    odds=[]
    for J in (4,11,23,37):
        d,rr=raw_odd_chart(J)
        assert d%2==1 and gcd(d,16)==1
        assert all(Q(v["raw"])==Dk.lifted_orbit(v["n"]) for v in rr)
        cc=Q(0)
        for i in range(J):
            # Frob on the odd rail plus the newly born literal forcing.
            k=force(i)*d;assert k.denominator==1
            assert rr[i+1]["residue"]==(16*rr[i]["residue"]+int(k))%d
        odds.append(dict(J=J,D=str(d),rows=rr))
    return dict(lane_mutations=dict(n=17,reordered=perm,orientation=bad),refinements=refinements,odd_charts=odds,scope="exact finite, no normality or physical claim",source_ticks=80,lanes=lane_rows,
                kernels=kernels,fibers=fibers,unit_twist_mutation= [str(green_finite([0,1],7)),str(green_finite([0,2],7))],
                marked=marked,native=native)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,separators=(",",":")))
