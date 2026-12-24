"""Native lag Mellin jet and canonical protected two-strain action.

Exact rational probes except explicitly labelled complex Mellin diagnostics.
No externally supplied digits, physical action units or fitted frequencies.
"""
from fractions import Fraction as Q
from math import factorial, floor, comb
from pathlib import Path
import gzip
import hashlib
import importlib.util
import json

p=Path(__file__).resolve().parents[1]/'principia_interstitii_gamma/probe.py'
spec=importlib.util.spec_from_file_location('reciprocity_parent',p)
I=importlib.util.module_from_spec(spec);spec.loader.exec_module(I)
N=I.N
b=16
lanes=((3,2),(4,1),(5,1))  # offset, multiplicity
def components(k,g):
    if k<1 or g<1:raise ValueError('positive lag and block')
    return [(8*j,d,8*k,w*b**(g-1-j)) for j in range(g) for d,w in lanes]
def mean_rate(k,g):
    B=sum(b**(g-1-j) for j in range(g))
    return 8*Q(sum(j*b**(g-1-j) for j in range(g)),B)+Q(59,30)+4*k
def moments(k,g,power):
    # Independent polynomial rectangle integral for c=offset+u+v.
    den=Q();num=Q()
    for off,d,K,w in components(k,g):
        den+=w*d*K
        num+=w*sum(Q(comb(power,i)*comb(power-i,j)*off**(power-i-j)*d**(i+1)*K**(j+1),(i+1)*(j+1))
                   for i in range(power+1) for j in range(power-i+1))
    return num/den
def rectangle(n,k,g):
    a=8*n+1
    mass=Q()
    for off,d,K,w in components(k,g):
        r=a+off
        mass+=Q(w,16)*(Q(1,r)-Q(1,r+d)-Q(1,r+K)+Q(1,r+d+K))
    assert mass==-I.block(n,k,g)['signed']
    assert moments(k,g,1)==mean_rate(k,g)
    C=8*(g-1)+5+8*k
    assert 0<mean_rate(k,g)<C
    return dict(n=n,k=k,g=g,a=a,rate_max=C,mass=mass,mean=mean_rate(k,g),second=moments(k,g,2))

def integer_mellin(n,k,g,power):
    """Exact positive power-moment ratio to unit-rate Gamma(3).
    Derived directly from the four-pole Laplace moment, no quadrature.
    """
    if power<1:raise ValueError('positive moment')
    a=8*n+1;total=Q()
    for off,d,K,w in components(k,g):
        r=a+off;j=power+1
        total+=Q(w,16)*(Q(1,r**j)-Q(1,(r+d)**j)-Q(1,(r+K)**j)+Q(1,(r+d+K)**j))
    R=Q(2*a**power,(power+1)*(power+2))*total/rectangle(n,k,g)['mass']
    C=8*(g-1)+5+8*k
    # Power form of the first jet: Taylor remainder plus rate tilt.
    assert Q(a,a+C)**power<=R<=1
    err=abs(a*(R-1)+power*mean_rate(k,g))
    if a>=C:assert err<=Q(C*C,a)*(24*power+Q(power*(power+1),2))
    return R,err

def mellin_diagnostic(n,k,g,w,mp):
    # Analytic rectangle difference for E[(a*x)^(i*w)], evaluated at high
    # precision; not an interval certificate. Formula from four Laplace poles.
    a=8*n+1
    z=mp.mpc(1,w)
    num=mp.mpc(0)
    for off,d,K,weight in components(k,g):
        r=a+off
        num+=weight*(mp.power(r,-z)-mp.power(r+d,-z)-mp.power(r+K,-z)+mp.power(r+d+K,-z))
    mass=rectangle(n,k,g)['mass']
    return mp.gamma(z)*mp.power(a,mp.j*w)*num/(16*mp.mpf(mass.numerator)/mass.denominator)

def unfolding(d,r,t):
    newd=d+floor(r+t);newr=r+t-floor(r+t)
    y=d+r+t
    assert (newd,newr)==(floor(y),y-floor(y))
    return newd,newr

def grad(z,err,m,g):
    # Exact pair slope boxes for the straight completed phase map z -> b^g z.
    # A common row translation has zero derivative; diagonal pairs constant.
    lo,hi,a=N.gradient_boxes(z,err,m)
    L,H,c=N.gradient_boxes([b**g*x for x in z],[b**g*e for e in err],m)
    low=[b**g*u-v for u,v in zip(L,hi)]
    high=[b**g*u-v for u,v in zip(H,lo)]
    return low,high,a+c

