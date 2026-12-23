"""Exact marked-order and finite observation-fibre experiments.

Synthetic integer-ledger/state-machine histories, not network traces. No
communication encoding, packet modelling, timing lock, concealed signaling,
or reconstruction of a network carrier. All candidate sources are declared.
"""
from collections import defaultdict, Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import log
import json


def signature(events):
    """Weak marked order: retain ties, ignore metric time, reject duplicate IDs."""
    groups=defaultdict(list);seen=set()
    for event_id,mark,t in events:
        if event_id in seen:raise ValueError('duplicate event identity')
        seen.add(event_id);groups[F(t)].append((event_id,mark))
    return tuple(tuple(sorted(groups[t])) for t in sorted(groups))


def clock_transform(events,g):
    return tuple((i,m,g(t)) for i,m,t in events)


def linear_extensions(ids,edges):
    """Finite poset control with declared IDs and precedence edges."""
    ids=tuple(ids);edges=tuple(edges)
    if len(set(ids))!=len(ids) or any(a not in ids or b not in ids for a,b in edges):raise ValueError('invalid poset domain')
    pred={v:{a for a,b in edges if b==v} for v in ids}
    def rec(prefix,remaining):
        if not remaining:
            yield tuple(prefix);return
        for v in sorted(remaining):
            if pred[v].issubset(prefix):yield from rec(prefix+[v],remaining-{v})
    out=tuple(rec([],set(ids)))
    if not out:raise ValueError('inconsistent precedence')
    return out


def direct_extensions(ids,edges):
    """Independent permutation oracle for the small declared posets."""
    return tuple(w for w in permutations(sorted(ids)) if all(w.index(a)<w.index(b) for a,b in edges))


def swaps(extensions):
    words=set(extensions);out=set()
    for x in words:
        for i in range(len(x)-1):
            y=x[:i]+(x[i+1],x[i])+x[i+2:]
            if y in words:out.add(tuple(sorted((x,y))))
    return out


def connected(extensions):
    edges=swaps(extensions);seen={extensions[0]}
    for _ in extensions:
        for a,b in edges:
            if a in seen or b in seen:seen.update((a,b))
    return seen==set(extensions)


def step(x,mark):
    if mark=='A':return x+1
    if mark=='B':return 2*x
    if mark=='C':return x-1
    if mark=='R':return 0
    if mark=='credit':return x+1
    if mark=='debit':return x-1 if x>0 else None
    raise ValueError('unknown operation')


def replay(word,initial=2):
    x=initial;states=[x]
    for mark in word:
        x=step(x,mark)
        if x is None:return None
        states.append(x)
    return tuple(states)


def poset_cases():
    cases={
        'commuting':(('u','v'),(),{'u':'A','v':'C'},2),
        'noncommuting':(('u','v'),(),{'u':'A','v':'B'},2),
        'reset_masks_different_prefixes':(('u','v','z'),(('u','z'),('v','z')),{'u':'A','v':'B','z':'R'},2),
        'partial_legal_domain':(('u','v'),(),{'u':'credit','v':'debit'},0),
        'larger_order_bank':(('u','v','w','z'),(('u','w'),('v','w'),('w','z')),{'u':'A','v':'C','w':'B','z':'A'},2),
    }
    out={}
    for name,(ids,edges,marks,initial) in cases.items():
        ex=linear_extensions(ids,edges);assert set(ex)==set(direct_extensions(ids,edges)) and connected(ex)
        rows=[]
        for w in ex:
            path=replay(tuple(marks[x] for x in w),initial)
            rows.append({'extension':w,'operation_word':tuple(marks[x] for x in w),'state_history':path,'legal':path is not None})
        lawful=[r for r in rows if r['legal']]
        out[name]={'extensions':rows,'swap_edges':len(swaps(ex)),'linear_extensions_connected':True,
                   'legal_count':len(lawful),'distinct_endpoints':sorted({r['state_history'][-1] for r in lawful}),
                   'distinct_state_histories':len({r['state_history'] for r in lawful})}
    return out


def catalogue():
    # The finite source explicitly includes the missing-index mark, even when
    # a particular observer cannot see it. No candidate invented after receipt.
    return tuple((tuple(w),m) for w in product(('A','B','C'),repeat=3) for m in range(3))


def unknown_index(row):
    w,m=row;return tuple(x for i,x in enumerate(w) if i!=m)


def known_index(row):
    w,m=row;return (m,unknown_index(row))


def endpoint(row):return replay(row[0])[-1]


def with_endpoint(row):return (known_index(row),endpoint(row))


def full(row):return row


def fibre(rows,report,value):return tuple(r for r in rows if report(r)==value)


