"""Exact Pascal aperture compiler, Oily beta bridge and rational energy.
No zero positions, floating point, fitted constants or external proof."""
from fractions import Fraction as Q
from math import comb, gcd, lcm, prod, factorial, isqrt
import importlib.util
from pathlib import Path
import json

parent=Path(__file__).resolve().parents[1]/"principia_completionis_ordinalis"/"probe.py"
spec=importlib.util.spec_from_file_location("completion_parent",parent)
CO=importlib.util.module_from_spec(spec);spec.loader.exec_module(CO)

def rows(N):
    out=[[1]]
    for _ in range(N):
        old=out[-1]
        out.append([1]+[a+b for a,b in zip(old,old[1:])]+[1])
    return out

def prefix_gcd(row):
    n=len(row)-1
    if n<1: return [1]
    g=n;out=[n]
    for a in row[1:]:
        g=gcd(g,a);out.append(g)
    return out

def clock_labels(table):
    out=[None]*len(table)
    for n,row in enumerate(table[2:],2):
        p=prefix_gcd(row)[-2]
        if p>1:
            x=n; k=0
            while x%p==0:x//=p;k+=1
            assert x==1
            out[n]=(p,k)
    return out

def compile_apertures(table):
    N=len(table)-1; cl=[1]*(N+1)
    for i in range(1,N+1):cl[i]=lcm(cl[i-1],i)
    marks=clock_labels(table)
    assert marks==CO.labels(N)
    d=[prefix_gcd(row) for row in table]
    for n in range(1,N+1):
        assert n*lcm(*table[n-1])==cl[n]
        assert prod((marks[i][0] if marks[i] else 1) for i in range(1,n+1))==cl[n]
        for K,v in enumerate(d[n]):
            assert v==n//gcd(n,cl[K])
            if K:
                birth=marks[K][0] if marks[K] and n%K==0 else 1
                assert d[n][K-1]==birth*v
    return d,cl,marks

def carry_positions(n,k,p):
    """Literal Kummer column positions (zero-based), including final carry."""
    a,b=k,n-k;carry=0;out=[];j=0
    while a or b or carry:
        q=a%p+b%p+carry
        carry=q//p
        if carry:out.append(j)
        a//=p;b//=p;j+=1
    return out

def vp(x,p):
    n=0
    while x%p==0:x//=p;n+=1
    return n

def oily_moment(m,k):
    return Q(m**k*factorial(m)*factorial(k),factorial(m+k))

def oily_polynomial(m,k):
    # X=m*t, density (1-x/m)^(m-1), direct expansion.
    return m**(k+1)*sum((Q((-1)**j*comb(m-1,j),j+k+1) for j in range(m)),Q(0))

def beta(u,v):
    return Q(1,(u+v-1)*comb(u+v-2,u-1))

def oily_lanes(n,b):
    """Authentic four-pole BBP positive partition, no change of forcing."""
    a=8*n-7; rr=[]; shifts=(0,3,4,5);weights=(4,-2,-1,-1)
    for j in range(b+1):
        lanes=[w*comb(b,j)*beta(a+j+s,b-j+1) for w,s in zip(weights,shifts)]
        assert sum(lanes)>0
        # separate polynomial integral oracle for each signed lane
        for value,w,s in zip(lanes,weights,shifts):
            alt=w*comb(b,j)*sum((Q((-1)**k*comb(b-j,k),a+j+s+k)
                               for k in range(b-j+1)),Q(0))
            assert alt==value
        rr.append(lanes)
    target=sum((Q(w,a+s) for w,s in zip(weights,shifts)),Q(0))
    assert sum(map(sum,rr))==target
    return rr,target

def parity_nodes(n,z):
    """All actual seed residues, shortened odd multiplier z (3 or control 5)."""
    grades=[0]*(n+1); wordset=set()
    for x in range(2**n):
        y=x;word=[];c=0;s=0
        for j in range(n):
            b=y%2;word.append(b)
            if b:y=(z*y+1)//2;c=z*c+2**j;s+=1
            else:y//=2
        assert 2**n*y==z**s*x+c
        grades[s]+=1;wordset.add(tuple(word))
    assert len(wordset)==2**n
    return grades

