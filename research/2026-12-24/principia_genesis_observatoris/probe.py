"""Exact birth-relative BBP/Oily instrumentation (no pi digits supplied)."""
import hashlib
import importlib.util
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT))
if hasattr(sys,"set_int_max_str_digits"): sys.set_int_max_str_digits(0)
sp=importlib.util.spec_from_file_location("pc",HERE.parent/"principia_capacitatis_complementariae"/"probe.py")
pc=importlib.util.module_from_spec(sp);sp.loader.exec_module(pc)
cs=pc.cs
from observational_succ.duck_bbp import forcing,tail_interval,lifted_orbit
b=16
DS=((3,6),(4,4),(5,5))


def add(A,B): return [A[0]+B[0],A[1]+B[1]]
def sub(A,B): return [A[0]-B[1],A[1]-B[0]]
def mul(A,B):
    q=[x*y for x in A for y in B]
    return [min(q),max(q)]
def div(A,B):
    assert B[0]>0
    return mul(A,[1/B[1],1/B[0]])
def scale(A,s): return mul(A,[F(s),F(s)])
def point(x): return [F(x),F(x)]


def log_small(x,terms=26):
    assert 1<=x<=2
    z=(x-1)/(x+1)
    v=2*sum((z**(2*j+1)/F(2*j+1) for j in range(terms)),F())
    rem=2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    return [v,v+rem]

def log_interval(x):
    x=F(x); assert x>0
    if x<1: return scale(log_interval(1/x),-1)
    k=0
    while x>=2: x/=2;k+=1
    return add(log_small(x),scale(log_small(F(2)),k))

def log_range(A):
    return [log_interval(A[0])[0],log_interval(A[1])[1]]

def gamma_bracket(N=2048):
    h=sum((F(1,k) for k in range(1,N+1)),F())
    # Harmonic-log residual is sum of integral (t-k)/t^2 over [k,k+1].
    return sub(sub(point(h),log_interval(N)),
               [F(1,2*(N+1)),F(1,2*N)+F(1,2*N*N)])


def mixture(N,K=22):
    a=8*N+1
    marked=[]
    for k in range(1,K+1):
        u=8*(k-1);p=a+u
        terms=[]
        for d,c in DS:
            q=p+d;w=F(c,b**k*p*q)
            marked.append(dict(k=k,d=d,c=c,p=p,q=q,weight=w))
            terms.append(w)
        assert sum(terms)==forcing(N+k)/b**k
    norm=list(tail_interval(N,K))
    assert norm[0]==sum(z["weight"] for z in marked)
    err=norm[1]-norm[0]
    def weighted(f,upper_rem):
        vals=[scale(f(z),z["weight"]) for z in marked]
        out=[sum(v[i] for v in vals) for i in (0,1)]
        out[1]+=upper_rem
        return div(out,norm)
    def lap(s,which):
        return weighted(lambda z:point(F(z[which],z[which]+a*s)),err)
    def root(which):
        lo,hi=F(0),F(1)
        for _ in range(24):
            mid=(lo+hi)/2
            p=lap(mid,which)
            if p[0]>mid:lo=mid
            elif p[1]<mid:hi=mid
            else:break
        return [lo,hi]
    roots={v:root(v) for v in ("p","q")}
    # log(1+u/a) <= u/a, geometric weighted tail of u+d.
    tail_u=F(8*K,15)+F(8,225)
    log_rates={}
    for v in ("p","q"):
        extra=F(59,15) if v=="q" else F()
        log_rates[v]=weighted(lambda z:log_interval(F(z[v],a)),
                              (15*tail_u+extra)/F(b**K*a**3))
    g=gamma_bracket()
    oily={v:sub(sub(roots[v],g),log_rates[v]) for v in ("p","q")}
    orientation=scale(sub(log_rates["q"],log_rates["p"]),a)
    # Exact scaled moments from conditional independent exponential clocks.
    wmean=weighted(lambda z:point(F(a,z["p"])+F(a,z["q"])),2*err)
    w2=weighted(lambda z:point(2*F(a,z["p"])**2+2*F(a,z["q"])**2+
                                  2*F(a*a,z["p"]*z["q"])),6*err)
    fisher=scale(sub(w2,mul(wmean,wmean)),F(64,a*a))
    # x=e^{-(U+V)} under the native measure.
    ymean=weighted(lambda z:point(a*(1-F(z["p"]*z["q"],(z["p"]+1)*(z["q"]+1)))),a*err)
    assert norm[0]>0 and 0<orientation[0]<=orientation[1]
    assert 1-F(5,a)<=a*a*norm[0]<=a*a*norm[1]<=1+F(1,b**K)
    return dict(N=N,a=a,K=K,marks=marked,norm=norm,roots=roots,log_rates=log_rates,
                gamma=g,oily=oily,orientation=orientation,wmean=wmean,w2=w2,
                fisher=fisher,ymean=ymean)


