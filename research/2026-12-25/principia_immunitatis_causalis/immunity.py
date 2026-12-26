"""IMMUNITATIS: causal hot-cylinder certificates, lossless attention, recurrence debt."""
from fractions import Fraction as F
from math import floor, ceil, gcd
from collections import Counter, defaultdict
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("im_ex",HERE.parent/"principia_exhaustionis_causalis/exhaustion.py")
E=importlib.util.module_from_spec(sp);sp.loader.exec_module(E)
Q,N,V,I,D,B,SRC,A=E.Q,E.N,E.V,E.I,E.D,E.B,E.SRC,E.V.A


def energy(x,w):
    return N.box_abs2(I.sum_boxes([D.scale(I.unit(B**j*x),(a,a))
                                  for j,a in enumerate(w)]))


def lipschitz(w):
    return 14*sum(a*B**j for j,a in enumerate(w))


def cell(x,q):
    return floor(q*(x%1))


def certificate(k,q,w,v):
    x=F(2*k+1,2*q);lo,hi=energy(x,w)
    radius=lipschitz(w)/(2*q)
    lo1,hi1=max(F(),lo-radius),min(F(1),hi+radius)
    return dict(k=k,center=(lo,hi),whole=(lo1,hi1),
                outer=hi1>=v,inner=lo1>=v,
                overshoot=2*radius+hi-lo)


def cover(M,L,v):
    if M<2 or L<1 or not 0<v<=1:raise ValueError("scope")
    w=V.crew_prior(M)["weights"];q=B**L
    cert=[certificate(k,q,w,v) for k in range(q)]
    outer=[c["k"] for c in cert if c["outer"]]
    inner=[c["k"] for c in cert if c["inner"]]
    assert set(inner)<=set(outer)
    margin=max(c["overshoot"] for c in cert)
    return dict(M=M,L=L,q=q,v=v,weights=w,tail=1-sum(w),
                lipschitz=lipschitz(w),margin=margin,outer=outer,inner=inner,
                beta=F(len(outer),q),certificates=cert)


def overlap(a,b):
    return max(a[0],b[0])<=min(a[1],b[1])


def shell(rows,start,count,h,bank):
    """No phase-chart source mutation; all boundary starts kept in budget."""
    if not h or h%B==0 or count<bank["M"] or len(rows)<start+count:
        raise ValueError("scope")
    M,q,w=bank["M"],bank["q"],bank["weights"]
    out=set(bank["outer"]);seen=set();pending=defaultdict(list);marks=[]
    records=[];novel=repeat=0;energy_sum=[F(),F()];true_sum=[F(),F()]
    for n in range(start,start+count):
        # Strict settlement: an earlier packet at t settles at t+M-1,
        # and can first affect routing at t+M. No current target enters mark.
        for k in pending.pop(n,[]):seen.add(k)
        a=rows[n];x=(h*a["raw"])%1;k=cell(x,q)
        assert x==(h*(a["k"]+a["theta"])/a["H"])%1
        assert k==floor(q*h*(a["k"]+a["theta"])/a["H"])%q
        pre=tuple(sorted(seen));hit=k in out;new=hit and k not in seen
        old=hit and k in seen;novel+=new;repeat+=old
        if hit:pending[n+M].append(k)
        box=energy(x,w);c=bank["certificates"][k]
        assert overlap(box,c["whole"])
        if box[0]>=bank["v"]:assert hit
        good=n+M<=start+count
        # independent exact chronology and the (larger) analytic-tail cap:
        if good:
            actual=N.box_abs2(I.sum_boxes([D.scale(I.unit(h*rows[n+j]["raw"]),(a,a))
                                           for j,a in enumerate(w)]))
            err=14*abs(h)*B**(M-1)*SRC.tail_budget(n)
            # raw trajectory drift <= b^j T_n, since P>=0 and tail is positive.
            assert overlap(actual,(max(F(),box[0]-err),min(F(1),box[1]+err)))
            for j in range(M):
                shift=rows[n+j]["raw"]-B**j*a["raw"]
                assert 0<=shift<=B**j*SRC.tail_budget(n)
            for i in (0,1):true_sum[i]+=actual[i]
        else:actual=None
        for i in (0,1):energy_sum[i]+=box[i]
        records.append(dict(n=n,H=a["H"],theta=a["theta"],k=a["k"],
                            winding=a["m"],force=a["force"],event=a["event"],
                            prime_birth=a["birth"],signed_carry=a["carry"],
                            phase=x,cell=k,canonical_energy=box,chronological_energy=actual,
                            pre_memory=pre,coarse_prior=cell(h*rows[n-1]["raw"],B),
                            candidate_hit=hit,novel=new,repeat=old,
                            settles=n+M-1,first_usable=n+M))
        marks.append(pre)
    assert novel+repeat==sum(r["candidate_hit"] for r in records)
    assert novel<=M*len(out)
    assert len(set(marks))<=len(out)+1
    tail=max(SRC.tail_budget(n) for n in range(start,start+count))
    cap=F(M-1,count)+2*bank["tail"]+14*abs(h)*B**(M-1)*tail
    return dict(start=start,count=count,h=h,M=M,q=q,beta=bank["beta"],
                missing=M-1,canonical_energy=tuple(x/count for x in energy_sum),
                true_raw_good_energy=tuple(x/count for x in true_sum),
                cyclic_energy_error=cap,novel=novel,repeat=repeat,
                novelty_cap=min(count,M*len(out)),memory_states=len(set(marks)),
                pending_at_end=dict(pending),records=records)


