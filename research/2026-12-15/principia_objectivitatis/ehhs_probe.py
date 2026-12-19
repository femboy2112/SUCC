"""OB-14--20 finite exact checks, standard library only."""
from fractions import Fraction as Q
from itertools import product
import json
b=16

def K(x):
    t=x%1
    return t*t-t+Q(1,6)

def circ(x):
    t=x%1
    return min(t,1-t)

def energy(xs):
    return len(xs)*Q(1,6)+2*sum(K(xs[i]-xs[j]) for i in range(len(xs)) for j in range(i))

def cross(xs,ys):
    return sum((K(x-y) for x in xs for y in ys),Q(0))

def r(n):
    return Q(4,8*n-7)-Q(2,8*n-4)-Q(1,8*n-3)-Q(1,8*n-2)

def tape(last):
    u=[Q(0)]
    for n in range(1,last+1): u.append(b*u[-1]+r(n))
    return u

def floor(x):
    return x.numerator//x.denominator

def ledger(xs):
    e=Q(0)
    for j,y in enumerate(xs):
        e+=Q(1,6)+2*sum(K(x-y) for x in xs[:j])
        assert e==energy(xs[:j+1])
    assert len(xs)*Q(1,6)-e/len(xs)>=0
    for x,y in zip(xs,xs[1:]):
        d=circ(x-y)
        assert 2*(K(0)-K(x-y))==2*d*(1-d)

def primitive(xs):
    # Independent kernel for the primitive band; compare endpoint flux identity.
    n=len(xs); tx=[(b*x)%1 for x in xs]
    prim=sum((K(x-y)-K(b*(x-y))/b**2 for x in xs for y in xs),Q(0))
    assert prim==energy(xs)-energy(tx)/b**2
    end=[tx[-1]]; start=[xs[0]]
    assert tx[:-1]==xs[1:]
    dot=cross(xs,end)-cross(xs,start)
    en=2*(K(0)-K(end[0]-start[0]))
    assert prim==(1-Q(1,b*b))*energy(xs)-(2*dot+en)/b**2
    assert prim>=0
    return prim

def ensemble(offsets,radix=b):
    n=len(offsets)
    D=radix**n
    def cloud(j): return [(a+Q(radix**i*j,D))%1 for i,a in enumerate(offsets)]
    es=[energy(cloud(j)) for j in range(D)]
    mean=sum(es,Q(0))/D
    predicted=n*Q(1,6)+2*sum((Q(1,radix**(2*(n-i)))*K(radix**(n-i)*(offsets[i]-offsets[k])) for i in range(n) for k in range(i+1,n)),Q(0))
    assert mean==predicted
    c0=Q(1,3*(radix**2-1)**2)
    assert abs(mean-Q(n,6))<=c0
    # Mutation: dropping the diagonal cannot reproduce the exact mean.
    assert mean!=predicted-Q(n,6)
    # Exhaustive adjacent-digit replacement on a bounded family; Hilbert norm
    # squared of the difference field is evaluated directly via signed kernel.
    checked=0
    # For b=16 use the rational constant C²=10/3; b=4 yields C²=6.
    csq={16:Q(10,3),4:Q(6)}[radix]
    for j in range(D):
        if radix==16 and j%17!=0: continue
        xs=cloud(j)
        for k in range(n):
            place=radix**k
            old=j//place%radix
            for new in (0,radix-1):
                jp=j+(new-old)*place
                ys=cloud(jp)
                diff=es[j]+es[jp]-2*cross(xs,ys)
                assert 0<=diff<=csq
                checked+=1
    return dict(radix=radix,N=n,seeds=D,mean=str(mean),mean_delta=str(mean-Q(n,6)),digit_edits_checked=checked,max_energy=str(max(es)))

