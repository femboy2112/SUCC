"""Native atomic observer closure, Haar evidence and toy common-deck sigma relation."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations,product
from collections import Counter,defaultdict
from math import lcm,comb
import json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'principia_gradationis_fermionicae'))
import fermionica as gf
cc=gf.cc;mc=gf.mc
_,R,D,_,_=list(cc.talisman_rows(100))[-1]
MOD=243
assert D%MOD==0

def mark(w):
    n,A,C,_,_=cc.mark(w);return n,A,C,2**A,3**n

def deck(w,q):
    n,A,C,P,H=mark(w);x0,dx,y0,dy=cc.lattice(w)
    x=x0+dx*q;y=y0+dy*q
    assert (dx,dy)==(2*P,2*H)
    assert mc.trace(x,n)[0]==tuple(w) and mc.trace(x,n)[1][-1]==y
    assert P*y==H*x+C
    return x,y

def posterior(bank,x,n):
    w,xs=mc.trace(x,n);mass=bank[x];cur=bank.copy();out=[];p=F(1)
    for k,a in enumerate(w,1):
        pred=defaultdict(F)
        for z,v in cur.items():pred[mc.trace(z,k)[0][-1]]+=v
        old=sum(cur.values(),F());cur={z:v for z,v in cur.items() if mc.trace(z,k)[0]==w[:k]}
        prob=pred[a]/old;p*=prob
        m=sum(cur.values(),F())
        assert p==m and m>=mass
        n0,A,C,P,H=mark(w[:k]);r,mod=cc.cylinder(w[:k])
        assert cur=={z:v for z,v in bank.items() if z%mod==r}
        out.append(dict(k=k,a=a,prob=str(prob),prior_mass=str(m),posterior_atom=str(mass/m),haar_mass=str(F(1,P)),reference_ratio=str(m*P),fib_debt=55*k-34*A))
    return dict(x=x,word=w,states=xs,weight=str(mass),rows=out,remaining=len(cur))

def forecast(w,a):
    # Announced history-only mixture of fair binary valuation law and last-depth guess.
    m=w[-1] if w else 2
    return F(1,2)*F(1,2**a)+F(int(a==m),2)

def tail(w,K):
    m=w[-1] if w else 2
    return F(1,2**(K+1))+F(int(m>K),2)

def stopping(B,threshold):
    hit=[];nodes=0
    def visit(w,A,p,M):
        nonlocal nodes
        nodes+=1
        if M>=threshold:
            hit.append((w,A,p,M));return
        K=B-A
        if not K:return
        assert sum((forecast(w,a) for a in range(1,K+1)),F())+tail(w,K)==1
        for a in range(1,K+1):
            z=forecast(w,a)
            visit(w+(a,),A+a,p*z,M*z*2**a)
    visit((),0,F(1),F(1))
    risk=sum((F(1,2**A) for w,A,p,M in hit),F())
    capital=sum((p for w,A,p,M in hit),F())
    assert risk*threshold<=capital<=1
    count=0
    # Independent exhaustive odd source aperture; only crossings before total clock B.
    for x in range(1,2**(B+1),2):
        A=0;w=();M=F(1);y=x
        while A<B:
            y,a=mc.step(y)
            if A+a>B:break
            M*=forecast(w,a)*2**a;A+=a;w+=(a,)
            if M>=threshold:
                count+=1;break
    assert F(count,2**B)==risk
    return dict(B=B,threshold=threshold,nodes=nodes,hits=len(hit),risk=str(risk),capital=str(capital),direct_count=count)

def fibre_scan(maxA=14):
    checks=0;records=[];witnesses=[]
    for A in range(1,maxA+1):
        for n in range(1,A+1):
            fibres=defaultdict(list);P=2**A;H=3**n
            for S in combinations(range(1,A),n-1):
                w=gf.word(A,S);C=cc.explicit(w);x0,dx,y0,dy=cc.lattice(w)
                assert y0%3 and 0<y0<2*H and y0%2
                assert (P*y0-C)%H==0 and (P*y0-C)//H==x0
                fibres[y0].append(w);checks+=1
            N=comb(A-1,n-1);assert sum(map(len,fibres.values()))==N and len(fibres)<=2*3**(n-1)
            m=max(map(len,fibres.values()));lb=(N+2*3**(n-1)-1)//(2*3**(n-1))
            assert m>=lb
            # endpoint plus rank in fibre is reconstructive, including both signs.
            if m>1 and (len(witnesses)<7 or (A==maxA and n in (4,5,6))):
                y0=max(fibres,key=lambda y:len(fibres[y]));ww=fibres[y0]
                for q in (0,-1,2**32):
                    y=y0+2*H*q;xx=[]
                    for i,w in enumerate(ww):
                        x,_,_=mc.boundary(y,n,A,cc.explicit(w));assert deck(w,q)==(x,y);xx.append(x)
                        assert fibres[y0][i]==w
                    assert len(set(xx))==len(xx)
                    if q==0:witnesses.append(dict(A=A,n=n,y=y,words=ww,sources=xx))
            records.append(dict(A=A,n=n,words=N,terminal_fibres=len(fibres),max_fibre=m,pigeonhole=lb,bits=(m-1).bit_length(),fib_debt=55*n-34*A))
    return dict(words=checks,rows=records,witnesses=witnesses)

def local_ports(w,b,c):
    n,A,C,P,H=mark(w);x0,dx,y0,dy=cc.lattice(w);m=2**b;k=3**c;N=m*k
    seen=Counter();xrep=set();yrep=set()
    for q in range(N):
        x=x0+dx*q;y=y0+dy*q
        X=x%(dx*m);Y=y%(dy*k)
        assert (X-x0)//dx==q%m and (Y-y0)//dy==q%k
        xrep.add(X);yrep.add(Y);seen[X,Y]+=1
        if k>1:qrec=(q%m+m*((q%k-q%m)*pow(m,-1,k)%k))%N
        else:qrec=q%m
        assert qrec==q
    assert len(xrep)==m and len(yrep)==k and len(seen)==N and set(seen.values())=={1}
    return dict(w=w,b=b,c=c,deck_classes=N,binary_views=m,ternary_views=k,joint_views=len(seen))

def signed_mask(v):
    v=list(map(F,v));den=lcm(*(z.denominator for z in v));z=[int(a*den) for a in v]
    L=max(1,*map(abs,z));b=2**(2*L).bit_length();pairs=[]
    for a in z:
        ph=cc.masked_report(R,a,MOD);r=int(MOD*ph)
        w=a%b+b*((r-a%b)*pow(b,-1,MOD)%MOD)
        assert cc.signed_decode(w,b*MOD,L)==a
        assert cc.masked_report(R,a+MOD,MOD)==ph and (a+MOD)%b!=a%b
        pairs.append([a%b,str(ph)])
    return dict(denominator=den,binary=b,odd=MOD,bound=L,pairs=pairs)

def innovation(x,n,initial,mode):
    w,xs=mc.trace(x,n);pred=F(initial);actual=[];ph=[];zh=[F(x)-pred];f=[zh[0]];preds=[pred]
    assert pred.denominator&(pred.denominator-1)==0
    for i,a in enumerate(w):
        # Rule chooses depth without seeing a_i. The actual source is not used to choose it.
        b=(actual[-1] if actual else 2) if mode=='last' else int(mode)
        P=2**sum(actual);H=3**i
        err=F(xs[i])-pred
        assert zh[-1]==F(P,H)*err
        force=(3*pred+1)*(F(1,2**a)-F(1,2**b))
        pred1=(3*pred+1)/2**b;err1=F(xs[i+1])-pred1
        assert err1==F(3,2**a)*err+force
        incr=F(P*2**a,H*3)*force
        assert (incr==0)==(a==b)  # dyadic predictor cannot land on -1/3
        f.append(incr);zh.append(zh[-1]+incr)
        actual.append(a);ph.append(b);pred=pred1;preds.append(pred)
        assert zh[-1]==F(2**sum(actual),3**(i+1))*err1
        assert cc.apply(ph,F(initial))==pred
    native=cc.order(F(1,2),F(1,3),f)
    assert cc.order(F(-1,2),F(1,3),native)==f
    k=gf.fib_coeff(F(1,2),F(1,3),len(f));ki=gf.fib_coeff(F(-1,2),F(1,3),len(f))
    fib=gf.conv(k,f);assert gf.conv(ki,fib)==f
    assert cc.order(1,1,f)==zh
    n,A,C,P,H=mark(w)
    assert F(P*xs[-1],H)-F(C,H)==x
    assert F(xs[-1],x)==F(H,P)*(1+F(C,H*x))  # exact product-form real carry
    q=(x-cc.lattice(w)[0])//(2*P)
    return dict(x=x,n=n,mode=mode,initial=str(initial),word=w,predicted_word=ph,actual_marks=cc.mark(w),forecast_marks=cc.mark(ph),actual_debt=55*n-34*A,forecast_debt=55*n-34*sum(ph),states=xs,predicted=list(map(str,preds)),renormalized=list(map(str,zh)),force=list(map(str,f)),gamma=list(map(str,native)),fib_gamma=list(map(str,fib)),mask=signed_mask(f+zh+native+fib),full=gf.masks(A,gf.cuts(w),q,R,D))

# Toy prime-order group. Deliberately known log_g(h); insecure for binding.
ELL=7;PRIME=29;G=16;J=pow(G,3,PRIME)
assert pow(G,ELL,PRIME)==1 and G!=1 and J!=1

def commit(a,r):return pow(G,a%ELL,PRIME)*pow(J,r%ELL,PRIME)%PRIME

def group_map(w,z):
    _,_,_,P,H=mark(w);u,vq,vx,vy=z
    return (commit(u,vq),commit(2*P*u,vx),commit(2*H*u,vy))

def public(w,q,blind):
    x,y=deck(w,q)
    return (commit(q,blind[0]),commit(x,blind[1]),commit(y,blind[2]))

def adjusted(w,pub):
    Q,X,Y=pub;x0,_,y0,_=cc.lattice(w)
    assert all(0<v<PRIME and pow(v,ELL,PRIME)==1 for v in pub)
    return Q,X*pow(G,-x0,PRIME)%PRIME,Y*pow(G,-y0,PRIME)%PRIME

def prove(w,wit,nonce,c):
    return group_map(w,nonce),c,tuple((a+c*b)%ELL for a,b in zip(nonce,wit))

def verify(w,pub,tr):
    T,c,z=tr
    if not 0<=c<ELL or len(T)!=3 or len(z)!=4 or any(not 0<=v<ELL for v in z):return False
    if any(not 0<v<PRIME or pow(v,ELL,PRIME)!=1 for v in T):return False
    D=adjusted(w,pub)
    return group_map(w,z)==tuple(t*pow(d,c,PRIME)%PRIME for t,d in zip(T,D))

def simulate(w,pub,c,z):
    T=tuple(a*pow(b,-c,PRIME)%PRIME for a,b in zip(group_map(w,z),adjusted(w,pub)))
    return T,c,z

def extract(w,pub,a,b):
    T,c,z=a;U,d,v=b
    assert T==U and c!=d and verify(w,pub,a) and verify(w,pub,b)
    out=tuple((x-y)*pow(c-d,-1,ELL)%ELL for x,y in zip(z,v))
    assert group_map(w,out)==adjusted(w,pub)
    return out

def sigma_receipt():
    w=(1,2,1);q=-9;blind=(3,1,5);pub=public(w,q,blind);wit=(q%ELL,)+blind
    assert adjusted(w,pub)==group_map(w,wit)
    checks=0
    for c in range(ELL):
        real=Counter();sim=Counter()
        for z in product(range(ELL),repeat=4):
            a=prove(w,wit,z,c);b=simulate(w,pub,c,z)
            assert verify(w,pub,a) and verify(w,pub,b)
            real[a]+=1;sim[b]+=1;checks+=1
        assert real==sim
    nonce=(1,2,3,4);a=prove(w,wit,nonce,1);b=prove(w,wit,nonce,4)
    assert extract(w,pub,a,b)==wit
    T,c,z=a;bad=(T,c,(z[0],z[1],(z[2]+1)%ELL,z[3]))
    assert not verify(w,pub,bad)
    # Same committed values mod ELL, but x shifted by one full source cylinder times ELL.
    n,A,C,P,H=mark(w);x,y=deck(w,q);xx=x+2*P*ELL
    assert commit(xx,blind[1])==pub[1] and mc.trace(xx,n)[0]==w
    assert mc.trace(xx,n)[1][-1]!=y and P*y-H*xx-C!=0
    return dict(word=w,params=dict(order=ELL,modulus=PRIME,g=G,h=J),public=pub,matched_transcripts=checks,transcript=a,second=b,extracted=wit,mutation=bad,alias=dict(x=x,y=y,x_alias=xx,defect=P*y-H*xx-C),warning='Known discrete log; toy HVZK relation only, not integer soundness or deployment')

def run():
    bank={2*i+1:F(abs(i)+1,1) for i in range(-31,32)}
    Z=sum(bank.values(),F());bank={k:v/Z for k,v in bank.items()}
    posterior_rows=[posterior(bank,x,12) for x in (-61,-17,-1,1,27,31,63)]
    assert all(r['remaining']==1 for r in posterior_rows)
    rails=[]
    for k in (4,10,25,50):
        x=2**(k+1)-1;w,xs=mc.trace(x,k)
        assert w==(1,)*k and xs[-1]==2*3**k-1>x
        rails.append(dict(k=k,x=x,y=xs[-1],fib_debt=21*k,haar_mass=str(F(1,2**k))))
    fixtures=[(1,8,1,'2'),(-1,8,-1,'1'),(27,12,1,'last'),(-17,10,-1,'last'),(2**21-1,20,2**21-1,'1')]
    tapes=[innovation(*args) for args in fixtures]
    assert all(not any(F(z) for z in tapes[i]['force']) for i in (0,1,4))
    assert any(F(z) for z in tapes[2]['force'][1:])
    # A successful forecast can have nonzero renormalized initial error.
    z=innovation(2**11-1,10,1,'1')
    assert len(set(z['renormalized']))==1 and F(z['renormalized'][0])!=0
    return dict(posterior=posterior_rows,stopping=[stopping(B,t) for B in (8,10,12) for t in (2,4,8)],fibres=fibre_scan(),ports=[local_ports(w,b,c) for w in [(1,),(2,2),(1,3,2),(3,1,4)] for b,c in ((0,0),(1,2),(3,3))],rails=rails,tapes=tapes,constant_error=z,sigma=sigma_receipt(),source_row=100)

if __name__=='__main__':
    r=run();Path(__file__).with_name('receipt.json').write_text(json.dumps(r,indent=2,default=str)+'\n')
    print('fibres',r['fibres']['words'],'sigma matched transcripts',r['sigma']['matched_transcripts'])
    print('stopping',r['stopping'][-3:])
    print('rail',r['rails'][-1])
