"""Source-derived finite likelihood geometry. Exact, marked, no asserted
frequency law for a single fixed integer. Reference and selected laws differ."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from dataclasses import dataclass

from observational_succ.cucc import Context, CouplingSheet, actual_word, word_seed, word_map, residue
from observational_succ.causal_bayes import exact, law, kernel, push, sheet_bayes, innovation, odds_gamma
from observational_succ.ascensio_observers import gamma
from observational_succ.talisman_existential import convolution
from observational_succ.talisman_entanglement import nat_address, decode_address
from observational_succ.noncommuting_proof_transport import FiniteCarrier
from observational_succ.talisman_carry_coherence import chronological_pad
from observational_succ.talisman_perfect_bridge import eisenstein_deck, affine_ports, invert_ports


def marked_likelihood(context, rows, weights):
    """Rows (mark, form, report); derive both likelihood orientations via CUCC.
    Zero form masses retained as undefined kernel rows; no unseen report invented."""
    rows=tuple(rows)
    supplied=tuple(weights.items()) if hasattr(weights,"items") else tuple(weights)
    weights=dict(supplied)
    if len(weights)!=len(supplied):raise ValueError("duplicate source weights")
    sheet=CouplingSheet(context,rows)
    bayes=sheet_bayes(sheet,weights)
    hs=tuple(sorted({h for _,h,_ in rows},key=repr))
    os=tuple(sorted({o for _,_,o in rows},key=repr))
    j={(h,o):a for h,o,a in bayes["joint"]}
    dense=tuple(tuple(j.get((h,o),Q(0)) for o in os) for h in hs)
    p=tuple(sum(r) for r in dense)
    k=tuple(tuple(x/a for x in r) if a else None for a,r in zip(p,dense))
    q=tuple(sum(c) for c in zip(*dense))
    # Direct native full marked fibre count, not just an aggregate likelihood table.
    fibres=tuple((h,o,tuple((w,exact(weights[w])) for w,x,y in rows if x==h and y==o))
                 for h in hs for o in os)
    return dict(context=context,forms=hs,reports=os,prior=p,kernel=k,predictive=q,
                dense=dense,cucc=bayes,fibres=fibres)


def uniform_chart(context, rows):
    rows=tuple(rows)
    if not rows: raise ValueError("nonempty paid occurrence domain")
    return marked_likelihood(context,rows,tuple((m,Q(1,len(rows))) for m,_,_ in rows))


def refinement(parent_marks, child_parent, parent_weights, child_weights):
    """Compare an explicitly supplied parent law and pushforward on all marks.
    Finite uniform reference is projective iff all parent fibres same size.
    Preserve signed discrepancy and native J*0/Gamma innovation."""
    parent_marks=tuple(parent_marks); child_parent=tuple(child_parent)
    parent_weights=dict(parent_weights); child_weights=dict(child_weights)
    if not parent_marks or len(set(parent_marks))!=len(parent_marks) or set(parent_marks)!=set(parent_weights):
        raise ValueError("explicit unique parent marks and complete law")
    if len({c for c,_ in child_parent})!=len(child_parent) or {c for c,_ in child_parent}!=set(child_weights):
        raise ValueError("explicit unique child marks and complete law")
    if not set(p for _,p in child_parent)<=set(parent_marks):
        raise ValueError("child outside parent")
    old=law(parent_weights[p] for p in parent_marks)
    law(child_weights[c] for c,_ in child_parent)
    raw=tuple((p,tuple((c,exact(child_weights[c])) for c,h in child_parent if h==p)) for p in parent_marks)
    pushed=tuple(sum((w for _,w in r),Q(0)) for _,r in raw)
    inv=innovation(old,pushed)
    return dict(parent=parent_marks,child_parent=child_parent,raw=raw,old=old,
                pushed=pushed,consistent=old==pushed,
                equal_fibres=len({len(r) for _,r in raw})==1,defect=inv)


def gamma_birth_geometry(ell):
    """Actual marked native Gamma conductor character births, not an invented
    ternary random generator. The reference law is the complete uniform pad."""
    if type(ell) is not int or not 1<=ell<=5: raise ValueError("paid finite reference depth 1..5")
    native=chronological_pad(ell)
    rows=native["rows"]; levels=[]
    for i in range(ell):
        # Characters are the paid parent/child address, not the exterior alias.
        edges=tuple((r["history"][i]["child"],r["history"][i]["parent"])
                    for r in rows)
        unique=tuple(sorted(set(edges)))
        assert len(unique)==3**(i+1)
        parents=tuple(range(3**i))
        rf=refinement(parents,unique,((p,Q(1,len(parents))) for p in parents),
                      ((c,Q(1,len(unique))) for c,_ in unique))
        assert rf["consistent"] and rf["equal_fibres"] and all(len(r)==3 for _,r in rf["raw"])
        chart=uniform_chart(Context("native Gamma conductor complete birth",str(i+1),"parent and digit"),
            tuple((nat_address((24,i,c)),p,d) for c,p in unique
                  for d in [next(r["history"][i]["digit"] for r in rows if r["history"][i]["child"]==c)]))
        assert chart["kernel"]==((Q(1,3),)*3,)*len(parents)
        levels.append(dict(refinement=rf,chart=chart))
    # Retain exact path evidence product and chiral exponent chronology.
    impulse=(Q(1,3),)*ell
    rail=odds_gamma((1,1),tuple((a,Q(1)) for a in impulse))
    assert rail["odds"][-1]==Q(1,3**ell)
    return dict(native=native,levels=tuple(levels),evidence=rail)


def affine_pad_geometry(ell):
    """Complete secret/pad reference: any share hides secret; any two shares
    reconstruct, with conditional second share a point mass given s,first."""
    if type(ell) is not int or not 1<=ell<=3: raise ValueError("finite complete pair deck up to 3")
    d=eisenstein_deck(ell); elems=d.elements(); n=d.size
    rows=tuple(dict(mark=nat_address((25,ell,*s,*t)),secret=s,pad=t,ports=affine_ports(d,s,t))
               for s,t in product(elems,repeat=2))
    for r in rows:
        for i,j in ((0,1),(1,2),(1,3),(2,3)):
            assert invert_ports(d,i,j,r["ports"][i],r["ports"][j])==(r["secret"],r["pad"])
    single=tuple(uniform_chart(Context("complete Eisenstein secret/pad",str(ell),f"share {i}"),
        tuple((r["mark"],r["secret"],r["ports"][i]) for r in rows)) for i in (1,2,3))
    assert all(all(all(x==Q(1,n) for x in row) for row in c["kernel"]) for c in single)
    # Explicit paired counts and conditional second report given (secret,first).
    pairs=uniform_chart(Context("complete Eisenstein secret/pad",str(ell),"shares 1,2"),
        tuple((r["mark"],r["secret"],(r["ports"][1],r["ports"][2])) for r in rows))
    conditional=tuple((r["mark"],r["secret"],r["ports"][1],r["ports"][2],Q(1)) for r in rows)
    return dict(level=ell,rows=rows,single=single,pairs=pairs,conditional=conditional)


def exact_words(m,budget):
    if m==0:
        yield ()
    elif budget>=m:
        for a in range(1,budget-m+2):
            for w in exact_words(m-1,budget-a):
                yield (a,)+w


def collatz_cylinder(word,d):
    """Complete odd 2-adic cylinder and independent complete 3-adic aperture.
    Output ternary law from the exact affine word, not an assumed Markov model."""
    word=tuple(word)
    if type(d) is not int or d<0: raise ValueError("nonnegative ternary aperture")
    A=word_map(word); K=sum(word); m=len(word); mod=3**d; cut=3**min(d,m)
    seed=word_seed(word)
    C=int(A.offset*2**K)
    assert A.offset*2**K==C and seed%2 and 0<seed<2**(K+1)
    # 3^m n + C == 2^K (mod 2^(K+1)) iff word's final oddness;
    # prefix exactness follows by induction, independently checked in census.
    r=residue(A.offset,min(d,m))
    cond=tuple(Q(cut,mod) if z%cut==r else Q(0) for z in range(mod))
    assert sum(cond)==1
    # 2-adic prefix impulses and chronological prime valuation evidence.
    impulses=tuple(Q(1,2**a) for a in word)
    evidence=odds_gamma((1,1),tuple((p,Q(1)) for p in impulses))
    assert evidence["odds"][-1]==Q(1,2**K)
    return dict(word=word,K=K,seed=seed,modulus=2**(K+1),affine=A,
                offset_numerator=C,mass=Q(1,2**K),ternary_depth=d,
                ternary_coset=r,ternary_modulus=cut,conditional=cond,
                joint=tuple(Q(1,2**K)*a for a in cond),evidence=evidence)


def ternary_given_source(word,e,s,d):
    """Conditional endpoint on completed word and paid initial 3-adic residue.
    Independent complete source aperture; no law on a fixed Collatz trajectory."""
    word=tuple(word)
    if any(type(x) is not int for x in (e,s,d)) or min(e,d)<0 or not 0<=s<3**e:
        raise ValueError("invalid ternary source aperture")
    A=word_map(word); m=len(word); cut=3**min(d,e+m); q=3**d
    r=residue(A(s),min(d,e+m))
    return dict(word=word,source_depth=e,source=s,depth=d,coset=r,modulus=cut,
                kernel=tuple(Q(cut,q) if z%cut==r else Q(0) for z in range(q)))


def collatz_census(m,D,d):
    """Enumerate full CRT residue window with explicit censored continuation.
    Each positive representative is audited by actual_word including overflow.
    The mathematical observable is a paid depth-D word, not overflow details."""
    if any(type(i) is not int for i in (m,D,d)) or not 1<=m<=D or d<0 or 2**D*3**d>20000:
        raise ValueError("bounded complete CRT census")
    N=2**(D+1)*3**d; total=N//2
    raw=[]; counts=Counter(); censored=Counter(); source_counts=Counter()
    for seed in range(1,N,2):
        w,end=actual_word(seed,m)
        A=word_map(w)
        assert A(seed)==end
        paid=sum(w)<=D
        # Pay only the completed prefix within D. Next valuation exceeds residual.
        prefix=()
        for a in w:
            if sum(prefix)+a>D:break
            prefix+= (a,)
        report=(w,end%3**d) if paid else ("censored",prefix,D-sum(prefix))
        if paid:
            counts[report]+=1
            for e in range(d+1):source_counts[w,e,seed%3**e,end%3**d]+=1
        else:censored[report]+=1
        raw.append(dict(mark=nat_address((26,m,D,d,seed)),seed=seed,word=w,end=end,
                        initial_ternary=seed%3**d,paid=paid,report=report))
    predictions=tuple(collatz_cylinder(w,d) for w in exact_words(m,D))
    target={(r["word"],z):r["joint"][z] for r in predictions for z in range(3**d)}
    assert all(Q(counts.get(k,0),total)==v for k,v in target.items())
    assert not set(counts)-set(target)
    assert sum(counts.values())+sum(censored.values())==total
    censor_mass=1-sum(r["mass"] for r in predictions)
    assert censor_mass==Q(sum(censored.values()),total)
    # Individual stop cylinders are exact too: prefix mass times 2^-remaining.
    for (_,prefix,remaining),n in censored.items():
        assert Q(n,total)==Q(1,2**(sum(prefix)+remaining))
    source_conditionals=[]
    for r in predictions:
        for e in range(d+1):
            for s in range(3**e):
                z=ternary_given_source(r["word"],e,s,d)
                for o,v in enumerate(z["kernel"]):
                    assert Q(source_counts.get((r["word"],e,s,o),0),total)==r["mass"]*Q(1,3**e)*v
                source_conditionals.append(z)
    return dict(m=m,D=D,d=d,modulus=N,rows=tuple(raw),predictions=predictions,
                source_conditionals=tuple(source_conditionals),source_counts=tuple(sorted(source_counts.items())),
                counts=tuple(sorted(counts.items())),censored=tuple(sorted(censored.items())),
                censor_mass=censor_mass,law_mass=Q(1))


def full_fisher(p,k,v,a):
    """Joint varying prior and conditional channel; both Fisher cleavages.
    Coordinates exact, fixed support, row-sum-zero conditional tangents."""
    p,k=law(p),kernel(k); q=push(p,k)
    v=tuple(map(exact,v)); a=tuple(tuple(map(exact,r)) for r in a)
    if len(v)!=len(p) or sum(v) or len(a)!=len(p) or any(len(r)!=len(q) or sum(r) for r in a):
        raise ValueError("invalid tangent dimensions or normalization")
    if any(x==0 and y for x,y in zip(p,v)) or any(x==0 and y for r,s in zip(k,a) for x,y in zip(r,s)):
        raise ValueError("fixed support required")
    J=tuple(tuple(pi*x for x in row) for pi,row in zip(p,k))
    D=tuple(tuple(vi*x+pi*y for x,y in zip(row,drow)) for pi,vi,row,drow in zip(p,v,k,a))
    w=tuple(sum(c) for c in zip(*D))
    prior=sum(y*y/x for x,y in zip(p,v) if x)
    conditional=sum(pi*sum(y*y/x for x,y in zip(r,s) if x) for pi,r,s in zip(p,k,a))
    joint=sum(y*y/x for r,s in zip(J,D) for x,y in zip(r,s) if x)
    visible=sum(y*y/x for x,y in zip(q,w) if x)
    fibre=tuple(sum(J[i][o]*(D[i][o]/J[i][o]-w[o]/q[o])**2
                    for i in range(len(p)) if J[i][o]) if q[o] else Q(0) for o in range(len(q)))
    assert joint==prior+conditional==visible+sum(fibre)
    return dict(prior=prior,conditional=conditional,joint=joint,visible=visible,fibres=fibre,
                p=p,k=k,v=v,a=a,J=J,D=D,q=q,w=w)


def _rref(rows,n):
    a=[list(map(Q,r)) for r in rows]; piv=[]; row=0
    for col in range(n):
        j=next((i for i in range(row,len(a)) if a[i][col]),None)
        if j is None: continue
        a[row],a[j]=a[j],a[row]; d=a[row][col];a[row]=[x/d for x in a[row]]
        for i,r in enumerate(a):
            if i!=row and r[col]:
                z=r[col];a[i]=[x-z*y for x,y in zip(r,a[row])]
        piv.append(col);row+=1
    return tuple(tuple(r) for r in a[:row]),tuple(piv)


def _pull(action,outcome,f):
    return tuple(f[d] if o==outcome else Q(0) for o,d in zip(action.outputs,action.transitions))


def experiment_geometry(field):
    """Finite deterministic total-menu likelihood span. Each raw basis row
    has a concrete outcome/action word. Exact all-future quotient of laws."""
    if not isinstance(field,FiniteCarrier) or any(not all(a.enabled) for a in field.actions):
        raise ValueError("requires declared total public experimental menu")
    n=field.count; basis=[((),(Q(1),)*n)]; ledger=[]; i=0
    while i<len(basis):
        path,f=basis[i];i+=1
        for a in field.actions:
            for o in sorted(set(a.outputs)):
                w=((a.name,o),)+path; r=_pull(a,o,f)
                rank=len(_rref([x[1] for x in basis]+[r],n)[1])
                add=rank>len(basis)
                ledger.append(dict(path=w,row=r,added=add))
                if add:basis.append((w,r))
    rr,piv=_rref([r for _,r in basis],n)
    null=[]
    for i in range(n):
        if i in piv:continue
        v=[Q(0)]*n;v[i]=Q(1)
        for r,j in zip(rr,piv):v[j]=-r[i]
        null.append(tuple(v))
    assert all(sum(x*y for x,y in zip(v,r))==0 for v in null for _,r in basis)
    return dict(field=field,basis=tuple(basis),rref=rr,pivots=piv,rank=len(rr),
                null=tuple(null),ledger=tuple(ledger))


def path_indicator(field,path):
    """Independent forward evaluation of a paid total-menu action/report word."""
    out=[]
    for origin in range(field.count):
        s=origin;good=True
        for name,o in path:
            report,s=field.action(name).step(s)
            if report!=o:good=False;break
        out.append(Q(int(good)))
    return tuple(out)


def predict_geometry(geometry,prior):
    p=law(prior)
    if len(p)!=geometry["field"].count:raise ValueError("wrong source dimension")
    return tuple(sum(x*y for x,y in zip(p,r)) for _,r in geometry["basis"])


def transport_chart(field, belief, target, action):
    """Conditional likelihood at this *actual* public history from the native
    operational transport. Origin and current state remain in the receipt."""
    from observational_succ.causal_bayes import advance
    target=tuple(target)
    if len(target)!=field.count:raise ValueError("one target label per source")
    step=advance(field,belief,action)
    rows=tuple(((p.origin,p.events),target[p.origin],p.events[-1][1]) for p in step["marks"])
    weights=tuple(((p.origin,p.events),p.weight) for p in step["marks"])
    chart=marked_likelihood(belief.context,rows,weights)
    return dict(step=step,chart=chart,target=target)


def conditional_brier(k, cases):
    """Explicitly scoped out-of-sample loss, abstain on unpaid rows."""
    cases=tuple(cases); scored=[]; missing=[]
    if not cases:raise ValueError("nonempty evaluation marks required")
    for mark,h,o in cases:
        row=k[h]
        if row is None:
            missing.append((mark,h,o));continue
        scored.append((mark,h,o,sum((x-int(i==o))**2 for i,x in enumerate(row))))
    return dict(rows=tuple(scored),unpaid=tuple(missing),coverage=Q(len(scored),len(cases)),
                mean=sum(r[-1] for r in scored)/len(scored) if scored else None)


def empirical_rows(cases,n,m):
    """Exact empirical conditional law ON the paid reference occurrence set.
    It is not an assertion of independent identically distributed sampling."""
    cases=tuple(cases)
    if len({w for w,_,_ in cases})!=len(cases):raise ValueError("duplicate occurrence")
    if any(type(h) is not int or type(o) is not int or not 0<=h<n or not 0<=o<m for _,h,o in cases):
        raise ValueError("outside declared finite coordinate")
    count=tuple(tuple(sum(h==i and o==j for _,h,o in cases) for j in range(m)) for i in range(n))
    return dict(cases=cases,counts=count,kernel=tuple(tuple(Q(x,sum(r)) for x in r) if sum(r) else None for r in count))


def experiment_metric(geometry,prior,tangent,design=None):
    """Fisher pullback from paid binary experiment events. Positive design
    weights (not source masses); nullspace exactly the predictive annihilator
    on the full-support simplex. The constant event carries no metric."""
    p=law(prior);v=tuple(map(exact,tangent));basis=geometry["basis"]
    if len(p)!=geometry["field"].count or len(v)!=len(p) or sum(v) or not all(p):
        raise ValueError("full-support prior and neutral tangent required")
    weights=law(design if design is not None else (Q(1,len(basis)),)*len(basis))
    if len(weights)!=len(basis) or not all(weights):
        raise ValueError("strictly positive experimental design weights")
    rows=[]
    for (w,r),a in zip(basis,weights):
        q=sum(x*y for x,y in zip(p,r));dv=sum(x*y for x,y in zip(v,r))
        if q in (0,1):
            assert not dv
            g=Q(0)
        else:g=a*dv*dv/(q*(1-q))
        rows.append(dict(path=w,indicator=r,mass=q,tangent=dv,design=a,metric=g))
    return dict(p=p,tangent=v,events=tuple(rows),metric=sum(r["metric"] for r in rows))
