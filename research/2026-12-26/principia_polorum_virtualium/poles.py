"""Virtual ternary pole chart, exact selected transport and trapping rigidity."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'principia_reciprocitatis_causalis'))
import pingpong as rc
cc=rc.cc
cr=rc.cr
tr=rc.tr

def log4(u,m):
    """Unique k mod 3**m, 4**k=u mod 3**(m+1)."""
    if m<0 or u%3!=1:raise ValueError('log4 chart 1+3Z3')
    k=0;period=1;mod=3;digits=[]
    for _ in range(m):
        mod*=3
        d=next(d for d in range(3) if pow(4,k+d*period,mod)==u%mod)
        k+=d*period;period*=3;digits.append(d)
    assert pow(4,k,mod)==u%mod
    return k,tuple(digits)

def chart(y,m):
    if y<=0 or y%2!=1 or y%3==0:raise ValueError('positive odd ternary unit')
    a=1 if y%3==2 else 2
    ell,_=log4(2**a*y,m)
    return a,(-ell)%3**m

def reconstruct(a,theta,m):
    if a not in (1,2) or not 0<=theta<3**m:raise ValueError('canonical phase')
    mod=3**(m+1)
    return pow(2,-a,mod)*pow(4,-theta,mod)%mod

def rail(y,k):
    a,_=chart(y,0)
    if k<0:raise ValueError('positive rail index')
    x=(2**a*4**k*y-1)//3
    assert cc.step(x)==(y,a+2*k)
    return x

def anchor(y,h):
    a,theta=chart(y,h)
    return rail(y,theta),a+2*theta,theta

def transport(x,m):
    y,v=cc.step(x);a,theta=chart(y,m);k=(v-a)//2
    phi,digits=log4(3*x+1,m)
    wrap,r=divmod(k-phi,3**m)
    assert theta==r and v==a+2*k and k>=0
    assert reconstruct(a,theta,m)==y%3**(m+1)
    # Exact phase-distance iff within observation aperture.
    dist=cc.valuation(x,3);res=(k-theta)%3**m
    assert (res==0)==(dist>=m)
    if res:assert cc.valuation(res,3)==dist
    return dict(x=x,y=y,v=v,a=a,k=k,theta=theta,phi=phi,phi_digits=digits,wrap=wrap,m=m,depth=dist)

def anchor_bridge(y,m):
    a,theta=chart(y,m+1);c,aa,k=anchor(y,1)
    u=(3*c+1)*pow(64,-1,3**(m+2))%3**(m+2)
    # log4(u) divisible by3, then log64 = log4/3 (mod3**m).
    ell,_=log4(u,m+1);assert ell%3==0
    xi=ell//3
    assert (k-3*(xi+1)-theta)%3**(m+1)==0
    assert aa==a+2*k and aa<=6 and c%3==0
    return c,k,xi

def payload(w,x,m):
    xw,yw,k,y,A,C=rc.ball(w,x);n=len(w)
    if n==0:raise ValueError('nonempty word')
    a,theta=chart(y,m);aw,theta0=chart(yw,m)
    assert a==aw
    if m+1<n:
        assert theta==theta0
        return (k,0,0)
    h=m+1-n;mod=3**(m+1);rr=reconstruct(a,theta,m)
    # rr-yw divisible by 3**n, even factor inverted on h-trit quotient.
    assert (rr-yw)%3**n==0
    kmod=((rr-yw)//3**n)*pow(2,-1,3**h)%3**h
    assert kmod==k%3**h
    if k:
        vd=n-1+cc.valuation(k,3)
        assert (theta==theta0)==(vd>=m)
    else:assert theta==theta0
    return k,h,kmod

def threshold(h):
    if h<1:raise ValueError('pole window depth')
    t0=2*3**(h-1);r=1;H=3;P=2;T=2**t0
    while H<=(P-1)*T:
        r+=1;H*=3;P*=2
    return r,3**h*P,t0

def trapped_branch(x,h):
    Q=3**h
    if (x+1)%Q:raise ValueError('not in pole window')
    r,b,t,y,*_=tr.branch(x)
    if (y+1)%Q:return None
    R,L,t0=threshold(h)
    assert t%t0==0
    if y>=x:
        assert r>=R and x+1>=L
    if x+1<L:assert y<x
    return y,r,t,R,L

def hostile(h):
    """Construct expanding B branch staying in -1 window, exact CRT."""
    R,L,t=threshold(h)
    # choose r with 3**r>2**(r+t), strict expansion for all b.
    r=R
    while 3**r<=2**(r+t):r+=1
    # exact t and next pole depth: 3**r b=1+2**t mod 2**(t+1)? for odd y,
    # 3**r b-1=2**t mod2**(t+1). To keep y+1 divisible Q, need numerator
    # congruent -2**t mod Q, but 3**r*b=0 modQ for r>=h and 2**t=1 modQ.
    assert r>=h and pow(2,t,3**h)==1
    mod2=2**(t+1);bb=(1+2**t)*pow(3**r,-1,mod2)%mod2
    b=3**h*((bb*pow(3**h,-1,mod2))%mod2)
    x=2**r*b-1; y,rr,tt,_,_=trapped_branch(x,h)
    assert y>x and (rr,tt)==(r,t)
    return dict(h=h,r=r,t=t,x=x,y=y,minimum_r=R,minimum_entry_plus1=L)

def phase_mask(w,x,m,R,D):
    d=3**(m+1)
    if D%d:raise ValueError('odd aperture not born')
    xw,yw,k,y,A,C=rc.ball(w,x);n=len(w)
    residue=int(cc.masked_report(R,y,d)*d)
    assert residue==y%d
    a=1 if residue%3==2 else 2
    ell,_=log4(2**a*residue,m);theta=(-ell)%3**m
    assert (a,theta)==chart(y,m)
    if m+1<n:return None
    _,h,r=payload(w,x,m);p3=3**h
    assert r==k%p3
    # Combine ternary payload aperture with independent binary residue; signed controls.
    L=max(1,k+3**h);p2=2**max(1,(2*L).bit_length()-p3.bit_length()+2)
    M=p2*p3;assert M>2*L
    z=(k%p2+p2*((r-k%p2)*pow(p2,-1,p3)%p3))%M
    assert cc.signed_decode(z,M,L)==k
    # alias in phase alone, discriminated by binary complement.
    alias=k+p3
    assert alias%p3==r and alias%p2!=k%p2
    return dict(x=x,w=w,y=y,k=k,h=h,phase=theta,chart=a,mask=str(cc.masked_report(R,y,d)),moduli=(p2,p3),bound=L,alias=alias)

def gamma_lift(x,n,m):
    w,ys=cc.itinerary(x,n)
    rows=[transport(z,m) for z in ys[:-1]]
    Qs,Y,Z,Fy,Fz=rc.bipolar(x,w)
    fields=('v','a','k','theta','phi','wrap','depth')
    channels={}
    for field in fields:
        vals=[r[field] for r in rows];mixed=cc.order(F(1,2),F(1,3),vals)
        assert cc.order(F(-1,2),F(1,3),mixed)==list(map(F,vals))
        channels[field]=[str(v) for v in mixed]
    seams=[rc.cut_seam(w,j) for j in range(n+1)]
    return dict(x=x,w=w,rows=rows,channels=channels,precisions=[str(v) for v in Qs],Y=[str(v) for v in Y],Z=[str(v) for v in Z],Fy=[str(v) for v in Fy],Fz=[str(v) for v in Fz],seams=seams)

def run():
    checks=0; bridges=0; fibers=0; local=0; nonpole=0; confined=0; expanding=0
    # All residues of the inverse chart, including negative pole addresses in Z3.
    for m in range(1,7):
        for t in range(3**m):
            for a in (1,2):
                rr=reconstruct(a,t,m);ell,_=log4(2**a*rr,m)
                assert (-ell)%3**m==t;checks+=1
    for lo,hi in ((1,20000),(100001,104001)):
        for x in range(lo,hi,2):
            row=transport(x,6);local+=1
            y=row['y'];anchor_bridge(y,5);bridges+=1
            w,ys=cc.itinerary(x,5)
            for i in range(1,6):
                for m in (1,3,6):payload(w[:i],x,m);fibers+=1
            for h in range(1,5):
                q=3**h
                if x%q==y%q and x%q!=q-1:
                    assert row['v']>=2 and (y-1)*4<=(x-1)*3;nonpole+=1
                if (x+1)%q==0:
                    b=trapped_branch(x,h)
                    if b:
                        confined+=1;expanding+=b[0]>=x
    # Independently brute-check finite rail and lifting by direct powers.
    lifts=0
    for y in range(1,256,2):
        if y%3==0:continue
        a,_=chart(y,0)
        for h in range(4):
            z,v,k=anchor(y,h)
            brute=next(j for j in range(3**h) if (2**a*4**j*y-1)%3**(h+1)==0)
            assert k==brute and z%3**h==0;lifts+=1
    # Actual Talisman source, moderate born ternary depths.
    N,R,D,K,lanes=list(cc.talisman_rows(100))[-1]
    masks=[]
    for x in (7,15,27,31,127,871,6171,837799):
        w,_=cc.itinerary(x,3)
        for i in range(1,4):
            for m in (1,2,3):
                if D%3**(m+1)==0:
                    z=phase_mask(w[:i],x,m,R,D)
                    if z:masks.append(z)
    return dict(chart_checks=checks,transport_edges=local,anchor_bridges=bridges,payload_checks=fibers,nonpole_edges=nonpole,confined_branches=confined,expanding_confined=expanding,brute_anchors=lifts,
                thresholds=[dict(h=h,R=threshold(h)[0],height=str(threshold(h)[1]),t=threshold(h)[2]) for h in range(1,7)],
                hostile=[hostile(h) for h in range(1,6)],
                talisman_source=dict(N=N,R=str(R),D=D,K=K,lanes=[str(a) for a in lanes]),masks=masks,gamma=[gamma_lift(x,8,5) for x in (1,7,15,27,31,871,6171,837799)])
if __name__=='__main__':print(json.dumps(run(),indent=2))
