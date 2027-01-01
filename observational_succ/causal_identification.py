"""Finite lawful epistemic operation acquisition; exact rank, costs, carry.

A declared instrument library is not permission to perform an arbitrary
operation. All experiment spans here require a total deterministic menu.
"""
from fractions import Fraction as Q
from heapq import heappush, heappop
from itertools import combinations, count, product
from collections import defaultdict

from observational_succ.causal_bayes import exact, law, innovation, advance, target_law, norm2
from observational_succ.likelihood_geometry import experiment_geometry, _rref, _pull, path_indicator
from observational_succ.noncommuting_proof_transport import FiniteCarrier, Instrument
from observational_succ.cucc import word_map, word_seed, actual_word, residue
from observational_succ.ascensio_observers import gamma
from observational_succ.talisman_existential import convolution
from observational_succ.talisman_entanglement import nat_address, decode_address


def dot(x,y):
    if len(x)!=len(y):raise ValueError("coordinate mismatch")
    return sum((a*b for a,b in zip(x,y)),Q(0))


def rank(rows,n):
    return len(_rref(rows,n)[1])


def coordinates(basis,g):
    """Unique coordinates in an independent row basis or a typed nonfactor."""
    g=tuple(map(exact,g)); b=tuple(tuple(map(exact,r)) for r in basis)
    k=len(b);n=len(g)
    if any(len(r)!=n for r in b) or rank(b,n)!=k:
        raise ValueError("independent common rows required")
    if not k:return () if not any(g) else None
    # Solve B^T c=g, retaining zero rows to detect inconsistency.
    a=[list(r)+[y] for r,y in zip(zip(*b),g)]
    for j in range(k):
        i=next(i for i in range(j,n) if a[i][j])
        a[i],a[j]=a[j],a[i];t=a[j][j];a[j]=[x/t for x in a[j]]
        for i in range(n):
            if i!=j and a[i][j]:
                t=a[i][j];a[i]=[x-t*y for x,y in zip(a[i],a[j])]
    if any(r[-1] for r in a[k:]):return None
    c=tuple(r[-1] for r in a[:k])
    assert tuple(sum(c[i]*b[i][j] for i in range(k)) for j in range(n))==g
    return c


def cost_geometry(field,costs,budget=None):
    """Least-cost causal word basis. Each event cost is additive,
    nonnegative and state-independent. Budget is PER experiment, not
    a total statistical-sampling budget. Heap pruning is span exact."""
    if not isinstance(field,FiniteCarrier) or any(not all(a.enabled) for a in field.actions):
        raise ValueError("total native menu required")
    if set(costs)!={a.name for a in field.actions}:raise ValueError("complete cost schedule")
    costs={a:exact(c) for a,c in costs.items()}
    if min(costs.values())<0:raise ValueError("nonnegative costs required")
    if budget is not None:
        budget=exact(budget)
        if budget<0:raise ValueError("nonnegative budget")
    n=field.count; serial=count(); heap=[]; accepted=[]; ledger=[]
    heappush(heap,(Q(0),0,next(serial),(),(Q(1),)*n))
    while heap:
        c,_,_,path,row=heappop(heap)
        if budget is not None and c>budget:break
        prev=tuple(x["row"] for x in accepted)
        coeff=coordinates(prev,row)
        add=coeff is None
        item=dict(cost=c,path=path,row=row,added=add,dependence=coeff)
        ledger.append(item)
        if not add:continue
        accepted.append(item)
        assert path_indicator(field,path)==row
        for a in field.actions:
            for o in sorted(set(a.outputs)):
                w=((a.name,o),)+path
                heappush(heap,(c+costs[a.name],len(w),next(serial),w,_pull(a,o,row)))
    return dict(field=field,costs=costs,budget=budget,basis=tuple(accepted),
                rank=len(accepted),ledger=tuple(ledger))