def poly_add(A,B):
    C=[F()]*max(len(A),len(B))
    for j,x in enumerate(A): C[j]+=x
    for j,x in enumerate(B): C[j]+=x
    return C
def poly_mul(A,B):
    C=[F()]*(len(A)+len(B)-1)
    for i,x in enumerate(A):
        for j,y in enumerate(B): C[i+j]+=x*y
    return C
def integral(P,N):
    return sum((v/F(8*N+j+1) for j,v in enumerate(P)),F())

def oily_grade(N,mix,M=None):
    # Exact inherited p_j=(1-x)/4 sum u^k v^(j-k).
    a=8*N+1
    M=M or a.bit_length()+22
    u=[F(),F(1),F(-1,2)];v=[F(),F(),F(1,2)]
    vp=[F(1)];hp=[F(1)]
    marks=[]
    for j in range(M+1):
        p=poly_mul([F(1,4),F(-1,4)],hp)
        mass=integral(p,N)
        moment=integral(poly_mul([F(a),F(-a)],p),N)
        assert mass>0 and moment>0
        marks.append((j,mass,moment))
        vp=poly_mul(vp,v)
        hp=poly_add(poly_mul(u,hp),vp)
    # sum_{j>M}(j+1)/2^j=(M+3)/2^M.
    rem=F(M+3,4*2**M)
    mr=rem/F(a*(a+1))
    yr=rem*F(2,(a+1)*(a+2))
    mass=sum(x[1] for x in marks)
    assert mass<=mix["norm"][1] and mass+mr>=mix["norm"][0]
    out=[]
    for z in (F(-1),F(1,2),F(1)):
        p=sum((z**j*m for j,m,w in marks),F())
        y=sum((z**j*w for j,m,w in marks),F())
        ep=div([p-mr,p+mr],mix["norm"])
        eyp=div([y-yr,y+yr],mix["norm"])
        cov=scale(sub(eyp,mul(ep,mix["ymean"])),a)
        target=2*(2/(2-z)**2-2*z/(2-z)**3)
        if z==1: assert cov[0]<=0<=cov[1]
        out.append(dict(z=z,expectation=ep,scaled_covariance=cov,limit=target))
    return dict(N=N,M=M,marks=marks,mass_error=mr,y_error=yr,modes=out)


def birth_kl(x,y):
    a,c=x["a"],y["a"]
    lr=log_range(div(y["norm"],x["norm"]))
    old_to_new=add(lr,scale(x["wmean"],F(c-a,a)))
    new_to_old=sub(scale(y["wmean"],F(a-c,c)),lr)
    # D(y||x)=log(T_x/T_y)+(a-c)*E_y[-log x].
    assert old_to_new[0]>0 and new_to_old[0]>0
    delta=y["N"]-x["N"]
    survival=scale(div(y["norm"],x["norm"]),F(1,b**delta))
    joint_kl=sub(scale(log_interval(b),delta),lr)
    hidden=add(scale(log_interval(b),delta),scale(y["wmean"],F(8*delta,c)))
    gap=sub(joint_kl,new_to_old)
    assert max(gap[0],hidden[0])<=min(gap[1],hidden[1])
    return dict(N=x["N"],M=y["N"],ratio=F(c,a),forward=old_to_new,reverse=new_to_old,
                survival=survival,joint_reverse=joint_kl,hidden_chronology=hidden)


def factor(d):
    out=[];p=2
    while p*p<=d:
        if d%p==0:
            q=1
            while d%p==0:d//=p;q*=p
            out.append((p,q))
        p+=1
    if d>1:out.append((d,d))
    return out

