"""Literal forward-edge union, exact component pressure and minimum edge-work.
No assumption of termination or full component knowledge outside observed graph.
Harmonic weights use DP-05's bounded rational proxy.
"""
from collections import defaultdict
from fractions import Fraction as F
from math import isqrt
import json

B=2**29
A=2**40
DEPTHS=(0,4,8,16,32,64,128)


def T(n):
    return (3*n+1)//2 if n&1 else n//2


def weights(H):
    w=[A//i for i in range(1,H+1)]
    S=sum(w)
    u=[B*v//S for v in w]
    rem=B-sum(u)
    assert 0<=rem<H
    for i in range(rem):
        u[i]+=1
    return [0]+u


def eighth_root(n):
    lo,hi=0,1<<(n.bit_length()//8+1)
    while hi-lo>1:
        m=(lo+hi)//2
        if m**8<=n:lo=m
        else:hi=m
    assert lo**8<=n<(lo+1)**8
    return lo


def decompose(nodes,edges):
    reverse=defaultdict(list)
    for x,y in edges.items():
        assert T(x)==y and x in nodes and y in nodes
        reverse[y].append(x)
    seen=set();groups=[];checks=0
    def group(root,cycle):
        seen.add(root);order=[root];dist={root:0}
        for x in order:
            for y in reverse[x]:
                if y in seen:continue
                seen.add(y);order.append(y);dist[y]=dist[x]+1
        return root,order,dist,cycle
    for root in sorted(nodes-edges.keys()):
        if root not in seen:groups.append(group(root,[]))
    for v in sorted(nodes):
        if v in seen:continue
        path=[];idx={};x=v
        while x not in idx:
            assert x not in seen and x in edges
            idx[x]=len(path);path.append(x);x=edges[x]
        cyc=path[idx[x]:];root=min(cyc)
        groups.append(group(root,cyc))
    assert seen==nodes and sum(len(g[1]) for g in groups)==len(nodes)
    for root,order,dist,cycle in groups:
        for x in order:
            if x==root:continue
            assert edges[x] in dist and dist[x]==dist[edges[x]]+1
            checks+=1
        if cycle:
            assert set(cycle)<=set(order) and all(edges[x] in cycle for x in cycle)
        else:assert root not in edges
    return groups,checks


def evaluate(H,K,p,q,groups,edges):
    missing=delta=totalP=totalQ=0
    Wtree=Wopt=F(0);max_clock=0;mass_checks=0;component_count=0
    for root,order,dist,cycle in groups:
        pc=sum(p[x] for x in order if x<=H)
        qc=sum(q[x] for x in order if x<=K)
        totalP+=pc;totalQ+=qc
        delta+=max(0,pc-qc)
        if not qc:
            missing+=pc
            continue
        component_count+=1
        max_clock=max(max_clock,max(dist[x] for x in order if x<=H))
        # On this component p* has unit mass pc*q[x]/qc.  Numerators below
        # are in common denominator B*qc, exact even for unequal regions.
        bal={x:(p[x] if x<=H else 0)*qc-pc*(q[x] if x<=K else 0) for x in order}
        flow=bal.copy()
        for x in reversed(order[1:]):
            flow[edges[x]]+=flow[x]
        assert flow[root]==0
        tree=sum(abs(flow[x]) for x in order[1:]);opt=tree
        if cycle:
            # Add a signed circulation on every directed cycle arc; use median.
            cyc_flux=sorted(flow[x] for x in cycle)
            shift=-cyc_flux[len(cyc_flux)//2]
            opt+=sum(abs(flow[x]+shift)-abs(flow[x]) for x in cycle)
            for x in cycle:flow[x]+=shift
            assert opt<=tree
        incoming=defaultdict(int)
        for x in order:
            if x in edges:incoming[edges[x]]+=flow[x]
            else:assert flow[x]==0
        for x in order:
            assert flow[x]-incoming[x]==bal[x]
            mass_checks+=1
        Wtree+=F(tree,B*qc);Wopt+=F(opt,B*qc)
    assert totalP==B and totalQ==B and 0<=missing<=delta<=B
    return dict(H=H,K=K,regions=len(groups),target_regions=component_count,
                defectUnits=delta,missingUnits=missing,congestionUnits=delta-missing,
                max_root_clock=max_clock,tree_work=float(Wtree),optimal_work=float(Wopt),
                cycle_work_saving=float(Wtree-Wopt),mass_balance_checks=mass_checks)


def main():
    rows=[];edge_checks=0;total_edges=0;balance=0;added_edges=0
    for H in (64,256,1024,4096,16384,65536):
        Ks=(isqrt(H),eighth_root(H**7));p=weights(H);qs=[weights(K) for K in Ks]
        nodes=set(range(1,H+1));frontier=nodes.copy();edges={}
        for d in range(129):
            if d in DEPTHS:
                groups,c=decompose(nodes,edges);edge_checks+=c;total_edges+=len(edges)
                for K,q in zip(Ks,qs):
                    result=evaluate(H,K,p,q,groups,edges)
                    result['depth']=d;result['vertices']=len(nodes);result['edges']=len(edges)
                    balance+=result['mass_balance_checks'];rows.append(result)
                    if H==65536 and K==256:print(json.dumps(result),flush=True)
            if d<128:
                nxt=set()
                for x in frontier:
                    y=T(x);assert x not in edges
                    edges[x]=y;added_edges+=1
                    if y not in nodes:nxt.add(y)
                nodes.update(nxt);frontier=nxt
    result=dict(rows=rows,denom=B,edge_checks=edge_checks,total_edges=total_edges,
                added_edges=added_edges,mass_balance_checks=balance)
    with open('stellar_stability_independent_receipt.json','w') as f:json.dump(result,f,indent=2)
    print(json.dumps({k:v for k,v in result.items() if k!='rows'}),flush=True)


if __name__=='__main__':
    main()