def work(z,m,g):
    return N.transverse([b**g*x for x in z],m)-N.transverse(z,m)

def gamma(n,k):return factorial(n)*factorial(n+k)
def pairdot(v,w):
    return sum((v.get(k,Q())*w.get(k,Q()) for k in v.keys()|w.keys()),Q())
def mean_ports(v):
    keys=set().union(*(x.keys() for x in v))
    return {key:sum((x.get(key,Q()) for x in v),Q())/len(v) for key in keys}
def shift(v,g):
    # key=(primitive,depth,re/im), no complex modulus loss.
    return {(u,d-g,c):x for (u,d,c),x in v.items()}
def scale(v,r):return {k:r*x for k,x in v.items()}
def subtract(v,w):return {k:v.get(k,Q())-w.get(k,Q()) for k in v.keys()|w.keys()}
def shell(v,g):return {k:x for k,x in v.items() if 0<=k[1]<g}
def qz(q):return [x+h for x,h in q]

def lift(q,v,z,pq,pv,pz,ns,k,m,g):
    """Finite support exact coordinate/covector lift in raw Gamma gauges.
    On a differentiable W chamber. Row phases are never averaged in storage.
    """
    L=len(q)
    assert L==len(v)==len(pq)==len(pv)==len(ns)
    zz=qz(q)
    W=work(zz,m,g)
    lo,hi,amb=grad(zz,[Q()]*L,m,g)
    if amb:raise ValueError('fold wall: nonsmooth work')
    assert lo==hi and sum(lo)==0
    gain=[gamma(n,k) for n in ns]
    raw=[scale(a,r) for a,r in zip(v,gain)]
    mean=mean_ports(raw);cut=shell(mean,g)
    D=pairdot(cut,cut)
    A=[I.block(n,k,g)['signed'] for n in ns]
    ratio=[I.gamma_pair_ratio(n,k,g) for n in ns]
    q1=[(b**g*x+a,b**g*h-a) for (x,h),a in zip(q,A)]
    v1=[scale(shift(a,g),r) for a,r in zip(v,ratio)]
    z1=[z[0]+W,z[1]+D]
    pq1=[((x-pz[0]*w)/b**g,(h-pz[0]*w)/b**g) for (x,h),w in zip(pq,lo)]
    # dD/dv_i = 2 gamma_i/L * cut (realified Hilbert dual).
    pv1=[scale(shift(subtract(p,scale(cut,2*pz[1]*r/L)),g),1/t)
          for p,r,t in zip(pv,gain,ratio)]
    return dict(q=q1,v=v1,z=z1,pq=pq1,pv=pv1,pz=pz,ns=[n+g for n in ns],W=W,D=D,gradient=lo)

def inverse_lift(out,k,m,g):
    ns=[n-g for n in out['ns']]
    A=[I.block(n,k,g)['signed'] for n in ns]
    q=[((x-a)/b**g,(h+a)/b**g) for (x,h),a in zip(out['q'],A)]
    ratio=[I.gamma_pair_ratio(n,k,g) for n in ns]
    v=[scale(shift(a,-g),1/r) for a,r in zip(out['v'],ratio)]
    zz=qz(q);W=work(zz,m,g)
    lo,hi,amb=grad(zz,[Q()]*len(q),m,g)
    assert not amb and lo==hi
    gain=[gamma(n,k) for n in ns]
    cut=shell(mean_ports([scale(a,r) for a,r in zip(v,gain)]),g)
    D=pairdot(cut,cut);pz=out['pz']
    pq=[(b**g*x+pz[0]*w,b**g*h+pz[0]*w) for (x,h),w in zip(out['pq'],lo)]
    pv=[subtract(scale(shift(a,-g),r),scale(cut,-2*pz[1]*G/len(q)))
        for a,r,G in zip(out['pv'],ratio,gain)]
    return dict(q=q,v=v,z=[out['z'][0]-W,out['z'][1]-D],pq=pq,pv=pv,pz=pz,ns=ns)

def theta(pq,pv,pz,dq,dv,dz):
    return sum((px*dx+ph*dh for (px,ph),(dx,dh) in zip(pq,dq)),Q())+sum((pairdot(p,d) for p,d in zip(pv,dv)),Q())+sum((p*d for p,d in zip(pz,dz)),Q())
