"""RECURRENTIAE: exact causal collision-energy flow, local CRT forcing and chart jumps."""
from fractions import Fraction as F
from math import floor, ceil, gcd, isqrt, prod
from collections import Counter, defaultdict
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("re_im",HERE.parent/"principia_immunitatis_causalis/immunity.py")
IM=importlib.util.module_from_spec(sp);sp.loader.exec_module(IM)
E,Q,N,V,B,SRC=IM.E,IM.Q,IM.N,IM.V,IM.B,IM.SRC


def harmonic(n):
    return sum((F(1,k) for k in range(1,n+1)),F())


def mark(row,adaptive=True,coarse=False,outer=()):
    return (row["pre_memory"] if adaptive else tuple(outer),row["coarse_prior"] if coarse else 0)


def center(counts,m,q,a):
    return (F(counts.get(a,0),m)-F(sum(counts.values()),m*q)) if m else F()


def state_energy(counts,m,q):
    return F(q,m)*sum(x*x for x in counts.values())-m if m else F()


def grid_count(x,r,q,a):
    """Half-open cells on a shifted r-grid; x can include integer winding."""
    lo=ceil(r*(F(a,q)-x));hi=ceil(r*(F(a+1,q)-x))
    return hi-lo


def grid_mean(counts,m,q,x,g,h):
    """Uniform comparison offset u/g; effective grid g/gcd(g,h)."""
    if not m:return F()
    r=g//gcd(g,abs(h))
    return sum((F(c,m)*(F(grid_count(x,r,q,a),r)-F(1,q))
                for a,c in counts.items()),F())


def split_local(g):
    """Whole prime powers, canonical ascending order; retain a >=sqrt(g) grid."""
    if g<1:raise ValueError("positive conductor")
    powers=[p**a for p,a in sorted(V.factors(g).items())]
    r=1
    for u in powers:
        if r*r>=g:break
        r*=u
    c=g//r
    assert r*c==g and gcd(r,c)==1 and r*r>=g
    return r,c,powers