def target_birth(geometry,target):
    """First filtration cost at which the target EXPECTATION factors.
    Not a single-run answer/proof or joint experimental sample price."""
    t=tuple(map(exact,target));b=geometry["basis"]
    if len(t)!=geometry["field"].count:raise ValueError("wrong target domain")
    for i in range(1,len(b)+1):
        c=coordinates(tuple(x["row"] for x in b[:i]),t)
        if c is not None:return dict(cost=b[i-1]["cost"],coefficients=c,events=b[:i],target=t)
    return dict(cost=None,coefficients=None,events=(),target=t)


def grant(field,extras):
    """State-preserving MENU grant; effect/legality of instruments comes
    from declared external library, not inferred from rank."""
    return FiniteCarrier(field.count,field.actions+tuple(extras),field.source_id,field.basis_id)


def acquisition(old,new):
    """Exact quotient rank via restriction to old null directions;
    produce full-support rival law pair for each separating witness."""
    if (old.count,old.source_id,old.basis_id)!=(new.count,new.source_id,new.basis_id):
        raise ValueError("common marked carrier required")
    if any(a not in new.actions for a in old.actions):
        raise ValueError("not a monotone menu extension")
    a,b=experiment_geometry(old),experiment_geometry(new);n=old.count
    residual=[]; restrictions=[]
    u=(Q(1,n),)*n
    for w,r in b["basis"]:
        rr=tuple(dot(r,v) for v in a["null"])
        if rank(restrictions+[rr],len(a["null"]))==len(restrictions):continue
        restrictions.append(rr)
        v=next(v for v,z in zip(a["null"],rr) if z)
        eps=Q(1,n)/(2*max(abs(x) for x in v))
        p=tuple(x+eps*y for x,y in zip(u,v));q=tuple(x-eps*y for x,y in zip(u,v))
        assert all(p) and all(q) and all(dot(p,s)==dot(q,s) for _,s in a["basis"])
        assert dot(p,r)!=dot(q,r)
        residual.append(dict(path=w,row=r,restriction=rr,null_direction=v,
                             plus=p,minus=q,predictions=(dot(p,r),dot(q,r)),
                             signed_current=innovation(q,p)))
    assert len(restrictions)==b["rank"]-a["rank"]
    return dict(old=a,new=b,gain=len(residual),witnesses=tuple(residual),
                remaining_null=b["null"])


def macro(field,name,path):
    """Paid macro emits the COMPLETE externally observed transcript.
    Compilation does not open a hidden read of states or of carry."""
    path=tuple(path)
    if not path or any(not all(field.action(a).enabled) for a in path):
        raise ValueError("nonempty total composed path required")
    rows=[]
    for s in range(field.count):
        tr=field.run(s,path)
        rows.append((s,tr.observed_values,tr.terminal_state,tr))
    labels=tuple(sorted({r[1] for r in rows}))
    action=Instrument(name,tuple(labels.index(r[1]) for r in rows),
                      tuple(r[2] for r in rows),(True,)*field.count)
    return dict(instrument=action,labels=labels,rows=tuple(rows),path=path)


def acquisition_plan(field,belief,target,library,use_cost,grant_cost,depth):
    """Finite Bellman policy: buy a declared state-preserving menu grant
    (one step), use an unlocked instrument, or stop. Preserve candidates
    and all marked branches. Not an implementation of instrument invention."""
    library=tuple(library); names={a.name for a in field.actions+library}
    if len(names)!=len(field.actions)+len(library) or set(use_cost)!=names or set(grant_cost)!={a.name for a in library}:
        raise ValueError("distinct complete library/cost schedule")
    if type(depth) is not int or not 0<=depth<=5:raise ValueError("finite reference horizon 0..5")
    if any(not all(a.enabled) for a in field.actions+library):
        raise ValueError("total declared access required")
    for a in library:a.validate(field.count)
    use={k:exact(v) for k,v in use_cost.items()};buy={k:exact(v) for k,v in grant_cost.items()}
    if any(v<0 for v in (*use.values(),*buy.values())):raise ValueError("negative price")
    if len(target)!=field.count:raise ValueError("complete target")
    def rec(f,b,unavailable,d):
        p=target_law(b,target);stop=1-norm2(p)
        best=stop;choice=("stop",None);opts=[]
        if d:
            for a in unavailable:
                remaining=tuple(x for x in unavailable if x.name!=a.name)
                child=rec(grant(f,(a,)),b,remaining,d-1)
                val=buy[a.name]+child["value"]
                opts.append(dict(kind="grant",name=a.name,cost=buy[a.name],value=val,child=child))
                if val<best:best=val;choice=("grant",a.name)
            for a in f.actions:
                receipt=advance(f,b,a.name); children=[]
                val=use[a.name]
                for row in receipt["branches"]:
                    if row["mass"]:
                        child=rec(f,row["posterior"],unavailable,d-1)
                        val+=row["mass"]*child["value"]
                        children.append(dict(outcome=row["outcome"],mass=row["mass"],
                           innovation=innovation(p,target_law(row["posterior"],target)),child=child))
                    else:children.append(dict(outcome=row["outcome"],mass=0,child=None))
                opts.append(dict(kind="use",name=a.name,cost=use[a.name],value=val,
                                 receipt=receipt,children=tuple(children)))
                if val<best:best=val;choice=("use",a.name)
        return dict(value=best,choice=choice,p=p,stop=stop,options=tuple(opts),
                    menu=tuple(a.name for a in f.actions),public=b.public,depth=d)
    return rec(field,belief,library,depth)