def flux_metric(xs,widths,w):
    # Actual zero-mass rho=sum delta_x-N dx, flat zero-mean antiderivative.
    # Piecewise linear j; w piecewise constant on partition with all x included.
    assert sum(widths,Q(0))==1
    cuts=[Q(0)]
    for h in widths: cuts.append(cuts[-1]+h)
    assert all(x in cuts[:-1] for x in xs)
    n=len(xs); raw=[]
    for lo,hi in zip(cuts,cuts[1:]):
        left=sum(x<=lo for x in xs)-n*lo
        right=left-n*(hi-lo)
        raw.append((left,right))
    m=sum((h*(a+c)/2 for h,(a,c) in zip(widths,raw)),Q(0))
    j=[(a-m,c-m) for a,c in raw]
    I=[h*(a+c)/2 for h,(a,c) in zip(widths,j)]
    J=[h*(a*a+a*c+c*c)/3 for h,(a,c) in zip(widths,j)]
    assert sum(I,Q(0))==0
    assert 2*sum(J,Q(0))==energy(xs)
    A=sum((wi*ii for wi,ii in zip(w,I)),Q(0))
    D=sum((wi*hh for wi,hh in zip(w,widths)),Q(0))
    S=2*sum((wi*jj for wi,jj in zip(w,J)),Q(0))
    E0=energy(xs)
    for t in (Q(-1,8),Q(1,16),Q(1,4)):
        a=[1+t*wi for wi in w]
        assert min(a)>0
        # independently integrate adjusted flux squared
        c=-sum((ai*ii for ai,ii in zip(a,I)),Q(0))/sum((ai*hh for ai,hh in zip(a,widths)),Q(0))
        direct=2*sum((ai*(jj+2*c*ii+c*c*hh) for ai,jj,ii,hh in zip(a,J,I,widths)),Q(0))
        assert direct==E0+t*S-2*t*t*A*A/(1+t*D)
    return dict(energy=str(E0),first_response=str(S),second_response=str(-4*A*A),strict_second=A!=0)

def metric_kick_control():
    widths=[Q(1,4)]*4
    metric=[Q(1,2),Q(3,2),Q(3,4),Q(5,4)]
    assert sum((a*h for a,h in zip(metric,widths)),Q(0))==1
    cuts=[Q(i,4) for i in range(5)]
    def flux(xs):
        n=len(xs)
        ends=[]
        for lo,hi in zip(cuts,cuts[1:]):
            u=sum(x<=lo for x in xs)-n*lo
            ends.append((u,u-n*(hi-lo)))
        shift=sum((a*h*(u+v)/2 for a,h,(u,v) in zip(metric,widths,ends)),Q(0))
        return [(u-shift,v-shift) for u,v in ends]
    def bil(f,g):
        # Integrate products of affine profiles exactly.
        return sum((a*h*(2*u*p+u*q+v*p+2*v*q)/6 for a,h,(u,v),(p,q) in zip(metric,widths,f,g)),Q(0))
    xs=[Q(0),Q(3,4)]; y=Q(1,4)
    f,g=flux(xs),flux([y])
    complete=flux(xs+[y])
    assert complete==[(u+p,v+q) for (u,v),(p,q) in zip(f,g)]
    self_term=2*bil(g,g); work=4*bil(f,g)
    assert 2*bil(complete,complete)-2*bil(f,f)==self_term+work
    return dict(metric=[str(x) for x in metric],self_term=str(self_term),interaction_work=str(work),total_work=str(self_term+work))

def stiffness_control(N):
    # Flat Green E determines ||j0||² by the independently integrated
    # flux identity. Curvature along the bounded mean-zero variation j0
    # is kappa*||j0||² - 4||j0||^4.
    kappa=Q(N,3)
    lock=energy([Q(0)]*N)
    grid=energy([Q(i,N) for i in range(N)])
    assert lock==Q(N*N,6) and grid==Q(1,6)
    def curv(e,amplitude):
        # Independent polynomial integration for the sawtooth profile,
        # j0(x)=amplitude*(1/2-x) on each normalized cycle.
        from math import comb
        def moment(k):
            return sum((Q(comb(k,l))*(Q(amplitude,2))**(k-l)*(-amplitude)**l/Q(l+1) for l in range(k+1)),Q(0))
        m1,m2,m3=(moment(k) for k in (1,2,3))
        assert m1==0 and 2*m2==e
        t=Q(1,2*amplitude)
        def action(d):
            assert abs(d)*amplitude/2<1
            # Directly integrate a*(j+c)^2, j=j0, a=1+d*j0,
            # and c chosen to close the metric-periodic potential.
            c=-(m1+d*m2)
            field=2*(m2+2*c*m1+c*c+d*(m3+2*c*m2+c*c*m1))
            return field+kappa*d*d*m2/2
        num=(action(t)+action(-t)-2*action(Q(0)))/(t*t)
        assert num==kappa*e/2-e*e
        return num
    cl,cg=curv(lock,N),curv(grid,1)
    assert cl<0<cg
    return dict(N=N,kappa=str(kappa),lock_threshold=str(2*lock),
                grid_threshold=str(2*grid),lock_curvature=str(cl),
                grid_curvature=str(cg))

