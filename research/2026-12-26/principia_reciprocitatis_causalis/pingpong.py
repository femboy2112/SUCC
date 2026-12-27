"""Exact marked ping-pong, prefix group minimum and mixed-radix carry probes."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import comb, factorial
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'principia_confluentiae_ramorum'))
import confluence as cr
import dynamic_sieve as ds
cc=cr.cc
tr=cr.tr

def ball(w,x):
    n,A,C,H,P,_=cr.mark(w)
    xw,dx,yw,dy=cc.lattice(w)
    if x<xw or (x-xw)%dx:raise ValueError('not on source cylinder')
    k=(x-xw)//dx;y=yw+dy*k
    assert x==xw+2*P*k and P*y==H*x+C and 0<yw<2*H
    return (xw,yw,k,y,A,C)

def departure(x,z):
    if x<=z or z<=0 or x%2!=1 or z%2!=1:raise ValueError('ordered positive odds')
    d=cc.valuation(x-z);u=x;v=z;A=0;w=[]
    while True:
        p,a=cc.step(u);q,b=cc.step(v)
        if a!=b:
            assert d==A+min(a,b) and A<d and ball(w,x)[2]>0
            return (d,tuple(w),A,a,b)
        assert A+a<d
        w.append(a);A+=a;u,v=p,q

def dlog(unit,m):
    if m<1 or unit%3==0:raise ValueError('unit and positive depth required')
    t=1 if unit%3==2 else 2;period=2;mod=3
    for _ in range(1,m):
        mod*=3
        t=next(t+j*period for j in range(3) if pow(2,t+j*period,mod)==unit%mod)
        period*=3
    assert 1<=t<=period and pow(2,t,mod)==unit%mod
    return t

def branch_min(z,n):
    """Exact minimum over all positive B-preimages congruent to z mod 3**n."""
    if n<0:raise ValueError('negative prefix')
    r,b,t,y,*_=tr.branch(z);best=(z,r,t)
    for rp in range(1,(z+1).bit_length()):
        h=3**rp;m=h*3**n
        rhs=(pow(2,-rp,m)*h*(z+1)-1)*pow(y,-1,m)%m
        tp=dlog(rhs,n+rp)
        # Rejection before exponentiation: 2**tp*y+1 <= h*(best+1)/2**rp.
        cap=((best[0]+1)*h)//(2**rp*y)
        if tp>=cap.bit_length():continue
        num=2**tp*y+1
        assert num%h==0
        v=2**rp*(num//h)-1
        assert v>0 and v%2 and (v-z)%3**n==0
        rr,bb,tt,yy,*_=tr.branch(v)
        assert (rr,tt,yy)==(rp,tp,y)
        if v<best[0]:best=(v,rp,tp)
    return best

def peel(z,n):
    r,b,t,y,*_=tr.branch(z);s=cc.valuation(z+1,3)
    if s<=n:return z
    d=s-n;v=(z+1)//3**d*2**d-1
    assert 0<v<z and (v-z)%3**n==0 and tr.branch(v)[3]==y
    return v

def get_witness(x,w):
    xw,yw,k,z,A,C=ball(w,x)
    if k==0:return None
    zp,rp,tp=branch_min(z,len(w))
    if zp>=z:return None
    xp=cr.inverse(w,zp)
    assert 0<xp<x and x-xp< x
    r,b,t,y,*_=tr.branch(z)
    u=tuple(w)+tr.block_word(r,t);v=tuple(w)+tr.block_word(rp,tp)
    assert cc.itinerary(x,len(u))[0]==u and cc.itinerary(xp,len(v))[0]==v
    assert cc.itinerary(x,len(u))[1][-1]==cc.itinerary(xp,len(v))[1][-1]==y
    return (x,xp,u,v,y,z,zp,tuple(w))

def bipolar(x,w):
    ww,ys=cc.itinerary(x,len(w));assert ww==tuple(w)
    Q=F(1); Y=[F(x+1)];Z=[F(x-1)];Fy=Y[:];Fz=Z[:];Qs=[Q]
    for a,y in zip(w,ys[1:]):
        Fy.append(Q*F(2**a-2,4));Fz.append(Q*F(4-2**a,4));Q*=F(2**a,4)
        Y.append(Q*(y+1));Z.append(Q*(y-1));Qs.append(Q)
    for seq,force in ((Y,Fy),(Z,Fz)):
        assert cc.order(1,F(3,4),force)==seq and cc.order(-1,F(3,4),seq)==force
        for s in (F(1,2),F(3,2)):
            assert cc.order(-s,F(3,4),cc.order(s,F(3,4),force))==force
    return Qs,Y,Z,Fy,Fz

def cut_seam(w,n):
    u,v=w[:n],w[n:];_,A,C,H,P,_=cr.mark(u);_,B,D,K,S,_=cr.mark(v)
    h2,r2=divmod(C,P);h3,r3=divmod(D,K);M0=P*K
    omega,r=divmod(K*r2+P*r3,M0)
    total=cr.mark(w)[2]
    assert omega in (0,1) and total==r+M0*(h2+h3+omega)==K*C+P*D
    assert r2==pow(K,-1,P)*total%P and r3==pow(P,-1,K)*total%K
    return dict(prefix=u,suffix=v,marks=((H,P,C),(K,S,D)),residues=(r2,r3),quotients=(h2,h3),overflow=omega,residue=r,total=total)
    
def phase_witness(row,R,d):
    x,xp,u,v,y,z,zp,w=row
    n,A,C,H,P,_=cr.mark(u);m,B,D,K,S,_=cr.mark(v)
    X,Y=H*x+C,K*xp+D
    delta=S*X-P*Y;assert delta==0
    L=S*X+P*Y
    phase=lambda e:cc.masked_report(R,e,d)
    assert phase(delta)==(S*(H*phase(x)+phase(C))-P*(K*phase(xp)+phase(D)))%1
    Qs,Ly,Lz,fy,fz=bipolar(x,u);Rs,Ry,Rz,gy,gz=bipolar(xp,v)
    assert Lz[-1]*Rs[-1]==Rz[-1]*Qs[-1] and Ly[-1]*Rs[-1]==Ry[-1]*Qs[-1]
    # Nonzero mutation to the cross-residual; zero mod d but not zero on signed lift.
    b=2**max(1,(2*L).bit_length()-d.bit_length()+2);M=b*d
    assert M>2*L and d<=L
    for e in (delta,d,-d):
        assert phase(e)==0
        residue=(e%b+b*((int(phase(e)*d)-e%b)*pow(b,-1,d)%d))%M
        assert cc.signed_decode(residue,M,L)==e
    seams=[cut_seam(u,len(w)),cut_seam(v,len(w))]
    cutlaws=[]
    for word in (u,v):
        for shape in (F(1,2),F(2)):
            diag,ind,defect=cc.cut_defect(word,shape,F(1,3))
            assert diag==cc.mark(word)[2] and ind-diag==defect
            cutlaws.append([str(shape),str(diag),str(ind),str(defect)])
    return dict(x=x,xp=xp,u=u,v=v,y=y,z=z,zp=zp,cut=w,seams=seams,common_cut_gamma=cutlaws,marks=((H,P,C),(K,S,D)),signed_residual=delta,moduli=(b,d),bound=L,phase_reports={str(k):str(phase(k)) for k in (x,xp,C,D,delta,d,-d)},
                precisions=([str(q) for q in Qs],[str(q) for q in Rs]),bipolar=([str(q) for q in Ly],[str(q) for q in Lz],[str(q) for q in Ry],[str(q) for q in Rz]),
                forces=([str(q) for q in fy],[str(q) for q in fz],[str(q) for q in gy],[str(q) for q in gz]),departure=departure(x,xp))

def M(m,q,r):
    # coefficient convolution, independent direct digit enumeration in test.
    coeff=[1]
    for _ in range(m):
        nxt=[0]*(len(coeff)+q-1)
        for i,c in enumerate(coeff):
            for j in range(q):nxt[i+j]+=c
        coeff=nxt
    return [[F(coeff[k],q**(m-1)) if 0<=(k:=r+q*d-c)<len(coeff) else F() for d in range(m)] for c in range(m)]
def mul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def mixed():
    squares=moments=controls=0
    for m in range(2,7):
        a=[M(m,2,r) for r in range(2)];b=[M(m,3,r) for r in range(3)]
        for R in range(6):
            direct=M(m,6,R)
            assert mul(a[R%2],b[R//2])==direct==mul(b[R%3],a[R//3])
            squares+=1
            for ell in range(1,m):
                nu=[(-1)**(ell-j)*comb(ell,j) if j<=ell else 0 for j in range(m)]
                nxt=[sum(nu[i]*direct[i][j] for i in range(m)) for j in range(m)]
                assert sum(nxt[j]*j**ell for j in range(m))==F(factorial(ell),6**ell)
                assert all(sum(nxt[j]*j**l for j in range(m))==0 for l in range(ell))
                moments+=1
    for n in range(-400,401):
        for j in range(1,8):
            q=6**j
            assert (n+1)//q-n//q==int((n+1)%q==0);controls+=1
    for j in range(1,8):assert (-1+1)//6**j-(-1)//6**j==1
    return squares,moments,controls

def brute_checks(limit=1000):
    c=0
    for z in range(1,limit,2):
        y=tr.branch(z)[3]
        for n in range(4):
            j=next(j for j in range(1,z+1,2) if (j-z)%3**n==0 and tr.branch(j)[3]==y)
            assert branch_min(z,n)[0]==j;c+=1
    return c

def selected(lo=3,hi=20000,depth=6):
    counts=[0]*depth; unique=0; first0=0; after=0; checked=0; peels=0;samples=[]
    _,R,L,_,_=list(cc.talisman_rows(100))[-1];d=81;assert L%d==0
    for x in range(lo|1,hi,2):
        w=();z=x;found=False
        for n in range(depth):
            if z<x or z==1:break
            _,_,k,actual,_,_=ball(w,x);assert actual==z
            if k==0:
                # A smaller same-prefix odd source cannot exist, independent of suffix.
                after+=1;assert z<2*3**n;break
            checked+=1
            zp=peel(z,n)
            if zp<z:
                assert cr.inverse(w,zp)<x;peels+=1
            row=get_witness(x,w)
            if row:
                counts[n]+=1;found=True
                if n==0:first0+=1
                if len(samples)<32 or all(len(s['cut'])!=n for s in samples):
                    samples.append(phase_witness(row,R,d))
            z,a=cc.step(z);w+= (a,)
        unique+=found
    return dict(lo=lo,hi=hi,depth=depth,cut_witnesses=counts,unique_seeds=unique,cut0=first0,extra_seeds=unique-first0,checked=checked,exhaustion_stops=after,peels=peels,samples=samples)

def crossings(lo=3,hi=1000000,cap=2000):
    found=zero=nonzero=near=bad=0;maxn=0
    for x in range(lo|1,hi,2):
        z=x;P=H=1;C=0
        for n in range(1,cap+1):
            z,a=cc.step(z);C=3*C+P;H*=3;P<<=a
            if P>H:
                k=x//(2*P);J=(x-z)//2
                assert P*z==H*x+C and 6*J>6*(P-H)*k-n
                if k and 6*(P-H)>=n:assert J>0
                zero+=k==0;nonzero+=k>0;near+=6*(P-H)<n;bad+=z>=x;found+=1;maxn=max(maxn,n);break
    return dict(lo=lo,hi=hi,cap=cap,found=found,unresolved=(hi-(lo|1)+1)//2-found,k0=zero,k_positive=nonzero,near_resonance=near,non_descent=bad,max_n=maxn)

def matched_sieve(N=10,K=32):
    # Parent bank FIRST; retain all tails, and test genuinely additional peel certificates.
    h=1;bank=ds.dp_bank(N+h,K);H=[3**n for n in range(N+h+1)];P=[2**a for a in range(K+1)]
    inv=[[pow(p,-1,k) for p in P] for k in H];J=3;residual=F(1,6);nodes=[(1,1,(1,),j,True) for j in (0,1)];rows=[]
    for n in range(1,N+1):
        keep=[];bc=pc=0;rm=F()
        for A,C,w,j,opened in nodes:
            s=(H[n]*j+C)*inv[n+h][A]%H[n+h];y=s if s%2 else s+H[n+h]
            win=False
            for m in range(n+h+1):
                v=bank[m].get(s%H[m])
                if v is None:continue
                B,D,vw=v;E=H[m]*P[A]-H[n]*P[B];F0=H[n]*D-H[m]*C
                if E>=0 and E*y+F0>0:
                    assert cr.inverse(w,y)>cr.inverse(vw,y)
                    win=True;bc+=1;break
            if not win and (s+1)%H[n+1]==0:
                z=2*((y+1)//3)-1
                assert cr.inverse(w,z)<cr.inverse(w,y) and tr.branch(z)[3]==tr.branch(y)[3]
                win=True;pc+=1
            if win:rm+=F(1,P[A]*J*(2 if opened else 1))
            else:
                for a in ((1,2) if opened else range(1,K-A+1)):
                    if A+a<=K:keep.append((A+a,3*C+P[A],w+(a,),j,opened and a==1))
        residual-=rm;nodes=keep;rows.append(dict(depth=n,bank=bc,additional_peels=pc,upper=str(residual)))
    return rows

def poles(limit=10000):
    k=0
    for x in range(3,limit,2):
        H=P=1;C=0;y=x
        for n in range(1,16):
            y,a=cc.step(y);C=3*C+P;H*=3;P<<=a
            for p in (-1,1):
                E=C+(H-P)*p
                assert P*(y-p)==H*(x-p)+E
                if P.bit_length()-1>cc.valuation(x-p):
                    assert cc.valuation(E)==cc.valuation(x-p);k+=1
    return k

def run():
    # 27's unread index reaches zero at endpoint 47; direct forward growth persists.
    sample=[];w=();y=27
    for _ in range(10):
        y,a=cc.step(y);w+=(a,);sample.append(ball(w,27))
    assert sample[2][2:4]==(0,47)
    for r in range(3,18,2):
        x=2**r-1;assert tr.branch(x)[3]>x and branch_min(x,0)[0]==x
    N,R,L,K,lanes=list(cc.talisman_rows(100))[-1]
    return dict(talisman_source=dict(row=N,R=str(R),D=L,K=K,lanes=[str(l) for l in lanes]),mixed=mixed(),brute=brute_checks(),selected=selected(),holdout=selected(100001,110001,8),
                crossing=crossings(),crossing_holdout=crossings(1000001,1100001),sieve=matched_sieve(),
                binary_pole_orders=poles(),seed27=sample)
if __name__=='__main__':print(json.dumps(run(),indent=2))
