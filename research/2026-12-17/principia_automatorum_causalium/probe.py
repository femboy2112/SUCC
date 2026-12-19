"""Exact finite path-integral controls: rational weights, no float or input zeros."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod, comb
from collections import Counter
import json

def step_weights(q,y):
    return [y**(d*(q-d)) for d in range(q)]

def fixed_grid(bs,Q):
    L=[1]
    for b in bs: L.append(L[-1]*b)
    K=Q*L[-1]
    return [K//x for x in L],[K]*len(L)

def moving_grid(bs,qs):
    L=[1]
    for b in bs: L.append(L[-1]*b)
    K=[l*q for l,q in zip(L,qs)]
    assert all(m%n==0 for n,m in zip(K,K[1:]))
    return qs,K

def forward(qs,Ks,weights,s0=0,gate=None):
    v=[F(0)]*qs[0]; v[s0]=F(1)
    for j,(q0,q1,k0,k1,w) in enumerate(zip(qs,qs[1:],Ks,Ks[1:],weights),1):
        k=k1//k0
        out=[F(0)]*q1
        for s,v0 in enumerate(v):
            if not v0: continue
            for s1 in range(q1):
                d=(s1-k*s)%q1
                if gate is None or gate(j,s,s1,d):
                    out[s1]+=v0*w[d]
        v=out
    return v

def brute(qs,Ks,weights,s0=0,gate=None):
    v=[F(0)]*qs[-1]; counts=[0]*qs[-1]
    minima=[None]*qs[-1]; mincounts=[0]*qs[-1]
    for path in product(*(range(q) for q in qs[1:])):
        states=(s0,)+path
        w=F(1); cost=0; ok=True
        for j in range(1,len(qs)):
            d=(states[j]-Ks[j]//Ks[j-1]*states[j-1])%qs[j]
            if gate is not None and not gate(j,states[j-1],states[j],d):
                ok=False; break
            w*=weights[j-1][d]
            cost+=d*(qs[j]-d)
        if not ok: continue
        e=states[-1]
        v[e]+=w; counts[e]+=1
        if minima[e] is None or cost<minima[e]:
            minima[e]=cost; mincounts[e]=1
        elif cost==minima[e]: mincounts[e]+=1
    return v,counts,minima,mincounts

def endpoint_group_ring(qs,Ks,weights,s0=0):
    Q=qs[-1]
    v=[F(0)]*Q; v[(Ks[-1]//Ks[0]*s0)%Q]=F(1)
    for q,K,w in zip(qs[1:],Ks[1:],weights):
        k=Ks[-1]//K
        push=[F(0)]*Q
        for d in range(q): push[(k*d)%Q]+=w[d]
        out=[F(0)]*Q
        for a,b in product(range(Q),repeat=2):
            out[(a+b)%Q]+=v[a]*push[b]
        v=out
    return v

def bridge_suffix(qs,Ks,weights,target):
    h=[[F(int(s==target)) for s in range(qs[-1])]]
    for j in range(len(qs)-1,0,-1):
        q0,q1=qs[j-1:j+1]; k=Ks[j]//Ks[j-1]
        h.append([sum(weights[j-1][(s1-k*s)%q1]*h[-1][s1] for s1 in range(q1)) for s in range(q0)])
    return h[::-1]

def transfer_checks():
    banks=[]
    for bs in ((2,3),(3,2),(2,2,3),(2,3,2),(3,2,2),(2,3,5)):
        for Q in (1,2,3):
            banks.append((*fixed_grid(bs,Q),True))
        for q in (2,3,4):
            banks.append((*moving_grid(bs,[q]*(len(bs)+1)),False))
    # varying monitors, legal embeddings with q not constant
    banks.extend((*moving_grid(bs,qs),False) for bs,qs in [
        ((2,3,2),[2,4,4,8]),((3,2),[2,6,3]),((2,3),[4,2,6]),((2,2,3),[2,2,4,4])])
    cases=0; endpoints=0; paths=0; minctrl=0; bridge=0; restriction=0
    for qs,Ks,isfixed in banks:
        for y in (F(1,2),F(3,4)):
            ws=[step_weights(q,y) for q in qs[1:]]
            for s0 in (0,qs[0]-1):
                v=forward(qs,Ks,ws,s0)
                brute_v,counts,mins,mincounts=brute(qs,Ks,ws,s0)
                gr=endpoint_group_ring(qs,Ks,ws,s0)
                assert v==brute_v==gr
                z=prod(sum(w) for w in ws)
                assert sum(v)==z
                e0=(Ks[-1]//Ks[0]*s0)%qs[-1]
                assert v[e0]>=z/qs[-1] and v[e0]==max(v)
                if qs[-1]>1: assert all(v[e0]>v[e] for e in range(qs[-1]) if e!=e0)
                assert 1/z<=1/v[e0]<=min(F(1),F(qs[-1])/z)
                assert counts==[prod(qs[1:-1])]*qs[-1]
                if isfixed:
                    for e in range(qs[-1]):
                        d=(e-e0)%qs[-1]
                        assert mins[e]==d*(qs[-1]-d) and mincounts[e]==1
                        minctrl+=1
                for target in range(qs[-1]):
                    H=bridge_suffix(qs,Ks,ws,target)
                    assert H[0][s0]==v[target]
                    # normalized bridge rows and exact telescoping on
                    # the explicit route that locks until the last edge.
                    s=s0; chance=F(1); weight=F(1)
                    for j in range(1,len(qs)):
                        k=Ks[j]//Ks[j-1]; q=qs[j]
                        assert sum(ws[j-1][(s1-k*s)%q]*H[j][s1]/H[j-1][s] for s1 in range(q))==1
                        s1=(k*s)%q if j<len(qs)-1 else target
                        w=ws[j-1][(s1-k*s)%q]
                        chance*=w*H[j][s1]/H[j-1][s]
                        weight*=w
                        s=s1; bridge+=1
                    assert chance==weight/v[target]
                # Delete alternate marked edges, keep every aligned edge.
                gate=lambda j,s,s1,d: d==0 or (j+s+d)%2==0
                restricted=forward(qs,Ks,ws,s0,gate)
                rb,rc,rm,rn=brute(qs,Ks,ws,s0,gate)
                assert rb==restricted
                assert F(1)<=restricted[e0]<=v[e0]
                restriction+=1
                cases+=1; endpoints+=qs[-1]; paths+=sum(counts)
    return {"automata_cases":cases,"endpoint_cases":endpoints,"brute_paths_compared":paths,
            "unique_endpoint_minima":minctrl,"bridge_row_cases":bridge,"restricted_banks":restriction}

def ldl_psd(matrix):
    # exact elimination of symmetric PSD matrix; if a zero diagonal
    # occurs its row must vanish in the residual.
    a=[row[:] for row in matrix]
    strict=True
    for k in range(len(a)):
        p=a[k][k]
        assert p>=0
        if p==0:
            strict=False
            assert all(a[k][i]==0 for i in range(k+1,len(a)))
            continue
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                a[i][j]-=a[i][k]*a[k][j]/p
    return strict

def gap_checks():
    count=0; strong=0; crude=0; positivity=0; mutants=0
    for q in range(2,41):
        for y in (F(1,8),F(1,2),F(3,4),F(9,10),F(99,100),F(1)):
            w=step_weights(q,y); R=sum(w[1:]); near=w[1]
            assert near<=R<=(q-1)*near
            crude+=1
            if near<=F(1,3):
                # alpha>=ln 3>1; analytic C<10 by exp(1/4)>5/4
                assert R<=10*near
                strong+=1
            if R>near: mutants+=1
            count+=1
            if q<=12:
                mat=[[w[(i-j)%q] for j in range(q)] for i in range(q)]
                assert ldl_psd(mat)==(y<1)
                positivity+=1
    return {"gap_cases":count,"sharp_bound_cases":strong,"crude_bound_cases":crude,
            "positive_circulant_cases":positivity,"first_error_only_mutant_failures":mutants}

def entropy_checks():
    bad=0; good=0; endpoint=0; gain=0
    bs=[2,3,2,5,7,2,3,11,13,2,17,19,23,5,3,29]
    for h in range(2,len(bs)+1):
        qs,Ks=moving_grid(tuple(bs[:h]),[2]*(h+1))
        L=[k//2 for k in Ks]
        # rational weights correspond to beta_j<=2:
        # beta_j=-4 L_j^2 log(1-1/(4 L_j^2))
        native=[[F(1),1-F(1,4*l*l)] for l in L[1:]]
        v=forward(qs,Ks,native)
        assert 1/v[0]<= F(12,11*2**(h-1))
        assert v[0]>1
        pfree=1/prod(sum(w) for w in native)
        assert pfree<=1/v[0]<=min(F(1),2*pfree)
        bad+=1
        # even compensating conductor-only scaling, lambda fixed, fails.
        ws=[[F(1),F(1,2)] for j in range(h)]
        v=forward(qs,Ks,ws)
        assert 1/v[0]<=min(F(1),2*F(2,3)**h)
        endpoint+=1
        # horizon-specific strong schedule alpha=log(10 h^2)
        strong=[[F(1),F(1,10*h*h)] for j in range(h)]
        v=forward(qs,Ks,strong)
        assert 1-1/v[0]<=F(1,10*h)
        assert 1-F(1,10*h)<=1/prod(sum(w) for w in strong)
        good+=1
        # summable infinite schedule alpha_j=log(10(j+1)^2)
        summable=[[F(1),F(1,10*(j+1)**2)] for j in range(1,h+1)]
        v=forward(qs,Ks,summable)
        assert 1-1/v[0]<=sum(w[1] for w in summable)<F(1,10)
        gain+=1
    # exact critical-window samples: rational y=(q-1)/q gives
    # lambda/q=-q log(y)->1 (analytic theorem, not numerical inference).
    critical=[]
    for q in (8,16,32,64):
        w=step_weights(q,F(q-1,q))
        p=1/sum(w)
        # intentionally broad rational calibration on finite cases
        assert F(1,4)<p<F(1,2)
        critical.append({"q":q,"lock_mass_ge_1_4":str(p>F(1,4)),
                         "lock_mass_le_1_2":str(p<F(1,2))})
    return {"bounded_beta_cases":bad,"constant_scaled_beta_cases":endpoint,
            "high_confidence_schedules":good,"summable_schedules":gain,
            "critical_window_controls":critical}

def sheet_checks():
    y=F(1,2); ws=[]
    for bs in ((2,3),(3,2)):
        qs,Ks=fixed_grid(bs,2)
        v=forward(qs,Ks,[step_weights(q,y) for q in qs[1:]])
        ws.append(v)
    assert ws==[[F(1065,1024),F(291,512)],[F(19,16),F(25,32)]]
    probs=[x[0]/sum(x) for x in ws]
    assert probs==[F(355,549),F(38,63)]
    assert probs[0]!=probs[1]
    # Explicit 2D dynamic recursion vs enumerating both route permutations.
    cases=0; routes=0; cells=0
    for I,J in product(range(1,4),range(1,3)):
        K=2*2**I*3**J
        Q=lambda i,j: K//(2**i*3**j)
        # use same source-specific y across all edges. Fraction powers can
        # be large, keep small grid in the exact finite discriminant.
        if K>144: continue
        Z={(0,0):[F(1)]+[F(0)]*(K-1)}
        for i in range(I+1):
            for j in range(J+1):
                if i==j==0: continue
                q=Q(i,j); w=step_weights(q,y); v=[F(0)]*q
                for prev in ((i-1,j),(i,j-1)):
                    if prev not in Z: continue
                    pv=Z[prev]
                    for a,va in enumerate(pv):
                        if va:
                            for b in range(q): v[b]+=va*w[(b-a)%q]
                Z[i,j]=v; cells+=1
        total=[F(0),F(0)]
        for ps in combinations(range(I+J),I):
            bs=[2 if k in ps else 3 for k in range(I+J)]
            qs,Ks=fixed_grid(bs,2)
            v=forward(qs,Ks,[step_weights(q,y) for q in qs[1:]])
            for e in range(2): total[e]+=v[e]
            routes+=1
        assert total==Z[I,J]
        assert total[0]>=comb(I+J,I) # one locked path per route
        cases+=1
    return {"route_weights":[[str(a) for a in v] for v in ws],
            "normalized_aligned_endpoint":[str(p) for p in probs],
            "sheet_cases":cases,"sheet_cells":cells,"explicit_route_count":routes}

def report():
    return {"status":"exact finite controls, not proof by numerical extrapolation",
            "transfer":transfer_checks(),"gap":gap_checks(),
            "entropy":entropy_checks(),"sheet":sheet_checks()}

if __name__=="__main__":
    print(json.dumps(report(),indent=2,sort_keys=True))