def offset_rail(word):
    """Native affine chronological numerator C_j = 3 C_(j-1)+2^K_(j-1).
    Rate 3 is derived from the actual accelerated Collatz affine map."""
    w=tuple(word)
    if not w or any(type(a) is not int or a<1 for a in w):raise ValueError("positive paid word")
    K=[0]
    for a in w:K.append(K[-1]+a)
    impulses=tuple(2**k for k in K[:-1])
    c=gamma(impulses,1,3)
    assert gamma(c,-1,3)==impulses
    # J*0 additive exponent rail: preserve prefix contribution and full journal;
    # actual numerator uses 3^remaining * 2^prefix, not folded exponent alone.
    rails=[]; running=((0,Q(1)),)
    for j,a in enumerate(w):
        new,journal=convolution(running,((a,Q(1)),))
        rails.append(dict(mark=nat_address((27,j,K[j],a)),prior=running,impulse=a,
                          next=new,journal=journal,offset_impulse=impulses[j],offset=c[j]))
        running=new
    A=word_map(w);C=int(c[-1]);assert A.offset*2**K[-1]==C
    return dict(word=w,K=tuple(K),impulses=impulses,offsets=c,C=C,affine=A,
                seed=word_seed(w),rails=tuple(rails))


def decode_offset(m,K,C,D):
    """Decode exact word from C mod 2^D, with D>=K-1 in nontrivial
    fixed (m,K) class. More precision allowed. Never fabricate a missing
    prefix when outside the proved sufficient aperture."""
    if any(type(x) is not int for x in (m,K,C,D)) or not 1<=m<=K or D<0:
        raise ValueError("invalid finite aperture")
    if m==1 or K==m:
        w=(K,) if m==1 else (1,)*m
        if offset_rail(w)["C"]%2**D!=C%2**D:raise ValueError("inconsistent offset")
        return w
    if D<K-1:raise ValueError("unpaid uniform sufficient aperture")
    mod=2**D; r=C%mod
    prefixes=[0]
    for i in range(m-1):
        r=(r-3**(m-1-i)*2**prefixes[-1])%mod
        if not r:
            # At precision K-1, only possible hidden final prefix is K-1.
            if i==m-2 and D==K-1 and prefixes[-1]<K-1:
                prefixes.append(K-1);break
            raise ValueError("missing prefix in paid aperture")
        k=(r&-r).bit_length()-1
        if not prefixes[-1]<k<K:raise ValueError("invalid ordered prefix")
        prefixes.append(k)
    prefixes.append(K)
    w=tuple(b-a for a,b in zip(prefixes,prefixes[1:]))
    if offset_rail(w)["C"]%mod!=C%mod:raise ValueError("offset certificate mismatch")
    return w