def tangent(q,v,dq,dv,dz,ns,k,m,g):
    L=len(q);zz=qz(q)
    G,H,amb=grad(zz,[Q()]*L,m,g)
    assert not amb and G==H
    gain=[gamma(n,k) for n in ns]
    ratio=[I.gamma_pair_ratio(n,k,g) for n in ns]
    c=shell(mean_ports([scale(a,r) for a,r in zip(v,gain)]),g)
    dc=shell(mean_ports([scale(a,r) for a,r in zip(dv,gain)]),g)
    dw=sum(w*(x+h) for w,(x,h) in zip(G,dq))
    dd=2*pairdot(c,dc)
    return [(b**g*x,b**g*h) for x,h in dq],[scale(shift(a,g),r) for a,r in zip(dv,ratio)],[dz[0]+dw,dz[1]+dd]

def control():
    # Declared finite rational source coordinates, independently varying
    # full complex row banks. Authentic forces applied, but this is a
    # canonical-control state, not an authentic BBP phase preparation.
    q=[(Q(1,7),Q(1,11)),(Q(2,13),Q(-1,17)),(Q(-3,19),Q(5,23))]
    ns=[1,3,7];k=2;m=5;z=[Q(3,11),Q(-4,7)]
    rows=[{(1,0,0):Q(1,3),(1,1,1):Q(2,5),(-3,3,0):Q(-1,7)},
          {(1,0,0):Q(-3,5),(1,1,1):Q(1,2),(5,2,1):Q(1,9)},
          {(1,0,0):Q(2,9),(1,1,1):Q(-1,5),(-3,-1,0):Q(1,8)}]
    v=[scale(row,Q(1,gamma(n,k))) for row,n in zip(rows,ns)]
    pq=[(Q(1,3),Q(-1,5)),(Q(2,9),Q(1,7)),(Q(3,4),Q(-2,5))]
    pv=[{(1,0,0):Q(2,3),(5,-1,1):Q(-1,8)},{(1,1,1):Q(7,9)},{(1,2,0):Q(5,7)}]
    pz=[Q(3,7),Q(-5,11)]
    dq=[(Q(2,9),Q(1,3)),(Q(-1,4),Q(1,6)),(Q(2,7),Q(-1,7))]
    dv=[{(1,0,0):Q(2,5),(1,1,1):Q(-1,7)},{(1,0,0):Q(1,13)},{(1,1,1):Q(2,9)}]
    dz=[Q(-1,5),Q(2,7)]
    g=2
    out=lift(q,v,z,pq,pv,pz,ns,k,m,g)
    inverse=inverse_lift(out,k,m,g)
    for key,src in (('q',q),('z',z),('pq',pq),('pz',pz),('ns',ns)):assert inverse[key]==src
    for key,src in (('v',v),('pv',pv)):
        assert all(not any(subtract(a,c).values()) for a,c in zip(inverse[key],src))
    new=tangent(q,v,dq,dv,dz,ns,k,m,g)
    initial=theta(pq,pv,pz,dq,dv,dz)
    assert theta(out['pq'],out['pv'],out['pz'],*new)==initial
    # Delete each reaction independently, preserving all forward coordinates.
    bareq=[(x/b**g,h/b**g) for x,h in pq]
    barev=[scale(shift(p,g),1/I.gamma_pair_ratio(n,k,g)) for p,n in zip(pv,ns)]
    mq=theta(bareq,out['pv'],out['pz'],*new)-initial
    mv=theta(out['pq'],barev,out['pz'],*new)-initial
    assert mq and mv
    # Composition: sparse dict missing zeros and explicit zeros equivalent.
    ext=lift(out['q'],out['v'],out['z'],out['pq'],out['pv'],out['pz'],out['ns'],k,m,1)
    long=lift(q,v,z,pq,pv,pz,ns,k,m,3)
    for key in ('q','z','pq','pz','ns'):assert ext[key]==long[key]
    for key in ('v','pv'):
        assert all(not any(subtract(a,c).values()) for a,c in zip(ext[key],long[key]))
    assert out['W']+ext['W']==long['W'] and out['D']+ext['D']==long['D']
    # Independent rational central differences on a verified unchanged chamber.
    eps=Q(1,10**10)
    def Wt(s):return work([x+h+s*(dx+dh) for (x,h),(dx,dh) in zip(q,dq)],m,g)
    deriv=(Wt(eps)-Wt(-eps))/(2*eps)
    assert deriv==new[2][0]-dz[0]
    for s in (-eps,eps):
        lo,hi,amb=grad([x+h+s*(dx+dh) for (x,h),(dx,dh) in zip(q,dq)],[Q()]*len(q),m,g)
        assert not amb and lo==hi==out['gradient']
    assert abs(out['W'])>0 and out['D']>0
    return dict(one_form=initial,missing_source_reaction=mq,missing_memory_reaction=mv,
                work=out['W'],release=out['D'],composed_work=long['W'],composed_release=long['D'])

