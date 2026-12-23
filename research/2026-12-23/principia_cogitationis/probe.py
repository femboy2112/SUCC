"""Exact epistemic completion on declared synthetic histories and pinned BBP atoms."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import log
from pathlib import Path
import importlib.util
import json

PARENT = Path(__file__).resolve().parents[2] / '2026-12-22/principia_umbrae/probe.py'
spec = importlib.util.spec_from_file_location('umbrae_completion', PARENT)
U = importlib.util.module_from_spec(spec)
spec.loader.exec_module(U)


def law(rows, target):
    """Rows are (source mark, positive rational mass); condition only on support."""
    total = sum((w for _,w in rows),Q())
    if total <= 0:
        raise ValueError('empty conditional cell')
    p = defaultdict(Q)
    for r,w in rows:
        if w <= 0: raise ValueError('positive support required')
        p[target(r)] += w/total
    return dict(p)


def distance(x,y):
    d = (x-y)%1
    return 2*d*(1-d)


def green(p,q):
    d = {x:p.get(x,Q())-q.get(x,Q()) for x in p.keys()|q.keys()}
    return -sum((a*b*distance(x,y) for x,a in d.items() for y,b in d.items()),Q())/2


def dispersion(p):
    return sum((a*b*distance(x,y) for x,a in p.items() for y,b in p.items()),Q())/2


def groups(rows, report):
    g = defaultdict(list)
    for r,w in rows: g[report(r)].append((r,w))
    return g


def mixture(p,q,alpha):
    return {x:(1-alpha)*p.get(x,Q())+alpha*q.get(x,Q()) for x in p.keys()|q.keys()}


def entropy(p):
    return -sum(float(x)*log(float(x)) for x in p.values() if x)


def mass_split(rows, known, target):
    """Complete atoms preserved; no mass assigned to a new undeclared source."""
    k = [(r,w) for r,w in rows if known(r)]
    u = [(r,w) for r,w in rows if not known(r)]
    W = sum((w for _,w in rows),Q())
    if W <= 0: raise ValueError('empty observation fibre')
    alpha = sum((w for _,w in u),Q())/W
    p = law(rows,target)
    receipt = dict(alpha=str(alpha), known_marks=[r for r,_ in k],
                   unresolved_marks=[r for r,_ in u],
                   unresolved_mass=[str(w/W) for _,w in u],
                   posterior={str(x):str(w) for x,w in sorted(p.items())})
    if not k or not u:
        receipt['comparison']='undefined empty component'
        return receipt
    m,n = law(k,target),law(u,target)
    assert p == mixture(m,n,alpha)
    j = green(p,m)
    assert j == alpha**2*green(m,n)
    cross = alpha*(1-alpha)*green(m,n)
    assert dispersion(p)==(1-alpha)*dispersion(m)+alpha*dispersion(n)+cross
    receipt.update(green_model_defect=str(j), cross_dispersion=str(cross),
                   green_target_dispersion=str(dispersion(p)),
                   known_normalized={str(x):str(w) for x,w in sorted(m.items())},
                   unresolved_normalized={str(x):str(w) for x,w in sorted(n.items())})
    return receipt


def rectangle(rows, a, b, target):
    """Both reports are actual common-source marks, never Cartesian sampling."""
    reports = [lambda r:None,a,b,lambda r:(a(r),b(r))]
    n = sum((w for _,w in rows),Q())
    risks=[]; hs=[]; ps=[]
    for report in reports:
        g=groups(rows,report)
        p={k:law(v,target) for k,v in g.items()}
        ps.append(p)
        risks.append(sum((sum(w for _,w in v)/n*dispersion(p[k]) for k,v in g.items()),Q()))
        hs.append(sum(float(sum(w for _,w in v)/n)*entropy(p[k]) for k,v in g.items()))
    edges=[(0,1),(0,2),(1,3),(2,3)]
    gains={}
    for i,j in edges:
        gain=sum((w/n*green(ps[i][reports[i](r)],ps[j][reports[j](r)]) for r,w in rows),Q())
        assert gain==risks[i]-risks[j]>=0
        assert hs[i]-hs[j]+1e-12>=4*float(gain)
        gains[f'{i}->{j}']=str(gain)
    interaction=risks[1]+risks[2]-risks[0]-risks[3]
    return {'risks':[str(x) for x in risks], 'entropy_nats':hs,'edge_gains':gains,
            'interaction':str(interaction),'joint_cells':len(ps[3])}


def synthetic():
    # Two successive binary marks, declared finite weighted history carrier.
    rows=[((a,b),Q(1,4)) for a,b in product(range(2),repeat=2)]
    xor=lambda r:Q(r[0]^r[1],2)
    first=lambda r:Q(r[0],2)
    a,b=lambda r:r[0],lambda r:r[1]
    outer=mass_split(rows,lambda r:r!=(1,1),xor)
    hidden=mass_split(rows,lambda r:r[0]==0,xor)  # same target laws despite disjoint source marks
    # Keep the model fixed as two independent fair reports arrive.
    alpha_tower=[]
    for report in (lambda r:None,a,lambda r:r):
        gs=groups(rows,report)
        alpha_tower.append([{'report':k,'mass':str(sum(w for _,w in v)),
                             **mass_split(v,lambda r:r!=(1,1),xor)}
                            for k,v in gs.items()])
        assert sum(sum(w for _,w in v)*Q(mass_split(v,lambda r:r!=(1,1),xor)['alpha'])
                   for v in gs.values())==Q(1,4)
    # Source hypothesis expansion with same evidence; posterior mass decreases
    # because known sets are nested, NOT because observed time passes.
    nested=[mass_split(rows,lambda r,k=k: r in [(0,0),(0,1),(1,0),(1,1)][:k],xor)
            for k in (1,2,3,4)]
    # Heldout weighted nonrectangular support, unequal weights, and joint reports.
    held=[((0,0),Q(1,6)),((0,1),Q(2,6)),((1,0),Q(3,6))]
    return {'xor':rectangle(rows,a,b,xor),'redundancy':rectangle(rows,a,a,first),
            'nonrectangular_holdout':rectangle(held,a,b,lambda r:Q(2*r[0]+r[1],4)),
            'missing_model':outer,'invisible_missing_model':hidden,
            'fixed_model_posterior_tower':alpha_tower,'model_growth':nested,
            'finite_prefix_twins':{'observed_prefix':[0,1,0], 'possible_tails':[0,1],
                                   'target_support':[0,1], 'prior_mass':'not identified'}}


def native_bank(J):
    """Complete marked finite horizon, including zero marks and signed carries."""
    return [(j,k,v) for j in range(1,J+1) for k,v in U.tick_atoms(j)]


def native_split(bank,n,k):
    known={form for j,form,v in bank if j<=k}
    left=[(j,form,v) for j,form,v in bank if form in known]
    right=[(j,form,v) for j,form,v in bank if form not in known]
    eval_rows=lambda rows:sum((U.weight(n,j)*v for j,_,v in rows),Q())
    return known,left,right,eval_rows(left),eval_rows(right)


def native_case(n,J):
    if not 0<=n<J: raise ValueError('require 0 <= n < J')
    bank=native_bank(J)
    known,l,r,s,c=native_split(bank,n,n)
    new_known,l2,r2,s2,c2=native_split(bank,n+1,n+1)
    assert s+c==U.direct_prefix(n,J)
    assert s2+c2==U.direct_prefix(n+1,J)
    born=new_known-known
    transfer=sum((U.weight(n+1,j)*v for j,k,v in bank if k in born),Q())
    assert s2==16*s+transfer and c2==16*c-transfer
    # Independent direct lane census and finite four-cell signed source partition.
    full=sum((U.weight(n,j)*Q(a,d) for j in range(1,J+1) for a,d in U.lanes(j)),Q())
    assert full==s+c
    # Retain each atom with its source tick and lane, not merely signed sum.
    lost_integer=sum((U.weight(n,j)*v for j,k,v in bank if k[1]=='Z'),Q())
    assert lost_integer != 0
    # Four cells of past/future x known/unrepresented.
    cells={}
    for past in (True,False):
        for represented in (True,False):
            atoms=[(j,k,v) for j,k,v in bank if (j<=n)==past and (k in known)==represented]
            cells[f'past={past},represented={represented}']={'count':len(atoms),
                'signed_sum':str(sum((U.weight(n,j)*v for j,k,v in atoms),Q()))}
    assert cells['past=True,represented=False']['count']==0
    assert len(l)+len(r)==len(bank)
    # Compare a longer untouched horizon against the inherited absolute bound.
    extra=native_bank(J+5)[len(bank):]
    tail=sum((abs(U.weight(n,j)*v) for j,k,v in extra),Q())
    bound=U.absolute_remainder_bound(n,J)
    assert tail<=bound
    return {'n':n,'J':J,'marks':len(bank),'known_forms':len(known),'new_forms':len(born),
            'unrepresented_marks':len(r),'integer_carry':str(lost_integer),
            'represented_sum':str(s),'complement_sum':str(c),'transfer':str(transfer),
            'tail_bound':str(bound),'four_cells':cells,
            'full_atoms':[[j,list(k),str(v)] for j,k,v in bank]}


def receipt():
    return {'scope':'declared abstract histories and literal finite BBP source atoms; no physical or network experiment',
            'synthetic':synthetic(),'native':[native_case(n,J) for n,J in [(2,7),(7,17),(11,23)]]}

if __name__=='__main__':print(json.dumps(receipt(),indent=2,sort_keys=True))