def lock_control(B):
    # OB-05 raw unwrapped lock, exact rounding at B+N+4 then shift by
    # a multiple of b^-B to a tiny nonnegative origin. For the return
    # clocks B+1 onwards this shift changes Y only by an integer.
    N=B; last=2*B-1; depth=last+4; u=tape(last)
    exact=-u[last]/b**last
    s=Q(floor(exact*b**depth),b**depth)
    s=s%Q(1,b**B)
    assert 0<=s<Q(1,b**B)
    xs=[(u[n]+b**n*s)%1 for n in range(B,last+1)]
    ys=[((u[n+2]-u[n])/b+(b*b-1)*b**(n-1)*s)%1 for n in range(B+1,last-1)]
    delta=Q(1,(8*B+1)**2)+Q(1,b**4)
    assert max(map(circ,xs))<=delta
    assert all(not Q(1,4)<=y<=Q(3,4) for y in ys)
    e=energy(xs)
    assert e>=N*N*(Q(1,6)-2*delta)
    # Difference carries have dyadic denominator, no odd-primary change.
    assert all((b**n*s).denominator.bit_count()==1 for n in range(B,last+1))
    honest=[u[n]%1 for n in range(B,last+1)]
    ledger(honest[:min(16,B)])
    # If a model used only tap action or odd-primary data it would give
    # exactly the same budget on both histories.
    action=sum((n*r(n)**2 for n in range(B,last+1)),Q(0))
    return dict(B=B,selected_J_display=float(energy(honest)/N**2),
                locked_J_display=float(e/N**2),locked_middle_count=0,
                return_clocks=len(ys),tap_action_display=float(action),
                all_odd_primary_preserved=True)

def r1(xs):
    def f(x): return max(Q(0),1-4*abs(x%1-Q(1,2)))
    a=sum(map(f,xs),Q(0))/len(xs)
    j=energy(xs)/len(xs)**2
    assert (a-Q(1,4))**2<=4*j
    p=Q(sum(Q(1,4)<=x%1<=Q(3,4) for x in xs),len(xs))
    if p<Q(3,16): assert j>Q(1,1024)
    return dict(p=str(p),J=str(j))

if __name__=='__main__':
    u=tape(20)
    # Offsets never fitted; full grid counts contain actual BBP states and
    # an arbitrary hostile offset cloud. Independent exact return-grid formula.
    ens=[ensemble([u[n]%1 for n in range(8,8+N)]) for N in (1,2,3)]
    ens.append(ensemble([((u[n+2]-u[n])/b)%1 for n in range(9,12)]))
    ens.append(ensemble([Q(1,7),Q(4,13),Q(0),Q(19,23)],4))
    # q=255 permutes every grid (including return seed indices).
    for N in range(1,4):
        assert len({(255*j)%b**N for j in range(b**N)})==b**N
    prim=[]
    for a in (Q(0),Q(1,17),Q(37,73),Q(9,16)):
        xs=[(b**i*a)%1 for i in range(12)]
        ledger(xs)
        prim.append(str(primitive(xs)))
    metric=[flux_metric([Q(0),Q(1,4),Q(3,4)],[Q(1,4)]*4,[1,0,-1,2]),
            flux_metric([Q(0),Q(0),Q(1,2)],[Q(1,4)]*4,[1,-1,0,2]),
            flux_metric([Q(0)],[Q(1,4)]*4,[1,1,1,1])]
    assert any(x['strict_second'] for x in metric) and not metric[-1]['strict_second']
    out=dict(ensemble=ens,primitive=prim,metric=metric,metric_kick=metric_kick_control(),
             stiffness=[stiffness_control(N) for N in (2,4,16,64)],
             lock=[lock_control(B) for B in (8,16,32,64,128)],
             r1=[r1([Q(0)]*8),r1([Q(1,3),Q(2,3)]*4),r1([Q(i,16) for i in range(16)])])
    print(json.dumps(out,indent=2))
