"""Absolute common-seed carry reaction on the authentic Talisman P/Q source."""
import importlib.util
from pathlib import Path
from fractions import Fraction as F
from math import floor,ceil,lcm
from collections import defaultdict
HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("ra_io",HERE.parent/"principia_impetus_observatoris/impetus.py")
IO=importlib.util.module_from_spec(sp);sp.loader.exec_module(IO)
R,E,IM,B,SRC=IO.R,IO.E,IO.IM,IO.B,IO.SRC

def branches(lo,hi,t,a,q):
    """Push uniform unresolved carry through the radix affine map, clip all cells."""
    if not (0<=lo<hi<=1 and 0<=a<q and q>B):
        raise ValueError("one-branch chart needs q>b")
    out={}
    for v in range(floor(B*lo+t),ceil(B*hi+t)):
        left=max(F(),B*lo+t-v);right=min(F(1),B*hi+t-v)
        if left>=right:continue
        cell=(B*a+v)%q
        assert cell not in out
        out[cell]=dict(v=v,lo=left,hi=right,p=(right-left)/(B*(hi-lo)),
                       winding_step=(B*a+v-cell)//q)
    assert sum(z["p"] for z in out.values())==1
    assert len(out)<=B+1
    return out

def native_path(xs,forces,q,start=0):
    """xs are unwrapped h-scaled phases; forces are corresponding h-scaled raw steps.
    First phase is uniform for the comparison only; actual path kept exact.
    """
    if len(xs)!=len(forces)+1 or not xs or q<=B:raise ValueError("scope")
    lo,hi=F(),F(1);D=1;prob=F(1,q);out=[]
    a=floor(q*(xs[0]%1));xi=(q*xs[0])%1;w=floor(xs[0]);a0=a
    # Independently intersect every original half-open constraint in initial carry.
    prelo,prehi=F(),F(1);slope=1;offset=F()
    out.append(dict(n=start,raw=xs[0],cell=a,xi=xi,winding=w,lo=lo,hi=hi,
                    probability=prob,path_probability=prob,denominator_cap=D,
                    branches=None,preimage=(prelo,prehi),offset=offset,slope=slope))
    for j,(x,f) in enumerate(zip(xs[1:],forces),1):
        assert x==B*xs[j-1]+f
        t=q*f;D=lcm(D,t.denominator)
        children=branches(lo,hi,t,a,q)
        new=floor(q*(x%1));z=children[new]
        xi1=(q*x)%1;w1=floor(x)
        assert xi1==B*xi+t-z["v"] and w1==B*w+z["winding_step"]
        lo,hi=z["lo"],z["hi"];ell=hi-lo
        assert lo<=xi1<hi and D%lo.denominator==D%hi.denominator==0 and ell>=F(1,D)
        prob*=z["p"]
        assert prob==ell/F(q*B**j)
        offset=B*offset+t-z["v"];slope*=B
        prelo=max(prelo,-offset/slope);prehi=min(prehi,(1-offset)/slope)
        assert prelo<prehi and hi==slope*prehi+offset and lo==slope*prelo+offset
        assert prehi-prelo==q*prob
        assert prelo<=out[0]["xi"]<prehi
        out.append(dict(n=start+j,raw=x,cell=new,xi=xi1,winding=w1,lo=lo,hi=hi,
                        probability=z["p"],path_probability=prob,denominator_cap=D,
                        branches=children,preimage=(prelo,prehi),offset=offset,slope=slope,
                        t=t,v=z["v"],winding_step=z["winding_step"]))
        a,xi,w=new,xi1,w1
    cap=q*B**(len(xs)-1)*D
    assert 1/prob<=cap
    return dict(q=q,start=start,N=len(xs),denominator_cap=D,initial_cell=a0,
                terminal_length=hi-lo,path_probability=prob,max_inverse_probability=cap,
                initial_phase_interval=((a0+prelo)/q,(a0+prehi)/q),records=out)

def distribution(r,q):
    return {a:F(1,q) for a in range(q)} if r["branches"] is None else {a:z["p"] for a,z in r["branches"].items()}

def source_path(rows,start,N,h,q):
    if h==0:raise ValueError("nonzero harmonic")
    return native_path([h*rows[n]["raw"] for n in range(start,start+N)],
                       [h*rows[n]["force"] for n in range(start+1,start+N)],q,start)

def predecessor_cells(targets,q,t,r=1):
    """Exact full-cell predecessor support, not actual selected posterior."""
    if r<1 or q%B**r or B**r>=q:raise ValueError("nonaliased radix chart")
    b=B**r;answer=set()
    for a in targets:
        for v in range(floor(t),ceil(b+t)):
            if (a-v)%b:continue
            base=((a-v)//b)%(q//b)
            answer.update(base+k*(q//b) for k in range(b))
    assert len(answer)<=min(q,2*b*len(targets))
    return sorted(answer)

def repeat_reaction(path,masks,comparison,reward,cut_power,outer=None):
    """Exact reaction split in RC-07 capital; cut threshold b^-cut_power."""
    q=path["q"];N=path["N"];r=F(reward);cut=F(1,B**cut_power)
    if len(masks)!=N or len(comparison)!=N or r<1 or cut_power<1:raise ValueError("scope")
    product=F(1);cn=cc=F(1);lowhits=hits=lowcount=0;lowexcess=F();out=[]
    for z,mask,pi in zip(path["records"],masks,comparison):
        mask=set(mask);p=distribution(z,q);assert mask<=set(range(q))
        if outer is not None:assert mask<=set(outer)
        rho=sum((p.get(a,F()) for a in mask),F())
        a=z["cell"];H=int(a in mask);assert 0<=pi<=1 and p[a]==z["probability"]>0
        if H:assert rho>=p[a];product*=rho
        low=rho<=cut;lowhits+=H*low;lowcount+=low;hits+=H
        if low:lowexcess+=H-pi
        cn*=1+(r-1)*rho;cc*=1+(r-1)*pi
        kN=r**hits/cn;kC=r**hits/cc
        assert kC==kN*cn/cc and kN*z["path_probability"]<=1
        out.append(dict(n=z["n"],cell=a,mask=sorted(mask),H=H,rho=rho,pi=pi,
                        native_norm=1+(r-1)*rho,CRT_norm=1+(r-1)*pi,
                        rare=low,selected_prob=p[a],native_capital=kN,CRT_capital=kC,
                        signed_native=H-rho,systematic_reaction=rho-pi))
    assert product>=path["path_probability"]
    assert B**(cut_power*lowhits)<=1/product<=path["max_inverse_probability"]
    return dict(N=N,q=q,reward=r,cut_power=cut_power,cut=cut,hits=hits,rare_clocks=lowcount,
                rare_hits=lowhits,rare_signed_selected=lowexcess,
                hit_probability_product=product,native_capital=r**hits/cn,CRT_capital=r**hits/cc,
                native_denominator=cn,CRT_denominator=cc,records=out)

def selected_work(rows,null,report,bank,path,near=4,adaptive=True,coarse=False):
    """Actual RC-05 signed score: native response + law mismatch, no omitted terms."""
    online=R.online(rows,null,report,bank,near,adaptive,coarse)
    q=bank["q"];native=shift=F();out=[]
    for z,w in zip(online["records"],path["records"]):
        assert z["n"]==w["n"] and z["a"]==w["cell"]
        p=distribution(w,q);c=z["far_counts"];m=z["m"]
        def score(a):return 2*q*R.center(c,m,q,a)
        actual=score(z["a"]);mean=sum((v*score(a) for a,v in p.items()),F())
        crt=z["comparison_mean"]+z["early_CRT"]
        selected=actual-mean;reaction=mean-crt
        assert selected+reaction==z["selected_CRT"]
        native+=selected;shift+=reaction
        out.append(dict(n=z["n"],mark=z["mark"],cell=z["a"],selected_score=actual,
                        native_mean=mean,CRT_mean=crt,selected_native=selected,
                        systematic_reaction=reaction,RC_selected=z["selected_CRT"],
                        old_far_counts=c,old_count=m,cofactor=z["cofactor"]))
    assert native+shift==online["selected_CRT"]
    return dict(native=native,reaction=shift,RC_selected=online["selected_CRT"],
                relax=online["relax"],scaled_net=online["scaled_net"],
                count=online["shot"],near=online["near"],comparison=online["comparison_mean"],
                early=online["early_CRT"],debt=online["debt"],records=out)

def actual_case(rows,null,report,bank,cut_power=1):
    h,q,start,N=report["h"],bank["q"],report["start"],report["count"]
    path=source_path(rows,start,N,h,q)
    cap=R.repeat_capital(rows,null,report,bank)
    reaction=repeat_reaction(path,[r["pre_memory"] for r in report["records"]],
                  [r["conditional_capture"] for r in cap["records"]],cap["reward"],cut_power,bank["outer"])
    assert reaction["CRT_capital"]==cap["capital"] and reaction["hits"]==report["repeat"]
    for z in path["records"][1:]:
        n=z["n"];a_prev=path["records"][n-start-1]["cell"]
        mask=report["records"][n-start]["pre_memory"]
        if any(k in z["branches"] for k in mask):
            assert a_prev in predecessor_cells(mask,q,z["t"])
    trial=repeat_reaction(path,[r["pre_memory"] for r in report["records"]],
                  [r["conditional_capture"] for r in cap["records"]],F(16),cut_power,bank["outer"])
    return dict(path=path,repeat=reaction,fixed_reward_trial=trial,work=selected_work(rows,null,report,bank,path),
                report=report)

def lock_case(rows,null,start,N,h,q,outer=None,delay=2,cut_power=1):
    """Rational finite completed-lock comparison with SAME per-clock P/Q forces."""
    end=start+N;seed=-rows[end]["raw"]/B**end
    xs=[h*(rows[n]["raw"]+B**n*seed) for n in range(start,end)]
    fs=[h*rows[n]["force"] for n in range(start+1,end)]
    assert all(abs(x)*q<1 for x in xs)
    cell=q-1 if h>0 else 0
    assert all(floor(q*(x%1))==cell for x in xs)
    path=native_path(xs,fs,q,start);seen=set();masks=[];comp=[]
    outer={cell} if outer is None else set(outer)
    for i,z in enumerate(path["records"]):
        if i>=delay and cell in outer:seen.add(cell)
        masks.append(sorted(seen))
        n=z["n"];g=R.split_local(null[n-1]["reduced_g"])[0];r=g//__import__("math").gcd(g,abs(h))
        comp.append(F(sum(R.grid_count(z["raw"],r,q,k) for k in seen),r))
        pp=rows[n]["raw"]+B**n*seed;qq=null[n-1]["original_q"]+B**n*seed
        assert pp-qq==rows[n]["raw"]-null[n-1]["original_q"]
    return dict(seed=seed,scope="same literal forces, altered seed; NOT selected zero seed",
                outer=sorted(outer),cell=cell,path=path,
                repeat=repeat_reaction(path,masks,comp,F(q,max(1,len(outer))),cut_power,outer))

def tube_bound(start,N,h,q):
    """Positive measure of coherent lock in same-force uniform initial phase comparison."""
    if h<=0 or q*h*SRC.tail_budget(start)>=1:raise ValueError("late positive h")
    end=start+N-1
    T_lo=SRC.forcing(end+1)/B
    T_hi=SRC.tail_budget(end)
    return dict(start=start,N=N,h=h,q=q,cell=q-1,
                measure_lower=h*T_lo/B**(N-1),measure_upper_for_declared_tube=h*T_hi/B**(N-1))
