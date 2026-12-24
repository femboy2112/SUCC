"""OB-50--57: rooted dyadic precision fronts, covariance and distributed lock."""
from fractions import Fraction as Q
from itertools import product
from math import lcm
import json
from material_probe import poles, r, tape, K, energy, primary, floor

b=16
sig=Q(1,6)*(1-Q(1,b*b))
def PK(x):return K(x)-K(b*x)/b**2
def primitive(xs):
    N=len(xs)
    p=(energy(xs)-energy([b*x%1 for x in xs])/b**2)/N**2
    assert 0<=p<=sig
    return p
def isdyadic(x):return x.denominator&(x.denominator-1)==0
def life(e):
    assert isdyadic(e)
    if not e:return 0
    s=e.denominator.bit_length()-1
    return (s+3)//4
def apply(u,edits):
    out=[Q(0)];delta=Q(0)
    for n in range(1,len(u)):
        delta=b*delta+edits.get(n,Q(0));out.append(u[n]+delta)
    return out
def support_receipt():
    u=tape(40);eds={3:Q(1,2**11),4:-b*Q(1,2**11),8:Q(3,2**15),18:Q(7,16**4)}
    v=apply(u,eds)
    cover={n for m,e in eds.items() for n in range(m,m+life(e))}
    actual={n for n,(x,y) in enumerate(zip(u,v)) if (y-x)%1}
    assert actual<=cover and len(actual)<len(cover)
    assert len(cover)<=sum(life(e) for e in eds.values())
    assert all(isdyadic(y-x) for x,y in zip(u,v))
    # Odd edit is deliberately not in the retained-odd-source class.
    odd=apply(u,{3:Q(1,3)})
    assert all((odd[n]-u[n])%1!=0 for n in range(3,len(u)))
    assert primary(odd[3],3)!=primary(u[3],3)
    # Return division requires an extended support, even for integers.
    eds[28]=Q(1)
    v=apply(u,eds)
    ret_cover={n for m,e in eds.items() if e for n in range(m-2,m+life(e)+1)}
    ret_actual={n for n in range(len(u)-2) if
                ((v[n+2]-v[n])-(u[n+2]-u[n]))/b%1}
    assert ret_actual<=ret_cover
    assert len(ret_cover)<=sum(life(e)+3 for e in eds.values() if e)
    assert 28 in ret_actual and (v[28]-u[28])%1==0
    return dict(edits=len(eds)-1,budget=sum(life(x) for x in eds.values()),
                union=len(cover),actual=len(actual),odd_mutation_nonexpiring=True,
                return_union=len(ret_cover),return_actual=len(ret_actual),
                integer_edit_phase_invisible_return_visible=True)

def ceil_depth(width):
    k=0
    while Q(1,b**k)>width:k+=1
    return k
def floor_log(n):
    k=0
    while b**(k+1)<=n:k+=1
    return k

def squares_close(A,B,C2):
    # |sqrt(A)-sqrt(B)|<=sqrt(C2), exact rational form.
    assert A>=0 and B>=0 and C2>=0
    return A+B<=C2 or (A+B-C2)**2<=4*A*B

def single_front():
    m=4;K0=ceil_depth((r(m)-r(m+1))/2);L=3
    f=m+K0;g=f+L;B=3;d=3;start=f-1
    u=tape(max(g+3,start+B+d));out=[]
    for q in range(L+1):
        M=b**(L-q);front=f+q
        windows=[list(range(start+j,start+j+B)) for j in range(d)]
        active={n for n in range(front,g)}
        outside=[[u[n] for n in I if n not in active] for I in windows]
        expected_formula=sum((sum(PK(a-c) for a in xs for c in xs)/B**2+
                              sig*sum(n in active for n in I)/B**2
                              for xs,I in zip(outside,windows)),Q(0))
        observed=Q(0)
        for k in range(M):
            xs=apply(u,{m:-Q(k,b**(K0+L))})
            observed+=sum(primitive([xs[n] for n in I]) for I in windows)
        observed/=M
        C2=Q(2*d,9*B*B)
        assert squares_close(observed,expected_formula,C2)
        if q==L:assert observed==expected_formula
        out.append(dict(q=q,grid=M,active_clocks=len(active),
                        expected_stress_display=float(observed),
                        ideal_stress_display=float(expected_formula)))
    return dict(m=m,K=K0,L=L,window=B,depth=d,cases=out)