def primary_split(row,r):
    """Extend primes of r to full prime-power factors of historical H."""
    H,k=row["H"],row["k"];a=1;c=H
    for p in V.factors(r):
        while c%p==0:a*=p;c//=p
    assert a*c==H and gcd(a,c)==1 and a%r==0
    u=(k*pow(c,-1,a))%a if a>1 else 0
    v=(k*pow(a,-1,c))%c if c>1 else 0
    raw=F(u,a)+F(v,c)
    carry=raw-F(k,H)
    assert carry.denominator==1
    assert (raw+row["theta"]/H)%1==row["raw"]%1
    return dict(A=a,C=c,primary=u,complement=v,crt_wrap=int(carry),
                anchor=row["theta"]/H,full_winding=row["m"]//H)


def local_crt(rows,null,n,j):
    """Freeze selected complementary local coordinates; vary only retained R."""
    row=rows[n];z=null[n-1];g=z["reduced_g"];r,c,powers=split_local(g)
    if not 0<=j<r:raise ValueError("retained offset")
    u=c*j;delta=F(j,r);assert delta==F(u,g)
    p0,q0=z["p"],z["q"]
    assert (p0+delta)-(q0+delta)==z["null_force"]
    assert p0.denominator%(p0+delta).denominator==0
    assert q0.denominator%(q0+delta).denominator==0
    exact=0<=z["gamma"]+delta<F(1,z["g"]);assert exact==(j==0)
    shift=row["H"]*delta;assert shift.denominator==1
    newm=row["m"]+int(shift);newk=newm%row["H"]
    new=dict(row,raw=row["raw"]+delta,m=newm,k=newk)
    assert row["H"]*new["raw"]==newm+row["theta"]
    old=primary_split(row,r);after=primary_split(new,r)
    assert old["complement"]==after["complement"] and old["anchor"]==after["anchor"]
    assert after["primary"]==(old["primary"]+old["A"]*j//r)%old["A"]
    assert old["A"]%r==0
    assert (new["raw"]-row["raw"])==delta
    # Exact lift and quotient; actual anchor source not substituted by fictitious source.
    return dict(n=n,g=z["g"],reduced_g=g,retained=r,complement_local=c,powers=powers,
                j=j,u=u,u_mod_retained=u%r,u_mod_complement=u%c,delta=delta,
                literal=exact,old=old,new=after,old_m=row["m"],new_m=newm,
                old_k=row["k"],new_k=newk,old_theta=row["theta"],new_theta=new["theta"],
                coil_shift=int(shift),edited_rails=(p0+delta,q0+delta))


def pressure_step(A0,A1,n,beta0,beta1):
    """Exact product rule for fixed chart, changing multiplier; n past starts."""
    if n<1 or beta0<=0 or beta1<0:raise ValueError("scope")
    y0=beta0*A0/n;y1=beta1*A1/(n+1)
    source=beta1*(A1-A0)/(n+1)
    adv=beta1/beta0*F(n,n+1)*y0
    assert y1==adv+source
    return dict(y0=y0,y1=y1,transport=adv,source=source,
                aperture_step=(beta1-beta0)*A0/n,
                dilution=-beta1*A0/(n*(n+1)))


def online(rows,null,report,bank,near_radius,adaptive=True,coarse=False):
    """Exact chronological all-clock drift; only previous targets enter predictor."""
    q=bank["q"];h=report["h"];beta=bank["beta"];total=F()
    histories=defaultdict(list);counts=defaultdict(Counter);out=[]
    relax=shot=near=fullmean=early=source=F()
    for r in report["records"]:
        n=r["n"];a=r["cell"];w=mark(r,adaptive,coarse,bank["outer"])
        hist=histories[w];cnt=counts[w];m=len(hist)
        prior=state_energy(cnt,m,q)
        d=center(cnt,m,q,a)
        p_a=F(cnt[a],m) if m else F(1,q)
        psq=F(sum(x*x for x in cnt.values()),m*m) if m else F(1,q)
        damping=q*psq-1
        finite=F(q,m+1)*(1-2*p_a+psq)
        assert 0<=finite<=F(2*q,m+1) and damping>=0
        fcnt=Counter(b for i,b in hist if n-i>near_radius)
        nd=2*q*(d-center(fcnt,m,q,a));assert abs(nd)<=F(2*q*near_radius,max(1,m))
        g=null[n-1]["reduced_g"];ret,comp,powers=split_local(g)
        x=r["phase"];assert a==IM.cell(x,q) and x==(h*rows[n]["raw"])%1
        f0=grid_mean(fcnt,m,q,x,g,h);f1=grid_mean(fcnt,m,q,x,ret,h)
        grid_full=g//gcd(g,abs(h));grid_ret=ret//gcd(ret,abs(h))
        assert abs(f0)<=F(2,grid_full) and abs(f1)<=F(2,grid_ret)
        full=2*q*f0;pre=2*q*(f1-f0)
        unresolved=2*q*(center(fcnt,m,q,a)-f1)
        signed=2*q*d
        delta=-damping+finite+nd+full+pre+unresolved
        assert delta==-damping+finite+signed
        cnt[a]+=1;hist.append((n,a))
        after=state_energy(cnt,m+1,q)
        assert after-prior==delta
        old=total;total+=delta;assert total>=0
        relax+=damping;shot+=finite;near+=nd;fullmean+=full;early+=pre;source+=unresolved
        assert total+relax==shot+near+fullmean+early+source
        out.append(dict(n=n,a=a,mark=w,m=m,far_counts=dict(fcnt),old_mass=old,
                        new_mass=total,local_damping=damping,shot=finite,
                        near=nd,comparison_mean=full,early_CRT=pre,
                        selected_CRT=unresolved,selected_signed=signed,
                        g=g,retained=ret,complement=comp,powers=powers,
                        effective_grid=grid_full,effective_retained=grid_ret,
                        phase=x,cofactor=[r[k] for k in ("H","theta","k","winding","signed_carry")]))
    count=len(out);J=len(histories);debt=total/count
    parent=IM.far_ledger(report,bank,near_radius,adaptive,coarse)
    assert parent["debt"]==debt and parent["J"]==J
    assert shot<=2*q*J*harmonic(count)
    assert abs(near)<=2*q*near_radius*J*harmonic(count)
    if count>1 and beta:
        pp=pressure_step(out[-2]["new_mass"],total,count-1,beta,beta)
        assert pp["y1"]==beta*debt
    return dict(q=q,h=h,N=count,beta=beta,J=J,R=near_radius,adaptive=adaptive,coarse=coarse,
                debt=debt,parent_far=parent["far"],relax=relax,shot=shot,near=near,
                comparison_mean=fullmean,early_CRT=early,selected_CRT=source,
                scaled_debt=beta*debt,scaled_net=beta*(source-relax)/count,
                retained_nontrivial_complement=sum(r["complement"]>1 for r in out),
                records=out)


def direct_grid_check(record,q,h):
    counts=record["far_counts"];m=record["m"];x=record["phase"]
    out=[]
    for g in (record["g"],record["retained"]):
        # Enumerate the actual local comparison parameter, not independent digits.
        cells=Counter(IM.cell(x+F(h*u,g),q) for u in range(g))
        r=g//gcd(g,abs(h))
        assert all(v==grid_count(x,r,q,a)*g//r for a,v in cells.items())
        assert sum(cells.values())==g
        # Validate zero-count cells too; integer endpoint count.
        assert all(cells.get(a,0)==grid_count(x,r,q,a)*g//r for a in range(q))
        mean=sum((F(v,g)*center(counts,m,q,a) for a,v in cells.items()),F())
        assert mean==grid_mean(counts,m,q,x,g,h)
        out.append(dict(g=g,effective=r,mean=mean,cells=dict(cells)))
    return dict(n=record["n"],m=m,grids=out)


def table_energy(labels,marks,q):
    groups=defaultdict(Counter)
    for a,w in zip(labels,marks):groups[w][a]+=1
    return sum((state_energy(c,sum(c.values()),q) for c in groups.values()),F())/len(labels)


def mark_refinement_norm(labels,marks,refined,q):
    parent=defaultdict(Counter);children=defaultdict(Counter);link={}
    for a,w,z in zip(labels,marks,refined):
        assert z not in link or link[z]==w
        link[z]=w;parent[w][a]+=1;children[z][a]+=1
    zsum=F()
    for z,c in children.items():
        p=parent[link[z]];n=sum(c.values());m=sum(p.values())
        zsum+=F(q*n,len(labels))*sum((F(c.get(k,0),n)-F(v,m))**2 for k,v in p.items())
    return zsum


def chart_jump(old,new,old_bank,new_bank,coarse=False):
    assert len(old["records"])==len(new["records"])
    q,Q0=old["q"],new["q"];b=Q0//q
    assert Q0==q*b and b>=1
    a=[r["cell"] for r in old["records"]];g=[r["cell"] for r in new["records"]]
    assert [x//b for x in g]==a
    w=[mark(r,True,coarse,old_bank["outer"]) for r in old["records"]]
    v=[mark(r,True,coarse,new_bank["outer"]) for r in new["records"]]
    joint=list(zip(w,v))
    d0=table_energy(a,w,q);d1=table_energy(g,w,Q0)
    both=table_energy(g,joint,Q0);d2=table_energy(g,v,Q0)
    grid=d1-d0;markadd=both-d1;markremove=both-d2
    assert min(grid,markadd,markremove)>=0 and d2-d0==grid+markadd-markremove
    assert markadd==mark_refinement_norm(g,w,joint,Q0)
    assert markremove==mark_refinement_norm(g,v,joint,Q0)
    # Independent within-parent-bin refinement norm, including zero child cells.
    groups=defaultdict(Counter)
    for k,z in zip(g,w):groups[z][k]+=1
    norm=F()
    for c in groups.values():
        m=sum(c.values());parents=Counter()
        for k,n in c.items():parents[k//b]+=n
        norm+=F(m*Q0,len(g))*sum((F(c.get(k,0),m)-F(parents[k//b],m*b))**2
                               for k in range(Q0) if k//b in parents)
    assert norm==grid
    beta0,beta1=old_bank["beta"],new_bank["beta"]
    exact=beta1*d2-beta0*d0
    assert exact==(beta1-beta0)*d0+beta1*(grid+markadd-markremove)
    return dict(q=q,Q=Q0,N=len(a),old=d0,new=d2,grid=grid,mark_add=markadd,
                mark_remove=markremove,beta0=beta0,beta1=beta1,total_jump=exact,
                aperture_jump=(beta1-beta0)*d0)


def repeat_capital(rows,null,report,bank,rho=None):
    """Direct causal hit likelihood; comparison martingale evaluated at selected zero offsets."""
    q=bank["q"];h=report["h"];beta=bank["beta"];N0=report["count"]
    retained=[split_local(null[r["n"]-1]["reduced_g"])[0] for r in report["records"]]
    effective=[a//gcd(a,abs(h)) for a in retained]
    bound=min(F(1),beta+F(len(bank["outer"]),min(effective)))
    if rho is None:rho=1/bound if bound else F(1)
    rho=F(rho)
    if rho<1:raise ValueError("positive reward")
    capital=F(1);denom=F(1);hits=0;probs=F();out=[]
    for r,g,t in zip(report["records"],retained,effective):
        w=r["pre_memory"];x=r["phase"];hit=int(r["cell"] in w)
        assert hit==int(r["repeat"]) and set(w)<=set(bank["outer"])
        p=F(sum(grid_count(x,t,q,k) for k in w),t)
        assert 0<=p<=bound and abs(p-F(len(w),q))<=F(len(w),t)
        cost=1+p*(rho-1)
        # The two comparison outcomes settle to exact unit expectation.
        assert (p*rho+(1-p))/cost==1
        step=rho**hit/cost;capital*=step;denom*=cost;hits+=hit;probs+=p
        assert capital==rho**hits/denom
        if bound and rho==1/bound:assert cost<=2
        out.append(dict(n=r["n"],mark_size=len(w),selected_hit=hit,grid=g,effective=t,
                        conditional_capture=p,conditional_cost=cost,capital=capital))
    assert hits==report["repeat"]
    return dict(N=N0,beta=beta,upper_capture=bound,reward=rho,hits=hits,
                selected_count=F(hits,N0),comparison_capture_mean=probs/N0,
                signed_selected_excess=F(hits,N0)-probs/N0,
                capital=capital,denominator=denom,records=out)


def control(q=256,g=1009,N0=64):
    """Synthetic constant hot target; not a second literal Talisman."""
    cnt=Counter();total=relax=source=shot=mean=F();x=F()
    for m in range(N0):
        d=center(cnt,m,q,0);old=state_energy(cnt,m,q)
        psq=F(1) if m else F(1,q);pa=psq
        damping=q*psq-1;j=F(q,m+1)*(1-2*pa+psq)
        mu=grid_mean(cnt,m,q,x,g,1)
        selected=2*q*(d-mu)
        cnt[0]+=1
        delta=state_energy(cnt,m+1,q)-old
        assert delta==-damping+j+2*q*mu+selected
        total+=delta;relax+=damping;source+=selected;shot+=j;mean+=2*q*mu
    assert total==N0*(q-1) and total+relax==source+shot+mean
    return dict(q=q,g=g,N=N0,debt=total/N0,relax=relax,selected=source,shot=shot,
                mean=mean,aperture=F(1,isqrt(q)),weighted_debt=F(total,N0*isqrt(q)))