def native_receipts():
    root=p.parent
    result=[]
    for path in sorted(root.glob('chart_*.json.gz')):
        blob=path.read_bytes()
        c=json.loads(gzip.decompress(blob));m=c['m'];k=c['lag']
        ep={e['n']:Q(e['error']) for e in c['endpoints']}
        z=[];es=[]
        for row in c['rows']:
            z.append([Q(mark[4])+Q(mark[5]) for mark in row['marks']])
            es.append([ep[mark[0]]+ep[mark[1]] for mark in row['marks']])
        checks=[]
        for g in (1,2,3):
            for s in range(len(z)-g):
                W=work(z[s],m,g)
                T=N.transverse(z[s],m)
                end=N.transverse([b**g*v for v in z[s]],m)
                D=(T-end/b**(2*g))/b**(2*s)
                assert D>=0
                assert W==(b**(2*g)-1)*T-b**(2*(s+g))*D
                lo,hi,amb=grad(z[s],es[s],m,g)
                if not amb: assert lo==hi and sum(lo)==0
                else:assert sum(lo)<=0<=sum(hi)
                checks.append(dict(s=s,g=g,center_work=W,center_release=D,ambiguous_pair_evaluations=amb,
                                   gradient_low=lo,gradient_high=hi))
        # Actual points are enclosed in these archived charts; interval
        # gradients certified, center values are not the exact infinite phase.
        result.append(dict(parent_file=path.name,parent_sha256=hashlib.sha256(blob).hexdigest(),m=m,rows=len(z[0]),lag=k,checks=checks))
    return result

def actual_marked_block():
    # Fresh subcohort of parent 45-row chart; original finite pole journal,
    # common horizon and exact co-transported unknown future. No reset.
    ns=[61,77,93];k=16;g=3;J=max(ns)+k+g+7
    prefix,forces,journal=N.source_journal(J)
    r=[]
    for n in ns:
        x=prefix[n+k]-prefix[n];x1=prefix[n+k+g]-prefix[n+g]
        C=(prefix[J]*Q(b)**(n+k-J)-prefix[J]*Q(b)**(n-J))
        H=C-x
        C1=b**g*C;H1=C1-x1
        A=I.block(n,k,g)['signed']
        assert (x1,H1)==(b**g*x+A,b**g*H-A)
        h=Q(1,16);q=h/b**g
        assert h*x-q*x1==-q*A and h*H-q*H1==q*A
        tail=I.U.native_remainder_bound(n+k,J)+I.U.native_remainder_bound(n,J)
        tail1=I.U.native_remainder_bound(n+k+g,J)+I.U.native_remainder_bound(n+g,J)
        assert tail1==b**g*tail
        r.append(dict(n=n,J=J,phase_initial_hex=I.hex_fraction((h*x)%1),phase_final_hex=I.hex_fraction((q*x1)%1),
                      integer_phase=(h*floor(x))%1,fold_work=A,tail_bound=tail,tail_successor=tail1))
    assert any(z['integer_phase'] for z in r)
    return dict(lag=k,block=g,history_start=0,raw_prefix_journal=journal,rows=r)

def run():
    blocks=[rectangle(n,k,g) for n in (0,7,31,223) for k in (1,16,48) for g in (1,3,7)]
    assert all(moments(k,g,2)>=mean_rate(k,g)**2 for k in (1,16) for g in (1,3,7))
    count=0
    for d in range(-4,5):
        for r in (Q(),Q(1,7),Q(3,5),Q(6,7)):
            for t in (Q(-9,7),Q(-1,5),Q(),Q(3,5),Q(11,4)):
                unfolding(d,r,t);count+=1
    power_checks=[dict(n=n,k=k,g=g,power=j,ratio=r,jet_error=e) for n in (127,511,2047) for k in (1,16,48) for g in (1,3,7) for j in (1,2,3) for r,e in [integer_mellin(n,k,g,j)]]
    return dict(scope='exact rational lag mass, signed Mellin jet contract, protected canonical lift; physics open',
                blocks=blocks,power_checks=power_checks,unfolding_tests=count,control=control(),marked=actual_marked_block(),native=native_receipts())
if __name__=='__main__':print(json.dumps(run(),default=str,sort_keys=True,separators=(',',':')))
