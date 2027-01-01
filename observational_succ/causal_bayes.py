"""Marked Bayesian disintegration, causal transport and information budgets.

Finite, exact rational laws; a declared law never authenticates its source.
The full marked correspondence is retained separately from each marginal.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import prod
from collections import defaultdict

from observational_succ.cucc import Context, CouplingSheet
from observational_succ.ascensio_observers import gamma
from observational_succ.talisman_existential import convolution, difference, current_energy, capacity
from observational_succ.talisman_entanglement import nat_address, decode_address
from observational_succ.noncommuting_proof_transport import FiniteCarrier


def exact(x):
    if type(x) not in (int, Q):
        raise ValueError("exact rational weight required")
    return Q(x)


def law(p):
    p = tuple(map(exact, p))
    if not p or min(p) < 0 or sum(p) != 1:
        raise ValueError("normalized finite law required")
    return p


def kernel(k):
    k = tuple(map(law, k))
    if not k or len({len(r) for r in k}) != 1:
        raise ValueError("rectangular nonempty kernel required")
    return k


def push(p, k):
    p, k = law(p), kernel(k)
    if len(p) != len(k):
        raise ValueError("source dimension mismatch")
    return tuple(sum(a*b for a, b in zip(p, c)) for c in zip(*k))


def compose(k, l):
    k, l = kernel(k), kernel(l)
    return tuple(push(r, l) for r in k)


def reverse(p, k):
    """Bayesian dagger relative to p. Null output fibres have no inverse row."""
    p, k = law(p), kernel(k)
    q = push(p, k)
    return tuple(tuple(p[i]*k[i][j]/b for i in range(len(p))) if b else None
                 for j, b in enumerate(q))


def fisher(p, k, v):
    """Fixed-support tangent; exact metric cleavage via conditional scores."""
    p, k = law(p), kernel(k)
    q = push(p, k)
    v = tuple(map(exact, v))
    if len(v) != len(p) or sum(v) or any(a == 0 and b for a,b in zip(p,v)):
        raise ValueError("tangent must remain on fixed support")
    w = tuple(sum(a*b for a,b in zip(v,c)) for c in zip(*k))
    s = tuple(b/a if a else Q(0) for a,b in zip(p,v))
    t = tuple(b/a if a else Q(0) for a,b in zip(q,w))
    j = tuple(tuple(a*b for b in r) for a,r in zip(p,k))
    inp = sum(b*b/a for a,b in zip(p,v) if a)
    out = sum(b*b/a for a,b in zip(q,w) if a)
    fibre = tuple(sum(j[i][h]*(s[i]-t[h])**2 for i in range(len(p)))
                  for h in range(len(q)))
    rb = reverse(p,k)
    dr = tuple(tuple(a*(s[i]-t[h]) for i,a in enumerate(r)) if r is not None
               else None for h,r in enumerate(rb))
    posterior_metric = sum(q[h]*sum(b*b/a for a,b in zip(r,dr[h]) if a)
                           for h,r in enumerate(rb) if r is not None)
    assert inp == out + sum(fibre) == out + posterior_metric
    return dict(prior=p,kernel=k,tangent=v,joint=j,predictive=q,
                input=inp,output=out,fibres=fibre,posterior_metric=posterior_metric,
                scores=s,output_scores=t,reverse=rb,posterior_tangents=dr)


def sheet_bayes(sheet, weights):
    """Disintegrate the native source-marked CUCC sheet in both directions.
    Keep the complete source table and law, including zero-weight worlds."""
    joint=sheet.joint(sheet.context,weights)
    p,q=sheet.signed_marginals(joint)
    forward=tuple((s,f,v/p[s] if p[s] else None) for (s,f),v in joint.items())
    backward=tuple((f,s,v/q[f] if q[f] else None) for (s,f),v in joint.items())
    # Preserve order independently of native frozenset/hash iteration.
    order=lambda row: repr(row[:2])
    return dict(sheet=sheet,mark_law=tuple((w,exact(weights[w])) for w,_,_ in sheet.rows),
                joint=tuple(sorted(((s,f,v) for (s,f),v in joint.items()),key=order)),
                succ=tuple(sorted(p.items(),key=repr)),fucc=tuple(sorted(q.items(),key=repr)),
                forward=tuple(sorted(forward,key=order)),backward=tuple(sorted(backward,key=order)))

def sufficiency(p,k,groups):
    """For this full-support p, posterior equality within coarse fibres iff
    the grouping is sufficient for every full-support prior for this kernel."""
    p,k=law(p),kernel(k)
    if len(groups)!=len(k[0]):
        raise ValueError("one coarse label per output")
    rb=reverse(p,k)
    witnesses=tuple((i,j,rb[i],rb[j]) for i in range(len(groups))
                    for j in range(i) if groups[i]==groups[j] and
                    rb[i] is not None and rb[j] is not None and rb[i]!=rb[j])
    return dict(sufficient=not witnesses,universal_on_declared_rows=all(p) and not witnesses,
                mismatches=witnesses,reverse=rb)


@dataclass(frozen=True)
class Path:
    origin: int
    current: int
    # (action, outcome, before, after); includes operational carry, not public data
    events: tuple
    weight: Q


@dataclass(frozen=True)
class Belief:
    context: Context
    paths: tuple
    public: tuple=()

    def __post_init__(self):
        law(p.weight for p in self.paths)
        if len({(p.origin,p.events) for p in self.paths})!=len(self.paths):
            raise ValueError("duplicate marked occurrence")
        for p in self.paths:
            if tuple((a,o) for a,o,_,_ in p.events)!=self.public:
                raise ValueError("public/marked path mismatch")
            before=p.origin
            for _,_,src,dst in p.events:
                if src!=before:
                    raise ValueError("broken operational history")
                before=dst
            if before!=p.current:
                raise ValueError("wrong terminal carry")


def initial(field, weights, *, version):
    if not isinstance(field,FiniteCarrier):
        raise ValueError("native operational carrier required")
    p=law(weights)
    if len(p)!=field.count:
        raise ValueError("one weight per declared source, including zero")
    return Belief(Context(field.source_id,version,field.basis_id),
                  tuple(Path(i,i,(),a) for i,a in enumerate(p)))


def target_law(b, target):
    if not target or any(type(x) is not int or x<0 for x in target):
        raise ValueError("target labels must be natural")
    if set(target)!=set(range(max(target)+1)):
        raise ValueError("declare contiguous target grid")
    r=[Q(0)]*(max(target)+1)
    for p in b.paths:
        r[target[p.origin]]+=p.weight
    return tuple(r)


def advance(field,b,name):
    """Native instrument: preserve every compatible world, even zero-prior ones.
    Impossible observations do not invent a posterior, even if support exists."""
    if (field.source_id,field.basis_id)!=(b.context.source,b.context.basis):
        raise ValueError("wrong source or basis")
    a=field.action(name)
    if any(not a.enabled[p.current] for p in b.paths):
        raise ValueError("action not enabled on all logically compatible worlds")
    marks=[]
    for p in b.paths:
        o,d=a.step(p.current)
        marks.append(Path(p.origin,d,p.events+((name,o,p.current,d),),p.weight))
    sheet=CouplingSheet(b.context,tuple(((p.origin,p.events),p.origin,p.events[-1][1])
                                       for p in marks))
    joint=sheet.joint(b.context,{(p.origin,p.events):p.weight for p in marks})
    groups=defaultdict(list)
    for p in marks:
        groups[p.events[-1][1]].append(p)
    branches=[]
    for o,paths in sorted(groups.items()):
        mass=sum(p.weight for p in paths)
        posterior=(Belief(b.context,tuple(Path(p.origin,p.current,p.events,p.weight/mass)
                                          for p in paths),b.public+((name,o),)) if mass else None)
        branches.append(dict(outcome=o,mass=mass,paths=tuple(paths),posterior=posterior))
    return dict(action=name,context=b.context,public=b.public,sheet=sheet,field=field,
                joint=tuple((i,o,w) for (i,o),w in sorted(joint.items())),
                marks=tuple(marks),branches=tuple(branches))


def observe(receipt,outcome):
    for branch in receipt["branches"]:
        if branch["outcome"]==outcome:
            return dict(status="updated" if branch["mass"] else "zero_predictive",
                        branch=branch)
    return dict(status="outside_model",outcome=outcome,posterior=None)


def delta(new,old):
    if len(new)!=len(old):
        raise ValueError("gradient dimensions")
    return tuple(a-b for a,b in zip(new,old))


def energy(x):
    return current_energy(x) if len(x)>1 else Q(0)


def norm2(x):
    return sum(a*a for a in x)


def innovation(p,q):
    """p->q. Keep zero atoms, signed raw contributions, ordered J*0 products."""
    p,q=law(p),law(q)
    dv=delta(q,p)
    # Nat address is persistent; Green energy uses the separately declared grid.
    ids=tuple(nat_address((0,i)) for i in range(len(p)))
    assert tuple(decode_address(i) for i in ids)==tuple((0,i) for i in range(len(p)))
    raw=tuple(zip(ids,q))+tuple((i,-w) for i,w in zip(ids,p))
    diff=difference(tuple(zip(ids,q)),tuple(zip(ids,p)))
    # Do not discard the pre-fold cancellation in the journal.
    out,journal=convolution(raw,((1,1),(0,-1)))
    assert out==convolution(diff,((1,1),(0,-1)))[0]
    rails=tuple(gamma((a,b),1,1) for a,b in zip(p,dv))
    assert all(gamma(r,-1,1)==(a,b) for r,a,b in zip(rails,p,dv))
    return dict(before=p,after=q,delta=dv,addresses=ids,raw=raw,folded=diff,
                current=out,journal=journal,gamma=rails,brier=norm2(dv),green=energy(dv))


def tree_budget(field,b,target,policy,depth):
    """Exact adaptive deterministic-policy tree. Expectations, not pathwise bounds."""
    if type(depth) is not int or depth<0:
        raise ValueError("bounded depth required")
    p=target_law(b,target)
    u=(Q(1,len(p)),)*len(p)
    nodes=[]
    def visit(state,mass,n):
        prior=target_law(state,target)
        name=policy(state) if n else None
        if name is None:
            return (Q(0),Q(0),norm2(prior),energy(delta(prior,u)))
        receipt=advance(field,state,name)
        expectation=[Q(0)]*len(prior)
        totals=[Q(0)]*4
        detail=[]
        for row in receipt["branches"]:
            child=row["posterior"]
            if child is None:
                detail.append(dict(branch=row,innovation=None))
                continue
            prob=row["mass"]
            post=target_law(child,target)
            inv=innovation(prior,post)
            detail.append(dict(branch=row,innovation=inv))
            for j,a in enumerate(post):
                expectation[j]+=prob*a
            outcome=visit(child,mass*prob,n-1)
            vals=(outcome[0]+inv["brier"],outcome[1]+inv["green"],*outcome[2:])
            for j,a in enumerate(vals):
                totals[j]+=prob*a
        assert tuple(expectation)==prior
        assert totals[0]==totals[2]-norm2(prior)
        assert totals[1]==totals[3]-energy(delta(prior,u))
        nodes.append(dict(public=state.public,probability=mass,receipt=receipt,
                          branches=tuple(detail),conditional_mean=tuple(expectation)))
        return tuple(totals)
    l2,g,fin,fg=visit(b,Q(1),depth)
    cap=capacity(len(p)) if len(p)>1 else Q(0)
    assert l2<=1-norm2(p) and g<=cap-energy(delta(p,u))
    return dict(prior=p,brier_spent=l2,green_spent=g,brier_remaining=1-fin,
                green_remaining=cap-fg,brier_cap=1-norm2(p),
                green_cap=cap-energy(delta(p,u)),nodes=tuple(nodes))


def plan(field,b,target,costs,depth):
    """Finite-horizon Bayes decision on public belief; not a proof predicate.
    Gini loss corresponds to optimal Brier prediction (one-hot target)."""
    if type(depth) is not int or depth<0 or set(costs)!={a.name for a in field.actions}:
        raise ValueError("depth and complete cost schedule")
    costs={a:exact(c) for a,c in costs.items()}
    if min(costs.values())<0:
        raise ValueError("nonnegative cost required")
    p=target_law(b,target)
    stop=1-norm2(p)
    best=(stop,None)
    choices=[]
    if depth:
        for a in field.actions:
            if any(not a.enabled[x.current] for x in b.paths):
                continue
            r=advance(field,b,a.name)
            children=tuple((z["outcome"],z["mass"],plan(field,z["posterior"],target,costs,depth-1))
                           for z in r["branches"] if z["mass"])
            value=costs[a.name]+sum(m*s["value"] for _,m,s in children)
            choices.append(dict(action=a.name,value=value,children=children))
            if value<best[0]:
                best=(value,a.name)
    return dict(value=best[0],action=best[1],stop=stop,choices=tuple(choices))


def factor(n,limit=100000):
    if type(n) is not int or not 1<=n<=limit:
        raise ValueError("factorization outside declared bounded lane")
    out=defaultdict(int)
    d=2
    while d*d<=n:
        while n%d==0:
            out[d]+=1
            n//=d
        d+=1
    if n>1:
        out[n]+=1
    return dict(out)


def odds_gamma(prior,likelihood_pairs,limit=100000):
    """Exact conditional likelihood product; optional finite prime-lane lift.
    Zero likelihood is a support event, not a logarithmic impulse."""
    prior=tuple(map(exact,prior))
    a,b=prior
    pairs=tuple(tuple(map(exact,x)) for x in likelihood_pairs)
    if min(a,b)<0 or any(len(r)!=2 or min(r)<0 or max(r)>1 for r in pairs):
        raise ValueError("nonnegative prior masses and conditional likelihoods")
    products=[(a,b)]
    for x,y in pairs:
        a,b=a*x,b*y
        products.append((a,b))
    odds=tuple(x/y if y else None for x,y in products)
    status=tuple("finite_positive" if x and y else "first_zero" if not x and y
                 else "second_zero" if x and not y else "both_zero" for x,y in products)
    ratios=tuple(x/y for x,y in (prior,*pairs)) if all(s=="finite_positive" for s in status) else None
    lanes=None
    if ratios is not None:
        try:
            f=tuple((factor(r.numerator,limit),factor(r.denominator,limit)) for r in ratios)
        except ValueError:
            return dict(products=tuple(products),odds=odds,status=status,pairs=pairs,
                        lanes=None,lane_status="factor_budget")
        primes=sorted({p for x,y in f for p in (*x,*y)})
        lanes=[]
        for i,p in enumerate(primes):
            raw=tuple(x.get(p,0)-y.get(p,0) for x,y in f)
            ex=gamma(raw,1,1)
            assert gamma(ex,-1,1)==raw
            journals=tuple(convolution(((ex[j-1],1),),((raw[j],1),))
                           for j in range(1,len(raw)))
            assert all(r[0]==((ex[j],Q(1)),) for j,r in enumerate(journals,1))
            addresses=tuple(nat_address((1,i,s)) for s in (0,1))
            lanes.append(dict(prime=p,raw=raw,gamma=ex,address=addresses,
                              chiral=tuple((max(v,0),max(-v,0)) for v in ex),
                              journals=journals))
        for j,o in enumerate(odds):
            assert prod(Q(row["prime"])**int(row["gamma"][j]) for row in lanes)==o
    return dict(products=tuple(products),odds=odds,status=status,pairs=pairs,
                lanes=None if lanes is None else tuple(lanes),
                lane_status="support_boundary" if lanes is None else "complete")
