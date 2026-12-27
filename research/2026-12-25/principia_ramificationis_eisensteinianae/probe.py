"""Exact chart, order, deck and norm-fibre certificates for RE-01--07."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, gcd, isqrt, lcm, prod
from pathlib import Path
from collections import Counter
from importlib.util import spec_from_file_location, module_from_spec
import gzip, hashlib, json

ROOT=Path(__file__).resolve().parent
def load(name,path):
    spec=spec_from_file_location(name,path);m=module_from_spec(spec);spec.loader.exec_module(m);return m
CS=load("re_cs",ROOT.parent/"principia_caloris_successoris/probe.py")
TG,NP=CS.TG,CS.NP
I=((1,0),(0,1))
J=((0,-1),(1,0))
M=((0,-1),(1,-1))
def transpose(A):return tuple(zip(*A))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mm(A,B):return tuple(tuple(dot(row,col) for col in transpose(B)) for row in A)
def mv(A,x):return tuple(dot(row,x) for row in A)
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def inv(A):
    (a,b),(c,d)=A
    return tuple(tuple(F(v,det(A)) for v in row) for row in ((d,-b),(-c,a)))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def scale(k,x):return tuple(k*a for a in x)
def gram(t):return ((1,-F(t)/2),(-F(t)/2,1))
def chart(u):
    """Rational unit-circle parametrization of a subset of the causal chart."""
    u=F(u);return ((F(1),-2*u/(1+u*u)),(F(0),(1-u*u)/(1+u*u)))
def param(u):return 4*u/(1+u*u)
def mul(t,x,y):
    a,b=x;c,d=y;return (a*c-b*d,a*d+b*c-t*b*d)
def norm(t,x):return dot(x,mv(gram(t),x))
def conj(t,x):a,b=x;return (a-t*b,-b)
def shape(t):return (1+F(t)/2)/(1-F(t)/2)
def compose(t,s):return (t+s)/(1+t*s/4)
def roots(s,r,p):return tuple(x for x in range(p) if (x*x+s*x+r*r)%p==0)
def modv(x,q):return tuple(v-q*(v//q) for v in x)
def charts():
    us=[F(0),F(1,16),F(1,8),F(1,5),F(1,4)]
    ts=[param(u) for u in us]
    for rotor,t,order in [(J,F(0),4),(M,F(1),3)]:
        G=gram(t);assert mm(mm(transpose(rotor),G),rotor)==G
        r=I
        for k in range(1,order+1):
            r=mm(r,rotor);assert (r==I)==(k==order)
        # Entrywise comparison verifies the invariant metric equations on a finite grid.
        for a,b,c in product(range(1,5),range(-4,5),range(1,5)):
            H=((a,b),(b,c))
            if det(H)>0:
                assert (mm(mm(transpose(rotor),H),rotor)==H)==(a==c and b==-t*a/2)
    out=[]
    x=(F(4,7),F(-5,3));ell=(F(7,3),F(2,9));Fmap=((2,1),(1,1));shift=(F(1,3),F(-2,5))
    for u,v in product(us,repeat=2):
        A,B=chart(u),chart(v);s,t=param(u),param(v);G,H=gram(s),gram(t)
        assert mm(transpose(A),A)==G and mm(transpose(B),B)==H
        U=mm(inv(B),A);D=transpose(inv(U));y=mv(U,x)
        assert mm(mm(transpose(U),H),U)==G
        assert dot(mv(D,ell),y)==dot(ell,x)
        assert norm(t,y)==norm(s,x)
        assert dot(mv(D,ell),mv(inv(H),mv(D,ell)))==dot(ell,mv(inv(G),ell))
        z=add(mv(mm(mm(inv(B),Fmap),A),x),mv(inv(B),shift))
        assert mv(B,z)==add(mv(Fmap,mv(A,x)),shift)
        assert mv(inv(U),y)==x
        assert shape(compose(s,t))==shape(s)*shape(t)
        W=mm(J,B)
        assert mm(transpose(W),W)==H and mm(inv(W),A)!=U
        out.append(dict(s=s,t=t,U=U,D=D,rotated_U=mm(inv(W),A),affine=z))
    for a,b,c in product(us,repeat=3):
        A,B,C=map(chart,(a,b,c))
        assert mm(mm(inv(C),B),mm(inv(B),A))==mm(inv(C),A)
    return out
def order_rows():
    out=[]
    for t in [F(0),F(1),F(1,2),F(2,3),F(3,7),F(7,11),F(16,65)]:
        s,r=t.numerator,t.denominator
        vs=[(F(a),F(b)) for a,b in product(range(-2,3),repeat=2)]
        for x,y in product(vs,repeat=2):
            assert norm(t,mul(t,x,y))==norm(t,x)*norm(t,y)
            assert mul(t,x,conj(t,x))==(norm(t,x),0)
            for z in [(F(2,3),F(-1,2)),(1,0),(0,1)]:
                assert mul(t,mul(t,x,y),z)==mul(t,x,mul(t,y,z))
        decisions=[]
        for d in range(1,2*r+2):
            w=mul(t,(0,d),(0,d));closed=w[1]%d==0
            assert closed==(d%r==0);decisions.append((d,w,closed))
        pr=[]
        for p in [2,3,5,7,11,13,17,19,23,31,53,61]:
            rs=roots(s,r,p)
            if p==2:assert len(rs) in (0,1,2)
            else:assert len(rs)==1+sum(1 for z in range(1,p) if z*z%p==(s*s-4*r*r)%p)-int((s*s-4*r*r)%p!=0)
            if r%p==0:assert set(rs)=={0,-s%p} and len(rs)==2
            pr.append((p,rs))
        out.append(dict(t=t,index=r,discriminant=s*s-4*r*r,closure=decisions,roots=pr))
    return out
def deck(path,bank):
    r=[modv(x,1) for x in path]
    floors=[sub(x,y) for x,y in zip(path,r)]
    seams=[sub(b,a) for a,b in zip(floors,floors[1:])]
    rec=[path[0]]
    for a,b,k in zip(r,r[1:],seams):rec.append(add(rec[-1],add(sub(b,a),k)))
    assert rec==path
    Q=lcm(*bank);hidden=[add(x,(Q,-2*Q)) for x in path]
    assert all(modv(x,q)==modv(y,q) for x,y in zip(path,hidden) for q in bank)
    assert all(modv(x,Q+1)!=modv(y,Q+1) for x,y in zip(path,hidden))
    projections={q:[modv(x,q) for x in path] for q in bank+[Q+1]}
    for q,d in product(bank,repeat=2):
        if d%q==0:assert [modv(x,q) for x in projections[d]]==projections[q]
    for u in [F(0),F(1,8),F(1,4)]:
        A=chart(u)
        for x in path:
            for q in bank:
                a=mv(A,x);b=mv(A,modv(x,q));v=mv(inv(A),sub(a,b))
                assert all(k%q==0 for k in v)
    if len(path)>1:
        missing=add(rec[0],sub(r[1],r[0]))
        if seams[0]!=(0,0):assert missing!=path[1]
    return dict(path=path,base=r,initial=path[0],seams=seams,Q=Q,hidden=hidden,projections=projections)
def cyclo(p,e):
    q=p**e;m=p**(e-1);d=q-m
    coeff=[sum(comb(j*m,k) for j in range(p) if j*m>=k) for k in range(d+1)]
    assert coeff[0]==p and coeff[-1]==1 and all(v%p==0 for v in coeff[:-1])
    return coeff
def cyclo_pairs(p,e,centers):
    q=p**e;out=[]
    for a,b in combinations(centers,2):
        delta=(a-b)%q;d=CS.clipped(delta,p,e)
        order=q//gcd(q,delta)
        assert order==p**(e-d)
        val=None if d==e else F(1,(p-1)*p**(e-d-1))
        out.append((a,b,d,order,val))
    return out
def character(p,disc):
    if disc==-4:return 0 if p==2 else (1 if p%4==1 else -1)
    if disc==-3:return 0 if p==3 else (1 if p%3==1 else -1)
    raise ValueError(disc)
def local(p,a,disc):return sum(character(p,disc)**j for j in range(a+1))
def fibre(a):
    rows=[(p,e,character(p,-4),character(p,-3),local(p,e,-4),local(p,e,-3)) for p,e in sorted(a.items())]
    g=prod(row[-2] for row in rows);h=prod(row[-1] for row in rows)
    return dict(factors=rows,g=g,e=h,joint=g*h,blockG=[r[0] for r in rows if not r[-2]],blockE=[r[0] for r in rows if not r[-1]])
def completion(a):
    raw=prod(p**e for p,e in a.items())
    b={p:1 for p,e in a.items() if e%2 and -1 in (character(p,-4),character(p,-3))}
    c=prod(b);f=Counter(a);f.update(b)
    lifted=fibre(f);assert lifted["joint"]>0
    assert TG.add(TG.address_factors(a),TG.address_factors(b))==TG.address_factors(f)
    assert TG.decode(TG.address_factors(f))==raw*c
    return dict(b=c,K=raw*c,correction_factors=sorted(b.items()),correction_address=TG.address_factors(b),completed_fibre=lifted)
def completion_tests(N):
    rows=[]
    for n in range(1,N+1):
        d=completion(TG.factor(n));b=d["b"]
        assert all(fibre(TG.factor(n*c))["joint"]==0 for c in range(1,b))
        assert d["K"]%n==0 and completion(TG.factor(d["K"]))["b"]==1
        rows.append((n,b,d["K"]))
    for n,b,k in rows:
        for m,c,l in rows:
            if n<=40 and m<=40:
                f=completion(TG.factor(n*m))
                assert f["K"]==k*l//gcd(b,c)**2 and f["b"]==b*c//gcd(b,c)**2
    return rows
def lattice_counts(N):
    G=[0]*(N+1);E=[0]*(N+1)
    B=2*isqrt(N)+2
    for a,b in product(range(-B,B+1),repeat=2):
        x=a*a+b*b;y=x-a*b
        if 1<=x<=N:G[x]+=1
        if 1<=y<=N:E[y]+=1
    rows=[]
    for n in range(1,N+1):
        r=fibre(TG.factor(n));assert G[n]==4*r['g'] and E[n]==6*r['e']
        rows.append(dict(n=n,address=TG.addr(n),rG=G[n],rE=E[n],**r))
    return rows
def euler():
    # Coefficients of four-factor denominator multiplied by numerator.
    out=[]
    for a,b in product((-1,0,1),repeat=2):
        denom=[1]+[0]*12
        for w in (1,a,b,a*b):
            denom=[sum(denom[k]*w**(j-k) for k in range(j+1)) for j in range(13)]
        seq=[v-(a*b*denom[i-2] if i>=2 else 0) for i,v in enumerate(denom)]
        assert seq==[sum(a**j for j in range(i+1))*sum(b**j for j in range(i+1)) for i in range(13)]
        out.append((a,b,seq))
    shells,births,_=NP.build(6);primes=[(h,p) for h,ps in enumerate(births) for p in ps]
    coeff=[1]+[0]*6
    for h,p in primes:
        coeff=[sum(coeff[i-h*a]*local(p,a,-4)*local(p,a,-3) for a in range(i//h+1)) for i in range(7)]
    exact=[sum(fibre(TG.factor(n))["joint"] for n in sh) for sh in shells]
    assert coeff==exact
    assert all(TG.addr(n)[0]==h for h,sh in enumerate(shells) for n in sh)
    return dict(local=out,graded=coeff,shell_sizes=list(map(len,shells)),primes=primes)
def raw_gamma():
    rows=[]
    source=TG.raw_gamma()
    for raw in source:
        a=dict(raw['source_factors']);r=fibre(a)
        assert prod(p**e for p,e in a.items())==int(raw['den'])
        assert TG.decode(raw['address'])==int(raw['den'])
        rows.append(dict(raw=raw,fibre=r,completion=completion(a)))
    return rows
def run():
    paths=[[(F(1,3),F(2,5)),(F(7,3),F(-3,5)),(F(-8,3),F(7,5)),(F(1,3),F(2,5))],
           [(F(0),F(0)),(F(1),F(-2)),(F(2),F(3))],
           [(F(1,7),F(2,7)),(F(2,7),F(3,7))]]
    raw=raw_gamma()
    # Declared real-axis embedding only: genuine prefix source, no invented transverse observer coordinate.
    paths.append([(F(row['raw']['C']),F(0)) for row in raw])
    cr=[]
    for p,e in product([2,3,5,7,11],[1,2,3]):
        if (p-1)*p**(e-1)<=200:
            coeff=cyclo(p,e);q=p**e;centers=list(range(min(q,8)))+[q+p]
            cr.append(dict(p=p,e=e,coeff=coeff,pairs=cyclo_pairs(p,e,centers)))
    wr=[]
    for word in [(1,),(1,2),(3,2,1),(1,1,3,2),(4,4,2,1,2)]:
        n,step,marks=CS.word_lift(word)
        for p,e in product([5,7,11],[1,2,3]):
            q=p**e;centers=[-C*pow(3,-i,q)%q for i,(A,C) in enumerate(marks)]
            wr.append(dict(word=word,p=p,e=e,seed=n,stride=step,marks=marks,centers=centers,pairs=cyclo_pairs(p,e,centers)))
    return dict(charts=charts(),orders=order_rows(),decks=[deck(path,bank) for path in paths for bank in [[2,3,6],[4,9,5,36],[7,11,77]]],cyclotomic=cr,word_cyclotomic=wr,lattice=lattice_counts(1200),euler=euler(),gamma=raw,completion=completion_tests(200))
def serialize(x):
    if isinstance(x,F):return str(x)
    raise TypeError(type(x))
def main():
    r=run()
    body=json.dumps(r,sort_keys=True,separators=(",",":"),default=serialize).encode()
    data=gzip.compress(body,mtime=0)
    for p in ROOT.glob("receipt.json.gz.part*"):p.unlink()
    parts=[]
    for i in range(0,len(data),49152):
        p=ROOT/("receipt.json.gz.part%02d"%(i//49152));b=data[i:i+49152];p.write_bytes(b)
        parts.append(dict(name=p.name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
    manifest=dict(bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),raw_sha256=hashlib.sha256(body).hexdigest(),parts=parts)
    (ROOT/"RECEIPT_MANIFEST.json").write_text(json.dumps(manifest,indent=2)+"\n")
    results={k:len(v) for k,v in r.items()};results["graded"]=r["euler"]["graded"];results["gamma_fibres"]=[dict(J=x["raw"]["J"],correction=str(x["completion"]["b"]),**{k:x["fibre"][k] for k in ("g","e","joint","blockG","blockE")}) for x in r["gamma"]]
    (ROOT/"RESULTS.json").write_text(json.dumps(results,indent=2)+"\n")
    print(json.dumps(results))
if __name__=="__main__":main()