def reference_covariance():
    # Three adjacent one-digit active blocks; enumerate independent edits.
    m=4; L=1; K0=ceil_depth(min(r(n)-r(n+1) for n in range(m,m+3))/2)
    f=m+K0; clocks=list(range(f,f+3)); u=tape(f+3)
    N=b**3;G=[[Q(0)]*3 for _ in range(3)]
    means=[Q(0)]*3;ref=Q(1,19)
    for digits in product(range(b),repeat=3):
        edits={m+j:-Q(k,b**(K0+L)) for j,k in enumerate(digits)}
        xs=apply(u,edits)
        for i,n in enumerate(clocks):
            means[i]+=PK(xs[n]-ref)
            for j,l in enumerate(clocks):
                G[i][j]+=PK(xs[n]-xs[l])
    assert all(x==0 for x in means)
    assert all(G[i][j]/N==(sig if i==j else 0) for i,j in product(range(3),repeat=2))
    # two overlapping length-two windows: intersection one clock.
    cov=sum(G[i][j]/N for i in (0,1) for j in (1,2))/4
    var=sum(G[i][j]/N for i in (0,1) for j in (0,1))/4
    assert cov==sig/4 and var==sig/2
    return dict(grid=N,active_clocks=clocks,sigma_exact=str(sig),
                window_variance_exact=str(var),overlap_covariance_exact=str(cov))

def distributed_lock(B):
    L=floor_log(B*B)
    # Derivative comparison gives gap >=15/[32(3B+1)^3].
    K0=ceil_depth(Q(15,64*(3*B+1)**3))
    assert 1<=L and K0<B-1
    P=(2*B-1+L-1)//L
    u=tape(3*B+L)
    fronts=[B+j*L for j in range(P)]
    edits={f-K0:-Q(floor(b**L*(u[f]%1)),b**(K0+L)) for f in fronts}
    v=apply(u,edits)
    assert v[0]==0 and v[:B-K0]==u[:B-K0]
    a=[r(n)+edits.get(n,Q(0)) for n in range(1,len(u))]
    assert all(x>y>0 for x,y in zip(a,a[1:]))
    assert all(v[n]-b*v[n-1]==a[n-1] for n in range(1,len(v)))
    assert all(isdyadic(y-x) for x,y in zip(u,v))
    # Exact odd-primary extraction for a separate bounded fixture.
    if B==16:
        assert all(primary(v[n],p)==primary(u[n],p) for n in range(len(v))
                   for p in (3,5,7,11,13,17,19,23,29,31))
    work=sum(m*poles(m)[4]*e**2/2 for m,e in edits.items())
    assert work<=Q(3*P,2*b**(2*K0))
    height=max(x.denominator for x in a)
    assert height<=(8*len(u))**4*b**(K0+L)
    distance=[]
    for j in range(P):
        for i in range(L):
            n=fronts[j]+i
            if n>=3*B-1:break
            x=v[n]%1
            z=min(x,1-x)
            bound=Q(1,b**(L-i))*(1+1/(1-Q(1,b**L)))+Q(b**i,(8*B+1)**2)
            assert z<=bound
            distance.append(z)
    assert len(distance)==2*B-1
    p0=[primitive(u[B+j:2*B+j]) for j in range(B)]
    p1=[primitive(v[B+j:2*B+j]) for j in range(B)]
    assert all(y>=sig-2*sum(distance[j:j+B])/B for j,y in enumerate(p1))
    # Finite causal life budget and exact transfer bound to true source.
    budget=sum(life(e) for e in edits.values())
    affected={n for n in range(B,3*B-1) if (v[n]-u[n])%1}
    assert len(affected)<=budget
    counts=[sum(n in affected for n in range(B+j,2*B+j)) for j in range(B)]
    C2=4*sig*Q(sum(x*x for x in counts),B**2)
    assert squares_close(sum(p0),sum(p1),C2)
    # Every pivot denominator occupies <=K+L radix precision stages;
    # all source edits are within explicit force gap and nominal work.
    return dict(B=B,K=K0,L=L,edits=P,nonzero_edits=sum(e!=0 for e in edits.values()),
                precision_stages=budget,max_tap_denominator_bits=height.bit_length(),
                source_stress_display=float(sum(p0)),lock_stress_display=float(sum(p1)),
                lock_density_display=float(sum(p1)/B),work_display=float(work),
                phase_distance_mean_display=float(sum(distance)/len(distance)),
                reference_stress_exact=str(sig),
                reference_digit_count=P*L,affected_clocks=len(affected))