def event(t):
    lanes=[]
    for shift,c in ((7,4),(4,-2),(3,-1),(2,-1)):
        d=8*t-shift
        marks=[]
        for p,q in factor(d):
            coord=F(c*pow(d//q,-1,q)%q,q)
            marks.append((p,q,coord))
        deck=F(c,d)-sum((m[2] for m in marks),F())
        assert deck.denominator==1
        lanes.append(dict(c=c,d=d,marks=marks,deck=deck))
    assert sum(F(z["c"],z["d"]) for z in lanes)==forcing(t)
    return dict(t=t,lanes=lanes)

def bridge(N,M):
    assert 0<=N<=M
    v=F()
    for j in range(N+1,M+1):v=b*v+forcing(j)
    return v

def transport(triples):
    last=max(t[-1] for t in triples)
    G=pc.circle(2*last+2*last.bit_length()+24)["normalized"]
    records=[]
    for N,M,L in triples:
        # Independent finite chronological bridge and raw source reconstruction.
        f,g=bridge(N,M),bridge(M,L)
        h=bridge(N,L)
        un,um,ul=map(lifted_orbit,(N,M,L))
        assert h==b**(L-M)*f+g and h==ul-b**(L-N)*un
        assert f==um-b**(M-N)*un
        end=L+14
        Tn=list(tail_interval(N,end-N));Tm=list(tail_interval(M,end-M));Tl=list(tail_interval(L,end-L))
        assert scale(Tn,b**(M-N))==add(Tm,point(f))
        assert scale(Tm,b**(L-M))==add(Tl,point(g))
        assert sub(scale(Tn,b**(L-N)),point(b**(L-M)*f))==scale(Tm,b**(L-M))
        geometric={j:sub(scale(G,b**j),point(u)) for j,u in ((N,un),(M,um),(L,ul))}
        for j,T in ((N,Tn),(M,Tm),(L,Tl)):
            p=geometric[j]
            assert max(p[0],T[0])<=min(p[1],T[1])
        # Finite common-cut truncations produce exactly the same normalized
        # activated/surviving mass partition, with the infinite debt retained.
        survival=scale(div(Tm,Tn),F(1,b**(M-N)))
        activated=div(point(f),scale(Tn,b**(M-N)))
        joint=add(survival,activated)
        assert joint[0]<=1<=joint[1]
        # Shared endpoint, not merely overlapping independent boxes.
        assert Tn[0]*b**(M-N)==f+Tm[0]
        assert Tn[1]*b**(M-N)==f+Tm[1]
        records.append(dict(N=N,M=M,L=L,f=f,g=g,h=h,source=[un,um,ul],
                            tail=[Tn,Tm,Tl],geometry_tail=geometric,end=end,
                            survival=survival,activated=activated))
    return dict(geometry=G,records=records,literal_events=[event(j) for j in range(1,last+1)])


def upper(n):return forcing(n+1)/15
def age(n,m):
    q=upper(n);t=0
    while m*b**t*q<1:t+=1
    return t
def actual_age(n,m):
    t=age(n,m);depth=6
    while True:
        l,h=tail_interval(n,depth)
        if m*b**t*l>=1:return t,t,[l,h],depth
        if m*b**t*h<1:
            assert m*b**(t+1)*upper(n+1)>1
            return t,t+1,[l,h],depth
        depth+=6
        if depth>120: raise ValueError("unresolved aperture comparison")


def mean_character(phases):
    # Exact directed rational Taylor audit; independently calibrated circumference.
    tau=pc.circle(30)["circumference"]
    D=2**36
    tau0=F(cs.floor(D*tau[0]),D)
    re=F();im=F()
    # dyadic angle approximation; all finite Taylor sums are exact rationals.
    for l,h in phases:
        x=((l+h)/2)%1
        theta=F(cs.floor(D*tau0*x),D)
        assert 0<=theta<7
        re+=sum(((-1)**j*theta**(2*j)/math.factorial(2*j) for j in range(28)),F())
        im+=sum(((-1)**j*theta**(2*j+1)/math.factorial(2*j+1) for j in range(28)),F())
    n=len(phases)
    err=tau[1]-tau0+F(1,D)+7*max(h-l for l,h in phases)/2+F(7**55,math.factorial(55))
    # tau<7 verifies the rigorous source-phase transport error.
    assert tau[1]<7
    return dict(real=[re/n-err,re/n+err],imaginary=[im/n-err,im/n+err],error=err)


def birth_bank(B,m=1,extra=0,contacts=True):
    # Phase-resolving age at common scale ceil(log_b B^2)+extra.
    age0=0
    while b**age0<B*B:age0+=1
    t=max(age0+extra,0);C=F(b**t,B*B)
    samples=[];mismatch=[]
    for n in range(B,2*B):
        d,e,T,depth=actual_age(n,m)
        assert upper(n+1)<upper(n)
        if e!=d:mismatch.append(n)
        lo,hi=tail_interval(n,18)
        assert upper(n+1)<lo<=hi<upper(n)
        samples.append(dict(N=n,upper=upper(n),next_upper=upper(n+1),age_upper=d,age_true=e,
                            age_interval=T,depth=depth,tail=[lo,hi],phase=scale([lo,hi],b**t)))
    assert len(mismatch)<=1
    slopes=[]
    for x,y in zip(samples,samples[1:]):
        d=sub(x["phase"],y["phase"])
        assert d[0]>0
        slopes.append(d)
    # Coarse exact counting certificate via total winding and min separation.
    gap=min(x[0] for x in slopes)
    span=samples[0]["phase"][1]-samples[-1]["phase"][0]
    M=cs.power_floor(B)[1];rho=F(1,M)
    assert rho<F(1,2)
    # At most ceil(span)+2 translates of a circular arc intersect the range.
    cap=min(B,(cs.ceil(span)+3)*(1+cs.floor((2*rho+2*max(x["phase"][1]-x["phase"][0] for x in samples))/gap)))
    flags=[];counts=[]
    if contacts:
        for j,y in enumerate(samples):
            f=[]
            for x in samples[:j]:
                lo,hi=sub(y["phase"],x["phase"])
                c,p=cs.contacts(lo,hi,rho)
                f.append("1" if c else "?" if p else "0")
            marks="".join(f);flags.append(marks)
            counts.append(sum(x!="0" for x in marks))
        assert max(counts,default=0)<=cap
    return dict(B=B,m=m,t=t,C=C,age0=age0,mismatch=mismatch,samples=samples,
                gap=gap,span=span,rho=rho,cap=cap,flags=flags,
                possible_ranks=math.prod(1+c for c in counts),max_previous=max(counts,default=0),
                character=mean_character([x["phase"] for x in samples]))


def encode(x):return json.dumps(x,default=str,sort_keys=True,separators=(",",":"))
def digest(x):return hashlib.sha256(encode(x).encode()).hexdigest()
def outward(I,P=48):
    D=2**P
    return [F(cs.floor(D*I[0]),D),F(cs.ceil(D*I[1]),D)]
def compact(d):
    out=dict(scope=d["scope"],full_sha256=digest(d),transport=d["transport"],
             mixtures=[],grades=[],kl=[],banks=[],aperture_control=d["aperture_control"])
    for z in d["mixtures"]:
        w={k:z[k] for k in ("N","a","K","marks","norm","gamma","roots","wmean","w2","ymean","fisher")}
        w["log_rates_outward"]={k:outward(v) for k,v in z["log_rates"].items()}
        w["oily_outward"]={k:outward(v) for k,v in z["oily"].items()}
        w["orientation_outward"]=outward(z["orientation"])
        w["sha256"]=digest(z);out["mixtures"].append(w)
    for z in d["grades"]:
        w={k:v for k,v in z.items() if k!="modes"}
        w["modes"]=[dict(z=m["z"],limit=m["limit"],expectation=outward(m["expectation"]),
                          scaled_covariance=outward(m["scaled_covariance"])) for m in z["modes"]]
        w["sha256"]=digest(z);out["grades"].append(w)
    for z in d["kl"]:
        out["kl"].append(dict(N=z["N"],M=z["M"],ratio=z["ratio"],
                              forward_outward=outward(z["forward"]),reverse_outward=outward(z["reverse"]),
                              joint_reverse_outward=outward(z["joint_reverse"]),
                              hidden_chronology_outward=outward(z["hidden_chronology"]),
                              survival=z["survival"],sha256=digest(z)))
    for z in d["banks"]:
        w={k:v for k,v in z.items() if k not in ("samples","character")}
        w["character_outward"]={k:outward(v) for k,v in z["character"].items() if k!="error"}
        w["samples"]=[dict(N=x["N"],age_upper=x["age_upper"],age_true=x["age_true"],
                            depth=x["depth"],sha256=digest(x)) for x in z["samples"]]
        w["anchors"]=[z["samples"][j] for j in (0,len(z["samples"])//2,len(z["samples"])-1)]
        w["sha256"]=digest(z);out["banks"].append(w)
    return out
def run():
    mixtures=[mixture(n) for n in (1,17,64,257,1024)]
    return dict(scope="authentic birth-relative virtual field; auxiliary positive mixture and distinct birth-bank phases",
                transport=transport([(0,3,17),(17,64,85),(193,257,273)]),
                mixtures=mixtures,grades=[oily_grade(x["N"],x) for x in mixtures[1:]],
                kl=[birth_kl(mixtures[2],mixtures[3]),birth_kl(mixtures[3],mixtures[4])],
                aperture_control=dict(N=3,m=723,result=actual_age(3,723)),
                banks=[birth_bank(128,15,0),birth_bank(193,255,-1),birth_bank(256,15,1),birth_bank(513,1,1,False),birth_bank(1024,1,2,False)])

if __name__=="__main__":
    d=run(); print(encode(d if "--full" in sys.argv else compact(d)))
