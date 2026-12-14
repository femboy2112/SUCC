"""Direct forward grouping, ordered source carry, and balanced cone controls."""
from collections import defaultdict
from itertools import product
from math import comb
import json


def T(n):
    return (3*n+1)//2 if n%2 else n//2


def report(n,m):
    bits=[];y=n
    for _ in range(m):
        bits.append(y%2);y=T(y)
    return y,sum(bits),tuple(bits)


def carry(w):
    return sum(2**j*3**sum(w[j+1:]) for j,e in enumerate(w) if e)


counts=dict(words=0,within_bin=0,locked=0,monotone=0,defect=0,periodic_pairs=0,power_controls=0,cone_pairs=0)
shells=[]
for m in range(1,13):
    X=2**m
    # Direct groups of actual sources, including height block h=0 (zero reference).
    groups=defaultdict(list);prefixes=defaultdict(list)
    for n in range(2*X):
        y,s,w=report(n,m)
        groups[y,s].append((n,w))
        if m<=10:
            for L in range(1,min(3,m)+1):prefixes[y,s,w[:L]].append((n,w))
    records=0
    for (y,s),members in groups.items():
        G=3**s;h,z=divmod(y,G)
        assert all(n//X==h for n,w in members)
        bs=[carry(w) for n,w in members]
        assert len(set(bs))==len(bs)
        low=members[0][0];bmax=max(bs)
        assert low==h*X+(X*z-bmax)//G
        for (n,w),b in zip(members,bs):
            assert n-low==(bmax-b)//G and (bmax-b)%G==0
            if n>=X:
                records+=int(n==low);counts['words']+=1
            if low<n:assert low>=h*X;counts['within_bin']+=1
    for (y,s,prefix),members in prefixes.items():
        low=members[0][0]
        assert all((n-low)%2**len(prefix)==0 and w[:len(prefix)]==prefix for n,w in members)
        counts['locked']+=len(members)
    bound=sum(min(comb(m,k),1 if k==0 else 2*3**(k-1)) for k in range(m+1))
    assert records<=bound
    shells.append([m,X,records,bound])

# A bounded source aperture contains the minimum of every class touching it.
H=8192
states=list(range(1,H+1));ones=[0]*H;mins=list(range(1,H+1))
for m in range(1,15):
    table={}
    for i,x in enumerate(states):
        ones[i]+=x%2;states[i]=T(x)
        key=(states[i],ones[i]);table.setdefault(key,i+1)
        new=table[key];assert new<=mins[i];mins[i]=new;counts['monotone']+=1

# Terminal defect: independent multiplicative check on the actual first-hit orbit.
H=4096;defs={};journals={};longest=0
for n in range(1,H+1):
    x=n;t=s=0;num=den=1
    while x!=1:
        e=x%2
        if e:num*=3*x+1;den*=4*x
        x=T(x);t+=1;s+=e
        assert t<10000
    d=t-2*s
    assert num*n==den*2**d if d>=0 else num*n*2**(-d)==den
    assert num<=den and (num==den)==(s==0)
    defs[n]=d;journals[n]=(t,s);longest=max(longest,t);counts['defect']+=1
late={};bydef={}
for n in range(1,H+1):
    y,s,_=report(n,longest+1);d=defs[n]
    key=(y,s)
    if key in late:assert late[key]==d
    if d in bydef:assert bydef[d]==key
    late[key]=d;bydef[d]=key;counts['periodic_pairs']+=1
# Powers of two remain record minima under the balanced relation.
for k in range(13):
    n=2**k
    assert defs[n]==k and min(p for p in defs if defs[p]==k)==n
    counts['power_controls']+=1

# Direct finite functional graphs: build polar sets via reachability, not bit masks.
for N in range(1,5):
    for f in product(range(N),repeat=N):
        F=[]
        for i in range(N):
            s=set();x=i
            while x not in s:s.add(x);x=f[x]
            F.append(s)
        A=[{j for j in range(N) if i in F[j]} for i in range(N)]
        for i in range(N):
            assert set.intersection(*(F[x] for x in A[i]))==F[i]
            assert set.intersection(*(A[x] for x in F[i]))==A[i]
            assert (A[i]==A[f[i]])==(i in F[f[i]])
            counts['cone_pairs']+=1

# Generic finite-clock grade: compare actual meeting labels to a cycle anchor.
counts['grade_meetings']=counts['grade_kernels']=0
for N in range(1,5):
    for f in product(range(N),repeat=N):
        for weight in product((0,1),repeat=N):
            paths=[];charges=[];canonical=[]
            for i in range(N):
                path=[i];c=[0]
                while len(path)<=3*N:
                    c.append(c[-1]+weight[path[-1]]);path.append(f[path[-1]])
                j=next(j for j in range(1,len(path)) if path[j] in path[:j])
                start=path.index(path[j]);cycle=path[start:j];p=len(cycle)
                root=min(cycle);t=path.index(root);k=sum(weight[x] for x in cycle)
                paths.append(path);charges.append(c);canonical.append((root,p,k,t,c[t]))
            for i in range(N):
                root,p,k,t,a=canonical[i]
                for j in range(N):
                    root2,p2,k2,u,b=canonical[j]
                    if root!=root2:continue
                    assert (p,k)==(p2,k2)
                    d,g=t-u,a-b
                    balanced=any(paths[i][r]==paths[j][r] and charges[i][r]==charges[j][r] for r in range(3*N+1))
                    assert balanced==(d%p==0 and g==k*(d//p));counts['grade_kernels']+=1
                    for r in range(2*N+1):
                        for v in range(2*N+1):
                            if paths[i][r]!=paths[j][v]:continue
                            diff=r-v-d
                            assert diff%p==0 and charges[i][r]-charges[j][v]-g==k*(diff//p)
                            counts['grade_meetings']+=1

print(json.dumps(dict(counts=counts,shells=shells,terminal_sample_max_clock=longest,terminal_defect_range=[min(defs.values()),max(defs.values())],terminal_defect_classes=len(bydef)),indent=2))