def separating_precision(w,z):
    """Fixed class earliest differing prefix; valuation of C difference."""
    a,b=offset_rail(w),offset_rail(z)
    if len(w)!=len(z) or a["K"][-1]!=b["K"][-1] or tuple(w)==tuple(z):
        raise ValueError("distinct words in one fixed class")
    j=next(i for i,(x,y) in enumerate(zip(a["K"],b["K"])) if x!=y)
    k=min(a["K"][j],b["K"][j]);diff=abs(a["C"]-b["C"])
    assert (diff&-diff).bit_length()-1==k
    return dict(first_prefix=j,valuation=k,precision=k+1,delta=a["C"]-b["C"],
                left=a,right=b)


def static_partition(rows,features,weights=None):
    """Offline target-discrimination audit on complete marked static table.
    Rows: (mark, feature_values, binary_target); no target used to form cells.
    For nonuniform weights, exact weighted Gini. Pair mass != proof."""
    rows=tuple(rows);features=tuple(features)
    if not rows or len({r[0] for r in rows})!=len(rows):raise ValueError("unique full marks")
    if any(type(i) is not int or i<0 for i in features) or len(set(features))!=len(features):
        raise ValueError("distinct feature indices")
    if any(t not in (0,1) or any(i>=len(v) for i in features) for _,v,t in rows):
        raise ValueError("malformed feature/target")
    p=law(weights if weights is not None else (Q(1,len(rows)),)*len(rows))
    if len(p)!=len(rows):raise ValueError("complete weights")
    groups=defaultdict(list)
    for (w,v,t),a in zip(rows,p):groups[tuple(v[i] for i in features)].append((w,t,a))
    cells=[];risk=Q(0)
    for key,group in sorted(groups.items(),key=lambda a:repr(a[0])):
        mass=sum(x[2] for x in group);r=tuple(sum(x[2] for x in group if x[1]==t)/mass for t in (0,1)) if mass else None
        if mass:risk+=mass*(1-norm2(r))
        cells.append(dict(key=key,rows=tuple(group),mass=mass,posterior=r,
                          support=tuple(sorted({x[1] for x in group}))))
    return dict(features=features,rows=rows,weights=p,cells=tuple(cells),rank=len(cells),risk=risk,
                proof=all(len(c["support"])==1 for c in cells))


def static_select(rows,base,candidates,cost,budget):
    """Exact bounded subset scan; select on TRAIN only. Cost is declared
    marginal acquisition price, not measured runtime."""
    base=tuple(base); candidates=tuple(candidates)
    if len(candidates)>10 or len(set(base+candidates))!=len(base+candidates) or set(cost)!=set(candidates):
        raise ValueError("bounded disjoint feature library")
    cost={i:exact(x) for i,x in cost.items()};budget=exact(budget)
    if any(x<0 for x in cost.values()) or budget<0:raise ValueError("nonnegative budget")
    choices=[]
    for n in range(len(candidates)+1):
        for c in combinations(candidates,n):
            price=sum((cost[i] for i in c),Q(0))
            if price>budget:continue
            p=static_partition(rows,base+c)
            choices.append(dict(extra=c,price=price,objective=p["risk"]+price,partition=p))
    best=min(choices,key=lambda x:(x["objective"],x["price"],x["extra"]))
    return dict(best=best,choices=tuple(choices),budget=budget,cost=cost)


def frozen_transfer(train,test):
    """Evaluate frozen posterior table on distinct marks, reporting abstention."""
    if set(r[0] for r in train["rows"])&set(r[0] for r in test["rows"]):
        raise ValueError("train/holdout occurrence overlap")
    if train["features"]!=test["features"]:raise ValueError("wrong chart")
    head={c["key"]:c["posterior"] for c in train["cells"]}
    rows=[];missing=[]
    for w,v,t in test["rows"]:
        k=tuple(v[i] for i in test["features"]);r=head.get(k)
        if r is None:missing.append((w,k,t));continue
        rows.append((w,k,t,r,sum((x-int(i==t))**2 for i,x in enumerate(r))))
    return dict(scored=tuple(rows),unpaid=tuple(missing),coverage=Q(len(rows),len(test["rows"])),
                mean=sum(r[-1] for r in rows)/len(rows) if rows else None)