def cyclic_distance(t):
    t=t%1
    return min(t,1-t)

def carry_tower(B):
    last=3*B-2;u=tape(last)
    H=[1];cs=[0];ks=[0];v=[Q(0)];a=[Q(0)]
    for n in range(1,last+1):
        H.append(lcm(H[-1],3,2*n-1))
        k=floor(H[n]*(u[n]%1))
        ks.append(k);v.append(Q(k,H[n]));a.append(u[n]%1-v[n])
        assert 0<=a[n]<Q(1,H[n])
        c=H[n]*(b*a[n-1]+r(n)-a[n])
        assert c.denominator==1
        cs.append(int(c))
        assert k==(b*(H[n]//H[n-1])*ks[n-1]+cs[n])%H[n]
    ordinates=[PK(Q(ell,b)) for ell in range(b)]
    assert sum(ordinates)==0
    g=[Q(0)]*b;count=0
    for n in range(B,last+1):
        for l in range(n,last+1):
            wt=max(0,min(B-1,n-B)-max(0,l-(2*B-1))+1)*(1 if n==l else 2)
            if not wt:continue
            R=(ks[l]-(H[l]//H[n])*ks[n])%H[l]
            t=Q(R,H[l])
            assert t==(v[l]-v[n])%1
            # Independently reconstruct difference by actual affine carry replay.
            if l>n and (n==B or l==last):
                total=(b**(l-n)-1)*(H[l]//H[n])*ks[n]
                total+=sum(b**(l-i)*(H[l]//H[i])*cs[i] for i in range(n+1,l+1))
                assert R==total%H[l]
            hats=[max(Q(0),1-b*cyclic_distance(t-Q(ell,b))) for ell in range(b)]
            assert sum(hats)==1 and sum(x*y for x,y in zip(hats,ordinates))==PK(t)
            for i,h in enumerate(hats):g[i]+=wt*h
            count+=wt
    assert count==B**3 and sum(g)==count
    S=sum(o*h for o,h in zip(ordinates,g))/B**2
    direct=sum(primitive(v[B+j:2*B+j]) for j in range(B))
    raw=sum(primitive(u[B+j:2*B+j]) for j in range(B))
    A1=(b*g[0]-count)/B**2
    assert S==direct and 8*S<=A1<=2*b*b*S
    assert abs(raw-S)<=2*(1+Q(1,b))*B/H[B]
    return dict(B=B,carry_stress_display=float(S),literal_raw_stress_display=float(raw),
                tent_total_display=float(A1),cofactor_error_bound_display=float(2*(1+Q(1,b))*B/H[B]),
                overlap_weight=count,primitive_ordinates=[str(x) for x in ordinates])

def main():
    return dict(status="EXACT_ROOTED_REFERENCE_AND_PRECISION_CONTACT_NOT_SELECTED_PROOF",
                support=support_receipt(),single_front=single_front(),
                covariance=reference_covariance(),
                distributed=[distributed_lock(B) for B in (16,32,64,97,128,257)],
                carry_towers=[carry_tower(B) for B in (8,16,31,67)],
                normality_proved=False)
if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True,indent=2))
