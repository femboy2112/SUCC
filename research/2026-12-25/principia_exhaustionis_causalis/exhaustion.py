"""EXHAUSTIONIS: source-faithful birth ledger and labelled comparison heat bank."""
from fractions import Fraction as F
from math import floor, gcd, factorial
from collections import Counter
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("ex_quiet",HERE.parent/"principia_quietis_causalis/quiet.py")
Q=importlib.util.module_from_spec(spec);spec.loader.exec_module(Q)
N,V,I,D,B,SRC=Q.N,Q.V,Q.I,Q.D,Q.B,Q.SRC


def recover(end):
    null=Q.talisman(end)
    rows=N.journal(end)
    births=[]
    for n,r in enumerate(null,1):
        s=rows[n]
        assert r["original_p"]==s["raw"]
        if n>=2:
            assert (r["H"],r["theta"],r["k"])==(s["H"],s["theta"],s["k"])
        p=2*n-1
        if n<=2 or V.factors(p)!={p:1}:continue
        old=null[n-2]
        assert r["H"]==p*old["H"] and gcd(p,old["H"])==1
        y=B*old["theta"]+old["H"]*r["gamma"]
        m=floor(y);u=y-m;d=floor(p*u)
        assert r["theta"]==p*u-d and r["k"]%p==d
        assert r["k"]==(B*p*old["k"]+p*m+d)%r["H"]
        assert s["carry"]==p*m+d
        births.append(dict(t=n,p=p,Hprev=old["H"],H=r["H"],d=d,
                           anchor=old["theta"],local_force=r["gamma"],m=m,u=u,
                           carry=p*m+d))
    return rows,null,births


def edit_for_digit(birth,e):
    p=birth["p"]
    if not 0<=e<p:raise ValueError("digit outside fibre")
    return ((e-birth["d"])*pow(birth["Hprev"],-1,p))%p


def admission(rows,null,birth,e,stop):
    t,p=birth["t"],birth["p"];u=edit_for_digit(birth,e)
    delta=F(u,p);r=null[t-1]
    assert (r["p"]+delta)-(r["q"]+delta)==r["null_force"]
    assert r["EP"]%(r["p"]+delta).denominator==0
    assert r["EQ"]%(r["q"]+delta).denominator==0
    assert r["reduced_g"]%p==0
    literal_range=0<=r["gamma"]+delta<F(1,r["g"])
    assert literal_range==(u==0)
    edited=N.journal(stop,{t:delta})
    for n in range(t,stop+1):
        a,b=rows[n],edited[n]
        shift=B**(n-t)*delta
        assert b["raw"]==a["raw"]+shift
        assert a["theta"]==b["theta"]
        assert b["m"]-a["m"]==a["H"]*shift
        assert b["k"]==(a["k"]+int(a["H"]*shift))%a["H"]
    assert edited[t]["k"]%p==e
    return dict(t=t,p=p,actual_digit=birth["d"],comparison_digit=e,u=u,
                delta=delta,local_envelopes=True,exact_null=True,
                literal_range=literal_range,through=stop,
                final_winding_delta=edited[stop]["m"]-rows[stop]["m"])


def blocks(start,count,M,births):
    if start<3 or count<1 or M<2:raise ValueError("invalid aperture")
    out=[];end=start+count
    for i,b in enumerate(births):
        t=b["t"];nxt=births[i+1]["t"] if i+1<len(births) else end
        lo=max(start,t);hi=min(end,nxt)
        if lo>=hi:continue
        good=list(range(lo,max(lo,hi-M+1)))
        out.append(dict(birth=b,lo=lo,hi=hi,length=hi-lo,good=good,
                        missing=hi-lo-len(good)))
    assert sum(x["length"] for x in out)==count
    return out


def charges(p,h,M):
    if gcd(p,B*h)!=1:raise ValueError("noninvertible character")
    return [h*pow(B,j,p)%p for j in range(M)]


def signed_support(p,h,M):
    """Integer multiplicities of signed sum residues, retaining all collisions."""
    sums=Counter({0:1})
    for c in charges(p,h,M):
        nxt=Counter()
        for r,k in sums.items():
            for s in (-1,0,1):nxt[(r+s*c)%p]+=k
        sums=nxt
    assert sum(sums.values())==3**M
    return sums