def aperture_product(d,X,r):
    # c=2/(2r+1) strictly between 1/(r+1) and 1/r.
    return prod(d[n][2*n//(2*r+1)] for n in range(1,X+1))

def fixed_rectangle(d,X,K):
    return prod(d[n][min(n,K)] for n in range(1,X+1))

def aperture_energy(logs,X,r):
    """Critical sigma=1/2; zero-origin mean, all dilations retained."""
    a=b=0
    for n in range(1,X):
        active=[m for m in range(1,r+1) if m<=n]
        lo=sum(logs[n//m][0] for m in active)
        hi=sum(logs[n//m][1] for m in active)
        c=sum((Q(1,m) for m in active),Q(0))
        u,v=CO.cell_energy(lo,hi,n,c)
        a+=u;b+=v
    return a,b

def aperture_boxes(logs,X,r,parts=16):
    """Independent positive integrand boxes, no analytic cell formula."""
    low=high=0
    for n in range(1,X):
        active=range(1,min(n,r)+1)
        a=Q(sum(logs[n//m][0] for m in active),CO.SCALE)
        b=Q(sum(logs[n//m][1] for m in active),CO.SCALE)
        c=sum((Q(1,m) for m in active),Q(0))
        for j in range(parts):
            l,u=Q(n)+Q(j,parts),Q(n)+Q(j+1,parts)
            y,z=CO.square((a-c*u,b-c*l))
            low+=CO.floor_grid(y/(u*u*parts))
            high+=CO.ceil_grid(z/(l*l*parts))
    return low,high

def invert_two(d,X):
    sign=1; ans=Q(1)
    while X:
        ans*=Q(aperture_product(d,X,2))**sign
        X//=2;sign=-sign
    return ans

def receipt():
    N=256;tab=rows(N);d,cl,marks=compile_apertures(tab)
    # All rows through 64 retained; complete carry data reconstructed from n,k,p.
    carry_count=0;paths=[]
    primes=[p for p in range(2,65) if marks[p]==(p,1)]
    for n in range(1,65):
        for k,v in enumerate(tab[n]):
            seen=1
            for p in primes:
                cp=carry_positions(n,k,p)
                assert len(cp)==vp(v,p)
                seen*=p**len(cp)
                carry_count+=1
                if cp and (n,k) in ((16,8),(35,14),(49,7),(64,31)):
                    paths.append([n,k,p,cp])
            assert seen==v
    moments=[]
    for m,k in ((1,4),(3,5),(7,4),(9,11),(17,6),(31,19)):
        a=oily_moment(m,k);b=oily_moment(k,m)
        assert a==oily_polynomial(m,k)
        assert b==oily_polynomial(k,m)
        assert a/m**k==b/k**m==Q(1,comb(m+k,k))
        moments.append([m,k,str(a),str(b)])
    native=[]
    for n,b in ((1,4),(3,7),(11,9)):
        lanes,total=oily_lanes(n,b)
        native.append(dict(n=n,depth=b,lanes=[[str(v) for v in row] for row in lanes],total=str(total)))
    apertures=[]
    logs=CO.prefix_logs(marks)
    for X in (16,64,128,256):
        e=aperture_energy(logs,X,1);v=aperture_energy(logs,X,2)
        assert Q(29,100)**2*e[1]<=v[0]<=v[1]<=Q(171,100)**2*e[0]
        pows=[]
        for r in (1,2,3,4):
            a=aperture_product(d,X,r)
            assert a==prod(cl[X//m] for m in range(1,r+1))
            pows.append(str(a))
        assert fixed_rectangle(d,X,X//2)==cl[X]//cl[X//2]
        assert invert_two(d,X)==cl[X]
        apertures.append(dict(X=X,products=pows,
            fixed_half=str(cl[X]//cl[X//2]),square_root_aperture=str(prod(d[n][isqrt(n)] for n in range(1,X+1))),
            energy1=e,energy2=v,energy3=aperture_energy(logs,X,3)))
    boxes=[]
    for r in (2,3):
        a=aperture_energy(logs,31,r); b=aperture_boxes(logs,31,r)
        assert b[0]<=a[0]<=a[1]<=b[1]
        boxes.append(dict(r=r,X=31,analytic=a,boxes=b))
    # False diagonal source (composite tick 6 assigned a mark): true full
    # Pascal row forces gcd 1, whereas artificial finite-prefix alias can be 3.
    assert d[6][2]==3 and d[6][5]==1
    counts=[]
    for n in (4,7,9):
        real=parity_nodes(n,3);mut=parity_nodes(n,5)
        assert real==mut==tab[n]
        counts.append([n,real])
    return dict(N=N,raw_rows=tab[:65],raw_prime_depth_marks=marks,carry_checks=carry_count,
                sample_carry_positions=paths,oily_moments=moments,bbp_lane_rows=native,
                aperture_rows=apertures,independent_boxes=boxes,collatz_and_5x1_node_counts=counts,
                fake6=dict(prefix2=d[6][2],full=d[6][5]),scale=CO.SCALE,
                RH_PROVED=False,asymptotic_energy_bound_proved=False,
                matched_non_euler_parent="completionis_ordinalis/RESULTS.json; same source controls",
                zero_inputs=False)

if __name__=="__main__":
    print(json.dumps(receipt(),separators=(",",":"),sort_keys=True))