def fibre_receipt(rows):
    return {'marked_rows':[{'word':w,'missing_index':m,'state_history':replay(w)} for w,m in rows],
            'marked_count':len(rows),'distinct_histories':len({w for w,m in rows}),
            'distinct_endpoints':sorted({endpoint(r) for r in rows}),
            'unique_history':len({w for w,m in rows})==1,'unique_endpoint':len({endpoint(r) for r in rows})==1}


def groups(rows,report):
    d=defaultdict(list)
    for r in rows:d[report(r)].append(r)
    return d


def expectation(bank,report,value):
    """Uniform prior explicitly declared on this finite marked catalogue only."""
    g=groups(bank,report)
    return {k:sum(F(value(r)) for r in rows)/len(rows) for k,rows in g.items()}


def scalar_risk(bank,report,value):
    m=expectation(bank,report,value)
    return sum((value(r)-m[report(r)])**2 for r in bank)/len(bank)


def phase(r):
    # An injective diagnostic chart on the finite endpoint range [-1,16].
    # Not an asserted intrinsic physical geometry of integer states.
    return F(endpoint(r)+1,32)


def distance(x,y):
    d=(x-y)%1;return 2*d*(1-d)


def green_dist(p,q):
    d={x:p.get(x,F(0))-q.get(x,F(0)) for x in p.keys() | q.keys()}
    return -sum(a*b*distance(x,y) for x,a in d.items() for y,b in d.items())/2


def law(rows):
    return {x:F(n,len(rows)) for x,n in Counter(phase(r) for r in rows).items()}


def entropy(p):return -sum(float(a)*log(float(a)) for a in p.values() if a)


def dispersion(p):return sum(a*b*distance(x,y) for x,a in p.items() for y,b in p.items())/2


def tower(bank):
    reports=(lambda r:None,unknown_index,known_index,with_endpoint,full)
    names=('none','unmarked_missing_index','marked_missing_index','joint_endpoint','full_marked_source')
    results=[];laws=[];scalar=[]
    N=len(bank)
    for name,report in zip(names,reports):
        g=groups(bank,report);ps={k:law(rows) for k,rows in g.items()};laws.append(ps)
        u=sum(F(len(rows),N)*dispersion(ps[k]) for k,rows in g.items())
        e=sum(len(rows)/N*entropy(ps[k]) for k,rows in g.items())
        risk=scalar_risk(bank,report,endpoint);scalar.append(risk)
        results.append({'report':name,'cells':len(g),'green_residual_exact':str(u),'green_residual':float(u),'shannon_residual_nats':e,'scalar_residual_exact':str(risk)})
    for i in range(1,len(reports)):
        a,b=reports[i-1:i+1]
        for rows in groups(bank,b).values():assert len({a(r) for r in rows})==1
        direct=sum(green_dist(laws[i][b(r)],laws[i-1][a(r)]) for r in bank)/N
        assert direct==F(results[i-1]['green_residual_exact'])-F(results[i]['green_residual_exact'])>=0
        m0=expectation(bank,a,endpoint);m1=expectation(bank,b,endpoint)
        gain=sum((m1[b(r)]-m0[a(r)])**2 for r in bank)/N
        assert gain==scalar[i-1]-scalar[i]>=0
        entropy_gain=results[i-1]['shannon_residual_nats']-results[i]['shannon_residual_nats']
        assert entropy_gain+1e-12>=4*float(direct)
        results[i]['green_gain_exact']=str(direct);results[i]['entropy_gain_nats']=entropy_gain
    return results


def receipt():
    events=(('a','A',F(-2)),('b','B',F(0)),('c','C',F(3)))
    warped=[clock_transform(events,lambda t:3*t+5),clock_transform(events,lambda t:t**3+t)]
    assert all(signature(x)==signature(events) for x in warped)
    tied=(('a','A',F(-2)),('b','B',F(-2)),('c','C',F(3)))
    bank=catalogue();actual=(('A','B','C'),1)
    out={}
    for name,report in [('unmarked_missing_index',unknown_index),('marked_missing_index',known_index),('joint_endpoint',with_endpoint)]:
        out[name]=fibre_receipt(fibre(bank,report,report(actual)))
    return {'scope':'finite synthetic marked integer-ledger histories; no network encoding/decoding',
            'clock':{'original_signature':signature(events),'warped_signatures':[signature(w) for w in warped],
                     'ties_signature':signature(tied),'deletion_signature':signature(events[::2])},
            'poset_cases':poset_cases(),'source_marked_rows':len(bank),'observed_example':out,'uniform_prior_tower':tower(bank)}

if __name__=='__main__':print(json.dumps(receipt(),indent=2,sort_keys=True))