def moment_diagonal(p,h,w,r):
    """Sufficient nonalias bound; diagonal q-multinomial moment, exact rational."""
    if r>=B or r<1 or gcd(p,B*h)!=1 or p<=r*(B**(len(w)-1)):
        raise ValueError("moment separation not certified")
    # h and b^age invert modulo p; no need for an extra h factor.
    def comps(k,m):
        if m==1:yield (k,);return
        for a in range(k+1):
            for rest in comps(k-a,m-1):yield (a,)+rest
    z=F()
    for alpha in comps(r,len(w)):
        c=factorial(r)
        for a in alpha:c//=factorial(a)
        v=F(c*c)
        for x,a in zip(w,alpha):v*=x**(2*a)
        z+=v
    assert z<=factorial(r)*sum(x*x for x in w)**r
    return z


def point_energy(rows,n,t,p,h,w,u=0):
    phases=[I.unit(h*(rows[n+j]["raw"]+F(pow(B,n+j-t,p)*u,p)))
            for j in range(len(w))]
    return N.box_abs2(I.sum_boxes([D.scale(z,(a,a)) for z,a in zip(phases,w)]))


def average(boxes,denominator):
    return tuple(sum((x[i] for x in boxes),F())/denominator for i in (0,1))


def shell(rows,births,start,count,h,M):
    if not h or h%B==0:raise ValueError("primitive harmonic")
    prior=V.crew_prior(M);w=prior["weights"];a=max(w)
    assert a==w[0];d=sum(x*x for x in w);eta=1/(16*a)
    bank=blocks(start,count,M,births);reports=[];energies=[];miss=0
    for block in bank:
        b=block["birth"];p=b["p"];t=b["t"]
        good=block["good"];z=[point_energy(rows,n,t,p,h,w) for n in good]
        mean=average(z,block["length"]);miss+=block["missing"];energies+=z
        diag=F(len(good),block["length"])*d
        separated=gcd(p,B*h)==1 and p>sum(B**j for j in range(M))
        reports.append(dict(t=t,p=p,d=b["d"],lo=block["lo"],hi=block["hi"],
                            good=len(good),missing=block["missing"],
                            selected=mean,comparison_diag=diag,
                            signed=(mean[0]-diag,mean[1]-diag),
                            pressure_certified=separated))
    E=average(energies,count);rho=F(miss,count);baseline=(1-rho)*d
    err=rho+2*prior["tail"]+14*abs(h)*max(SRC.tail_budget(n) for n in range(start,start+count))
    return dict(start=start,count=count,h=h,M=M,shapes=prior["shape_count"],
                weights=w,tail=prior["tail"],max_weight=a,diagonal=d,
                eta=eta,rho=rho,selected=E,comparison_baseline=baseline,
                signed=(E[0]-baseline,E[1]-baseline),
                cyclic_carry_cap=err,D=max(b["length"] for b in bank),
                scaled_capital_before_log5=tuple(eta*x for x in E),
                all_pressure_certified=all(b["pressure_certified"] for b in reports),blocks=reports)


def fibre(rows,block,h,w):
    b=block["birth"];t,p=b["t"],b["p"]
    if not block["good"]:raise ValueError("no observable starts")
    n=block["good"][0]
    z=[point_energy(rows,n,t,p,h,w,u) for u in range(p)]
    second=average(z,p)
    fourth=average([(a*a,b*b) for a,b in z],p)
    expected=[moment_diagonal(p,h,w,r) for r in (1,2)]
    assert second[0]<=expected[0]<=second[1]
    assert fourth[0]<=expected[1]<=fourth[1]
    assert signed_support(p,h,len(w))[0]==1
    return dict(t=t,p=p,n=n,h=h,selected=z[0],comparison_second=second,
                comparison_fourth=fourth,exact_moments=expected,
                certified_hot_at_half=sum(a>=F(1,2) for a,b in z),
                possible_hot_at_half=sum(b>=F(1,2) for a,b in z),
                comparison_energy_boxes=z)


def controls():
    # Constant lock: selected u=0 retains entire coherent truncated mass despite a cold bank.
    w=V.crew_prior(3)["weights"];p=593
    z=[N.box_abs2(I.sum_boxes([D.scale(I.unit(F(B**j*u,p)),(a,a))
                              for j,a in enumerate(w)])) for u in range(p)]
    moment=moment_diagonal(p,1,w,1)
    avg=average(z,p)
    assert z[0][0]<=sum(w)**2<=z[0][1] and avg[0]<=moment<=avg[1]
    # p=17 implies b^2=1; alias makes the independent diagonal invalid.
    c=charges(17,1,3);assert c[0]==c[2]
    alias=sum(sum(w[j] for j,a in enumerate(c) if a==r)**2 for r in set(c))
    assert alias>moment and signed_support(17,1,3)[0]>1
    return dict(lock_p=p,lock_selected=sum(w)**2,lock_comparison=moment,
                lock_mean_box=avg,alias_p=17,alias_charges=c,alias_energy=alias,
                alias_naive_diagonal=moment)