def transit(rows,n,r,h,q,k=None):
    if r<1:raise ValueError("positive lag")
    x=h*rows[n]["raw"];y=h*rows[n+r]["raw"]
    if k is None:k=cell(x,q)
    assert 0<=k<q
    c=h*sum((B**(r-j)*rows[n+j]["force"] for j in range(1,r+1)),F())
    assert y==B**r*x+c
    lo=floor(B**r*k+q*c);hi=ceil(B**r*(k+1)+q*c)-1
    rank=min(q,hi-lo+1);target=cell(y,q)
    contains=(target-lo)%q<rank
    if cell(x,q)==k:assert contains
    assert floor(y)==B**r*floor(x)+floor(B**r*(x%1)+c)
    return dict(n=n,r=r,h=h,q=q,cell=k,target=target,force_carry=c,
                old_winding=floor(x),new_winding=floor(y),unwrapped=(lo,hi),
                rank=rank,selected_in_aperture=contains,
                recurrence_allowed=(k-lo)%q<rank,
                old_cofactor=[rows[n][i] for i in ("H","theta","k","m")],
                new_cofactor=[rows[n+r][i] for i in ("H","theta","k","m")])


def fibre(rows,birth,n,h,bank):
    p,t=birth["p"],birth["t"];q=bank["q"];w=bank["weights"]
    assert n>=t and gcd(h*B,p)==1
    out=set(bank["outer"]);counts=Counter();known=set()
    records=[]
    for u in range(p):
        e=(birth["d"]+birth["Hprev"]*u)%p
        assert E.edit_for_digit(birth,e)==u
        phase=(h*(rows[n]["raw"]+F(pow(B,n-t,p)*u,p)))%1
        k=cell(phase,q);counts[k]+=1
        hot=k in out
        if hot:known.add(u)
        records.append(dict(u=u,e=e,k=k,outer=hot,phase=phase))
    # Shifted lattice, exact half-open interval counts within 1 of p/q.
    assert all(abs(F(counts[k],p)-F(1,q))<=F(1,p) for k in range(q))
    assert abs(F(len(known),p)-bank["beta"])<=F(len(out),p)
    return dict(t=t,p=p,n=n,h=h,actual_digit=birth["d"],
                actual_cell=records[0]["k"],selected_outer=records[0]["outer"],
                captured=len(known),comparison_fraction=F(len(known),p),
                haar_fraction=bank["beta"],grid_error=F(len(out),p),records=records)


