"""Exact native carry extraction and reverse-martingale spectral certificates.
No digit oracle. All phase arithmetic uses Q[z]/(z^(P/2)+1);
only final real displays use the pinned rational cosine enclosure.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
import json
from radial_probe import Box, forcing, tails
from lag_probe import phasor, DISPLAY

def floor(x):
    return x.numerator//x.denominator

def unique_floor(x):
    a,b=floor(x.lo),floor(x.hi)
    return a if a==b else None

def record(M):
    names=("sum","contrast","C","D")
    R={c:{"digits":[],"carry":[],"boundary":[]} for c in names}
    cross=[[],[]]; u=v=F(0); prev=None; hashes=sha256(); depths=[]
    for n in range(M+1):
        vals=(u,v,(u-v)/2,(u+v)/2)
        ints=tuple(map(floor,vals))
        for J in range(4,65,4):
            s,d=tails(n,J)
            t=(s,d,(s-d)/2,(s+d)/2)
            f=tuple(unique_floor(Box(x)+y) for x,y in zip(vals,t))
            if None not in f: break
        else: raise ArithmeticError("unresolved boundary, not silently rounded")
        depths.append(J)
        b=tuple(a-i for a,i in zip(f,ints))
        for c,z in zip(names,b): R[c]["boundary"].append(z)
        q=(f[0]-f[2]-f[3],f[1]-f[3]+f[2])
        assert q[0] in (0,1) and q[1] in (-1,0)
        for a,z in zip(cross,q): a.append(z)
        if prev is not None:
            pf,pi,pb,pq=prev
            ds=tuple(a-16*a0 for a,a0 in zip(f,pf))
            cs=tuple(a-16*a0 for a,a0 in zip(ints,pi))
            assert all(0<=a<16 for a in ds)
            assert ds==tuple(c+x-16*y for c,x,y in zip(cs,b,pb))
            assert ds[0]==ds[2]+ds[3]+q[0]-16*pq[0]
            assert ds[1]==ds[3]-ds[2]+q[1]-16*pq[1]
            for c,a,z in zip(names,ds,cs):
                R[c]["digits"].append(a); R[c]["carry"].append(z)
        hashes.update(f"{n}:{u}:{v}\n".encode())
        prev=f,ints,b,q
        if n<M:
            rp,rm=forcing(n+1)
            u,v=16*u+rp,16*v+rm
    return R,{"source_history_sha256":hashes.hexdigest(),"max_tail_depth":max(depths),
              "lane_sum_seams":cross[0],"lane_difference_seams":cross[1]}

# Exact cyclotomic arithmetic: z^P=1 and z^(P/2)=-1, P a power of 2.
def put(a,r,x,P):
    r%=P
    if r>=P//2: r-=P//2; x=-x
    a[r]=a.get(r,F(0))+x
    if not a[r]: del a[r]

def add(a,b,P,f=F(1)):
    for r,x in b.items(): put(a,r,f*x,P)

def norm2(a,P):
    out={}
    for r,x in a.items():
        for s,y in a.items(): put(out,r-s,x*y,P)
    return out

@lru_cache(None)
def cosbox(r,P):
    if r==0: return Box(1)
    if 4*r==P: return Box(0)
    c,_=phasor(F(r,P))
    return Box(F(c[0],DISPLAY),F(c[1],DISPLAY))

def enclose(a,P):
    out=Box(0)
    for r,x in a.items(): out=out+cosbox(r,P)*x
    return out

def scaled(a,P):
    return enclose(a,P).scaled()

def value(w):
    x=0
    for d in w: x=16*x+d
    return x

@lru_cache(None)
def logbox(q):
    """Range reduction plus positive rational atanh series remainder."""
    assert q>=1
    m=q.bit_length()-1
    def local(x):
        z=(x-1)/(x+1)
        s=2*sum(z**(2*j+1)/F(2*j+1) for j in range(24))
        err=2*z**49/(49*(1-z*z))
        return Box(s,s+err)
    return local(F(2))*m+local(F(q,2**m))

def entropy_defect(words):
    n=len(words); B=len(words[0]); counts=Counter(words)
    ans=logbox(16)*B-logbox(n)+sum_boxes(
        logbox(c)*F(c,n) for c in counts.values())
    return ans/B

def sum_boxes(xs):
    ans=Box(0)
    for x in xs: ans=ans+x
    return ans

def drift(words,L,k,h):
    """P empirical law; uniform or duplicated samples both supported."""
    N=len(words); P=16**k; B=len(words[0])
    assert B>=L+k-1
    assert all(len(w)==B for w in words) and h%16
    cond=[]
    for j in range(L):
        g=defaultdict(Counter)
        for w in words: g[w[j+1:]][w[j]]+=1
        d={}
        for suffix,counts in g.items():
            n=sum(counts.values()); a={}
            for digit,c in counts.items():
                put(a,h*value((digit,)+suffix[:k-1]),F(c,n),P)
            d[suffix]=a
        cond.append(d)
    A={}; E={}; M={}; Q={}
    for w in words:
        z={}; m={}
        for j in range(L):
            put(z,h*value(w[j:j+k]),F(1),P)
            a=cond[j][w[j+1:]]
            add(m,a,P)
            add(A,norm2(a,P),P,F(1,N))
        delta=z.copy(); add(delta,m,P,-1)
        add(E,norm2(z,P),P,F(1,N*L*L))
        add(M,norm2(m,P),P,F(1,N*L*L))
        add(Q,norm2(delta,P),P,F(1,N))
    expected={0:F(L)}; add(expected,A,P,-1)
    assert Q==expected, (L,k,h,Q,expected)
    a={r:x/L for r,x in A.items()}
    return {"N":N,"L":L,"k":k,"h":h,"word_length":B,
            "distinct_words":len(set(words)),"carry_action_per_step_1e8":scaled(a,P),
            "predictable_signed_energy_1e8":scaled(M,P),
            "block_energy_1e8":scaled(E,P),
            "orthogonality_identity_exact":True,
            "entropy_deficit_per_digit_nats_1e8":entropy_defect(words).scaled()}

def root_action(samples,h=1):
    g=defaultdict(Counter)
    for a,s in samples: g[s][a]+=1
    N=len(samples); out={}
    for counts in g.values():
        n=sum(counts.values()); a={}
        for digit,c in counts.items(): put(a,h*digit,F(c,n),16)
        add(out,norm2(a,16),16,F(n,N))
    return out,len(g)

def refinement(selected,contrast,N,r):
    S=[(selected[i],tuple(selected[i+1:i+1+r])) for i in range(N,2*N)]
    J=[(a,(s,tuple(contrast[i+1:i+1+r]))) for (a,s),i in zip(S,range(N,2*N))]
    p,np=root_action(S); q,nq=root_action(J)
    gap=q.copy();add(gap,p,16,-1)
    b=enclose(gap,16)
    assert b.lo>=0 or (not gap), (N,r,b.scaled())
    return {"N":N,"future_digits":r,"selected_classes":np,"joint_classes":nq,
            "selected_1e8":scaled(p,16),"joint_1e8":scaled(q,16),
            "projection_increment_1e8":b.scaled()}

def main():
    R,meta=record(528)
    s=R["sum"]["digits"]; d=R["contrast"]["digits"]
    actual=[]
    for N in (64,128,256):
        for L,k,h in ((2,2,1),(4,2,1),(8,2,1),(4,2,8)):
            B=L+k-1
            actual.append(drift([tuple(s[i:i+B]) for i in range(N,2*N)],L,k,h))
    # Exact uniform independent words, dyadic zero atom, signed cancellation
    # despite complete one-step predictability (finite k=1 control).
    uniform=[(a,b) for a in range(16) for b in range(16)]
    controls={"uniform":drift(uniform,2,1,1),
              "dyadic":drift([(0,0)]*16,2,1,1),
              "alternating":drift([(0,8,0),(8,0,8)]*8,2,1,1)}
    assert controls["uniform"]["carry_action_per_step_1e8"]==[0,0]
    assert controls["dyadic"]["predictable_signed_energy_1e8"][0]>=10**8-3
    assert controls["alternating"]["predictable_signed_energy_1e8"]==[0,0]
    # Joint one-step Fourier modes: the sum can resonate even though each
    # original lane is exactly uniform; a fixed spectator need not hurt sum.
    joint={}
    for name,pairs in (("counterphase",[(a,(-a)%16) for a in range(16)]),
                       ("spectator",[(a,0) for a in range(16)])):
        row={}
        for label,hh,kk in (("C",1,0),("D",0,1),("sum",1,1),("contrast",-1,1)):
            z={}
            for a,b in pairs: put(z,hh*a+kk*b,F(1,16),16)
            row[label]=scaled(norm2(z,16),16)
        joint[name]=row
    assert joint["counterphase"]["C"]==joint["counterphase"]["D"]==[0,0]
    assert joint["spectator"]["sum"]==[0,0]
    rows=[refinement(s,d,256,r) for r in (0,1,2,3,5,7)]
    raw={name:{**r,"digits":"".join(format(a,"x") for a in r["digits"])} for name,r in R.items()}
    receipt={"status":"PASS","scope":"finite certified native history; no asymptotic claim",
             "records":raw,"metadata":meta,"actual":actual,"refinement":rows,
             "controls":controls,"joint_controls":joint,
             "digit_boundary_checks":528*4,"cross_lane_digit_checks":528*2}
    print("{\n"+",\n".join("  "+json.dumps(key)+":"+json.dumps(receipt[key],sort_keys=True,separators=(",",":")) for key in sorted(receipt))+"\n}")

if __name__=="__main__": main()
