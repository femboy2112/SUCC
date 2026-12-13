"""Literal source replay and breadth-first connected sheet; independent of DSU."""
from collections import Counter, defaultdict, deque
from fractions import Fraction
from math import comb
import json


def T(n):return (3*n+1)//2 if n&1 else n//2


def path(n,d):
    a=[n]
    for _ in range(d):a.append(T(a[-1]))
    return a


def counts(m,s):
    G=3**s;c=Counter()
    for n in range(2**m,2**(m+1)):
        x=n;k=0
        for _ in range(m):
            k+=x&1;x=T(x)
            if k>s:break
        else:
            if k==s:
                assert G<=x<2*G and x%3;c[x]+=1
    assert sum(c.values())==comb(m,s)
    return c


def step(x,k):
    for _ in range(k):x=T(x)
    return x


def components(m,d,mass):
    s=m//2;G=3**s;Y=[y for y in range(G,2*G) if y%3];U=len(Y);N=sum(mass.values())
    paths={y:{w:i for i,w in reversed(list(enumerate(path(y,d))))} for y in Y}
    incidence=defaultdict(list)
    for y,p in paths.items():
        for w in p:incidence[w].append(y)
    seen=set();seen_hubs=set();groups=[];certs=0;max_clock=0
    for root in Y:
        if root in seen:continue
        seen.add(root);todo=deque([root]);group=[];cert={root:(0,0)}
        while todo:
            y=todo.popleft();group.append(y)
            a,b=cert[y] # T^a(root)=T^b(y)
            for w,c in paths[y].items():
                if w in seen_hubs:continue
                seen_hubs.add(w)
                for z in incidence[w]:
                    if z in seen:continue
                    e=paths[z][w]
                    A=a+max(0,c-b);B=e+max(0,b-c)
                    assert step(root,A)==step(z,B)
                    cert[z]=(A,B);max_clock=max(max_clock,A,B);certs+=1
                    seen.add(z);todo.append(z)
        groups.append((sum(mass[y] for y in group),len(group)))
    assert sum(a for a,b in groups)==N and sum(b for a,b in groups)==U
    assert certs==U-len(groups)
    defect=sum(max(0,a*U-b*N) for a,b in groups)
    # Uniform within each connected component is an exact rational route law.
    tv=sum(abs(Fraction(a,N)-Fraction(b,U)) for a,b in groups)/2
    assert tv==Fraction(defect,N*U)
    return dict(m=m,d=d,components=len(groups),overflow=str(tv),certificates=certs,max_clock=max_clock)


if __name__=='__main__':
    all_rows=[]
    for m in (4,8,12,16,18,20):
        mass=counts(m,m//2);old=Fraction(1)
        for d in (0,1,2,4,8,12):
            row=components(m,d,mass);assert Fraction(row['overflow'])<=old;old=Fraction(row['overflow']);all_rows.append(row);print(json.dumps(row),flush=True)
    with open('sheet_gluing_receipt.json','w') as f:json.dump(all_rows,f,indent=2)