def attention(prior,observable,masks):
    """Unnormalized survival and reversible per-step cemetery routing."""
    if sum(prior)!=1 or min(prior)<0:raise ValueError("probability")
    z=F(1);live=list(prior);p=list(prior);loss=[F()]*len(prior);steps=[]
    for indices,lam in masks:
        if not 0<=lam<=1:raise ValueError("mask strength")
        indicator=[F(int(i in indices)) for i in range(len(prior))]
        mass=A.dot(p,indicator);den=1-lam*mass
        removed=[lam*x*h for x,h in zip(live,indicator)]
        after=[x-y for x,y in zip(live,removed)]
        loss=[x+y for x,y in zip(loss,removed)]
        z1=sum(after)
        assert z1==z*den and all(x+y==r for x,y,r in zip(after,loss,prior))
        if not den:
            steps.append(dict(lam=lam,mass=mass,removed=removed,survival=F(),
                              cemetery=sum(loss),posterior=None,delta=None,
                              cold_readout=None,removed_readout=A.dot(loss,observable)))
            live=after;z=z1;p=None;break
        pp=[x/z1 for x in after]
        d=A.susceptibility(p,indicator)
        assert [x-y for x,y in zip(pp,p)]==[-lam*x/den for x in d]
        if lam<1:assert A.secant(p,indicator,-lam)==pp
        assert A.dot(pp,indicator)==(1-lam)*mass/den
        removed_readout=A.dot(loss,observable)
        assert A.dot(prior,observable)==z1*A.dot(pp,observable)+removed_readout
        steps.append(dict(lam=lam,mass=mass,removed=removed,survival=z1,
                          cemetery=sum(loss),posterior=pp,delta=[x-y for x,y in zip(pp,p)],
                          cold_readout=A.dot(pp,observable),removed_readout=removed_readout))
        p=pp;live=after;z=z1
    assert sum(loss)+z==1 and all(x+y==r for x,y,r in zip(live,loss,prior))
    assert A.dot(prior,observable)==A.dot(live,observable)+A.dot(loss,observable)
    return dict(prior=prior,original_readout=A.dot(prior,observable),live=live,
                cemetery_by_label=loss,survival=z,live_readout=A.dot(live,observable),
                cemetery_readout=A.dot(loss,observable),steps=steps)


def far_ledger(report,bank,R,adaptive=True,coarse=True):
    """PC-05 on all starts, not fresh-prime bins; frozen past-only marks."""
    if R<1:raise ValueError("positive near radius")
    q,N0=report["q"],report["count"];outer=tuple(bank["outer"])
    groups=defaultdict(list)
    for r in report["records"]:
        marks=r["pre_memory"] if adaptive else outer
        key=(marks,r["coarse_prior"] if coarse else 0)
        groups[key].append(r)
    total=F();near=F();far=F();alpha=F();var=F();hits=0
    for (mask,_),g in groups.items():
        L=len(g);cnt=Counter(r["cell"] for r in g)
        total+=F(q,N0*L)*sum(x*x for x in cnt.values())-F(L,N0)
        b=F(len(mask),q);alpha+=F(L,N0)*b;var+=F(L,N0)*b*(1-b)
        hits+=sum(r["cell"] in mask for r in g)
        for i in g:
            for j in g:
                if i["n"]==j["n"]:continue
                val=F(q,N0*L)*(int(i["cell"]==j["cell"])-F(1,q))
                if abs(i["n"]-j["n"])<=R:near+=val
                else:far+=val
    J=len(groups);diag=F((q-1)*J,N0);s=F(hits,N0)
    assert total==diag+near+far and total>=0
    assert abs(near)<=F(2*q*R*J,N0)
    assert (s-alpha)**2<=total*var
    assert hits==(report["repeat"] if adaptive else report["novel"]+report["repeat"])
    assert J<=(len(outer)+1 if adaptive else 1)*(B if coarse else 1)
    return dict(adaptive=adaptive,coarse=coarse,q=q,N=N0,R=R,J=J,
                capture=s,alpha=alpha,var=var,debt=total,diag=diag,near=near,far=far,
                scaled_far=bank["beta"]*far,scaled_near_cap=bank["beta"]*F(2*q*R*J,N0))


def word_count(b,L,bad,N0):
    """Independent finite automaton count; no random-source premise."""
    bad=set(bad);states={():1};counts=[1]
    for _ in range(N0):
        nxt=defaultdict(int)
        for key,n in states.items():
            for x in range(b):
                word=key+(x,)
                if len(word)==L and word in bad:continue
                nxt[word[-(L-1):] if L>1 else ()]+=n
        states=nxt;counts.append(sum(states.values()))
    return counts


def controls(bank):
    # Fixed hot phase is a legal mathematical negative control, not a second literal BBP source.
    k=0;assert k in bank["outer"]
    q=bank["q"];p=[F(int(i==k)) for i in range(q)]
    f=[F(int(i in bank["outer"])) for i in range(q)]
    a=attention(p,f,[({k},F(1,2)),({k},F(1))])
    assert a["steps"][0]["posterior"]==p and a["survival"]==0
    assert a["cemetery_readout"]==1 and a["steps"][-1]["posterior"] is None
    # Small forbidden-word count compared to elementary induction lower bound.
    b,L=4,3;bad=[(0,0,0)];N0=8;counts=word_count(b,L,bad,N0)
    beta=F(len(bad),b**L);lam=b*(1-2*beta)
    assert (1-2*beta)**(L-1)>=F(1,2)
    assert all(counts[i]>=lam*counts[i-1] for i in range(1,N0+1))
    return dict(lock=a,word_count=counts,word_lambda=lam)
