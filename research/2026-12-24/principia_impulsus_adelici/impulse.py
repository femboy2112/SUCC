"""Prime-conditioned temporal spectral impedance; exact source, outward interval DFT."""
from fractions import Fraction as F
from functools import lru_cache
from collections import defaultdict
from math import floor, ceil, gcd, isqrt
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("impulse_da",HERE.parent/"principia_defectus_adelici/defect.py")
DA=importlib.util.module_from_spec(sp);sp.loader.exec_module(DA)
B,RA,DG,V,SC=DA.B,DA.RA,DA.DG,DA.V,DA.V.C
SCALE=10**10

def kernel(t,b=B):
    t=F(t)%1;u=(b*t)%1
    return t*t-t+F(1,6)-(u*u-u+F(1,6))/b**2

def source_certificate(b=B):
    if b<2:raise ValueError("radix")
    slopes=[F(2*j+1,b)-1 for j in range(b)]
    values=[kernel(F(j,b),b) for j in range(b+1)]
    for j in range(b):
        assert values[j+1]-values[j]==slopes[j]/b
        assert kernel(F(2*j+1,2*b),b)==(values[j]+values[j+1])/2
        if b==B:assert values[j]==SC.kernel(F(j,b))
    jumps=[slopes[0]-slopes[-1]]+[slopes[j]-slopes[j-1] for j in range(1,b)]
    masses=[-v/2 for v in jumps]
    assert masses==[1-F(1,b)]+[-F(1,b)]*(b-1) and sum(masses)==0
    return dict(radix=b,slopes=slopes,values=values,hamiltonian_masses=masses,
                impulse_energy=values[0],grid_energy=sum(values[:-1],F())/b)

# Rectangles (real low/high, imaginary low/high), endpoints integers / SCALE.
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sum_boxes(rows):return tuple(map(sum,zip(*rows))) if rows else (0,0,0,0)
def divide(a,n):return (a[0]//n,-((-a[1])//n),a[2]//n,-((-a[3])//n))
def interval_mul(a,b):
    v=[x*y for x in a for y in b]
    return min(v),max(v)
def mul(a,b):
    ac=interval_mul(a[:2],b[:2]);bd=interval_mul(a[2:],b[2:])
    ad=interval_mul(a[:2],b[2:]);bc=interval_mul(a[2:],b[:2])
    return divide((ac[0]-bd[1],ac[1]-bd[0],ad[0]+bc[0],ad[1]+bc[1]),SCALE)
def overlaps(a,b):return max(a[0],b[0])<=min(a[1],b[1]) and max(a[2],b[2])<=min(a[3],b[3])
def bounds_sq(a):
    def sq(l,u):return (0 if l<=0<=u else min(l*l,u*u),max(l*l,u*u))
    x,y=sq(*a[:2]),sq(*a[2:])
    return F(x[0]+y[0],SCALE**2),min(F(1),F(x[1]+y[1],SCALE**2))
def sqrt_hi(x):
    z=ceil(F(x)*SCALE**2);k=isqrt(z)
    return F(k+(k*k<z),SCALE)
def sqrt_lo(x):return F(isqrt(floor(F(x)*SCALE**2)),SCALE)

@lru_cache(maxsize=16384)
def _unit(t):
    if t==0:return (SCALE,SCALE,0,0)
    if t==F(1,4):return (0,0,SCALE,SCALE)
    if t==F(1,2):return (-SCALE,-SCALE,0,0)
    if t==F(3,4):return (0,0,-SCALE,-SCALE)
    x,y,e=SC.unit_circle_box(t)
    return floor((x-e)*SCALE),ceil((x+e)*SCALE),floor((y-e)*SCALE),ceil((y+e)*SCALE)
def unit(t):return _unit(F(t)%1)

def spectrum(turns):
    n=len(turns)
    if not n:raise ValueError("empty spectrum")
    us=[unit(t) for t in turns]
    root=[unit(-F(j,n)) for j in range(n)]
    z=[divide(sum_boxes([mul(v,root[(j*k)%n]) for j,v in enumerate(us)]),n) for k in range(n)]
    energy=[bounds_sq(v) for v in z]
    assert sum(x[0] for x in energy)<=1<=sum(x[1] for x in energy)
    return z,energy

def top_tail(sq,K):
    n=len(sq)
    if K<0:raise ValueError("negative budget")
    ix=sorted(range(n),key=lambda i:(-sq[i][0],i))[:K]
    if K>=n:return ix,F(0),F(0)
    lo=max(F(0),1-sum(sorted((v[1] for v in sq),reverse=True)[:K]))
    hi=min(F(1),1-sum(sq[i][0] for i in ix))
    return ix,lo,hi

def fiber(primary,complement,K):
    if len(primary)!=len(complement) or not primary:raise ValueError("matching nonempty histories")
    n=len(primary);aa,ae=spectrum(primary);bb,be=spectrum(complement)
    # Opposite temporal frequencies; no conjugation of the physical complement.
    fused=sum_boxes([mul(aa[j],bb[-j%n]) for j in range(n)])
    mean=divide(sum_boxes([unit(a+b) for a,b in zip(primary,complement)]),n)
    assert overlaps(fused,mean)
    alpha=max(v[1] for v in ae)
    K=min(K,n);ix,tl,tu=top_tail(be,K)
    cap=min(F(1),sqrt_hi(K*alpha)+sqrt_hi(tu))
    ml,mh=bounds_sq(mean)
    lower=max(F(0),sqrt_lo(ml)-sqrt_hi(K*alpha))**2
    assert tl<=tu and lower<=tu and ml<=cap**2
    return dict(n=n,primary=primary,complement=complement,primary_spectrum=aa,
                complementary_spectrum=bb,primary_energy=ae,complementary_energy=be,
                signed_mean=mean,signed_fusion=fused,mean_energy=(ml,mh),
                alpha=alpha,tail=(tl,tu),top=ix,selected_cap=cap,tail_necessary=lower)

def measure(bank,block,n2,n3,K):
    if min(n2,n3)<1 or K<0:raise ValueError("resolution")
    Q=2**n2*3**(n3+1);rows=block["rows"];L=len(rows)
    labels=defaultdict(list)
    for i,z in enumerate(rows):
        a=RA.mixed_address(z["J"],n2,n3)
        assert 4*z["J"]>=n2+3+RA.val(a["r"],2)
        lab=(a["c"],a["dyadic"],a["ternary"])
        assert RA.mixed_inverse(*lab,n2,n3)==z["J"]%Q
        labels[lab].append(i)
    s,k,d,r,h=[bank[z] for z in ("s","k","d","r","h")]
    C=h*(B**k-1)*(B**r-1)*(B**(block["offset"]+s+d)-1)
    # Exact Gamma multiplicative kick, shared across all prime complements.
    kicks=[]
    for lab,ix in labels.items():
        for i,j in zip(ix,ix[1:]):
            a,b=rows[i],rows[j];J=a["J"]
            assert b["J"]-J==Q
            assert b["q"]==B**Q*a["q"] and b["q_next"]==B**Q*a["q_next"]
            def motion(start):
                return -sum((bank["forces"][t]["force"]/B**(t+1) for t in range(start,start+Q)),F())
            defect=h*B**Q*(a["q_next"]*motion(J+r)-a["q"]*motion(J))
            assert defect==b["ref"]-B**Q*a["ref"]
            kicks.append(dict(label=lab,indices=[i,j],defect=defect))
    out=[];lost=[];W=0;alpha=tail_lo=tail_hi=inv=cap=F(0)
    for pole in bank["packet"]:
        p=pole["p"];weight=p.bit_length()-1;order=DA.DS.order(p);reduced=order//gcd(order,Q)
        primary=[];comp=[];other=[]
        for row in rows:
            a=F(C*pole["residue"]*pow(B,row["J"]-d,p)%p,p)
            assert DG.project_primary(row["ref"],p)==a
            v=(row["ref"]-a)%1
            remainder=(v-row["dyadic"]-row["ternary"])%1
            assert (a+row["dyadic"]+row["ternary"]+remainder-row["ref"])%1==0
            primary.append(a);comp.append(v);other.append(remainder)
        record=dict(p=p,weight=weight,order=order,reduced_order=reduced,
                    primary=primary,complement=comp,other=other)
        if C%p==0:lost.append(record);continue
        W+=weight;cells=[]
        for lab,ix in labels.items():
            x=[primary[i] for i in ix];y=[comp[i] for i in ix]
            assert all((v-B**Q*u)%1==0 for u,v in zip(x,x[1:]))
            obs=fiber(x,y,K);n=len(ix);wt=weight*n
            alpha+=wt*obs["alpha"];tail_lo+=wt*obs["tail"][0];tail_hi+=wt*obs["tail"][1]
            inv+=wt*obs["tail_necessary"];cap+=wt*obs["selected_cap"]
            cells.append(dict(label=lab,indices=ix,receipt=obs))
        for g in kicks:
            i,j=g["indices"];assert (comp[j]-B**Q*comp[i]-g["defect"])%1==0
        out.append(dict(**record,cells=cells))
    refmean=divide(sum_boxes([unit(row["ref"]) for row in rows]),L)
    error=min(F(2),7*sum(max(abs(x) for x in row["source_correction"]) for row in rows)/L)
    selected_box=(refmean[0]-ceil(error*SCALE),refmean[1]+ceil(error*SCALE),
                  refmean[2]-ceil(error*SCALE),refmean[3]+ceil(error*SCALE))
    lo,hi=bank["source_interval"]
    direct=divide(sum_boxes([unit(row["coef"]*(lo+hi)/2) for row in rows]),L)
    direct_error=min(F(2),7*(hi-lo)*sum(abs(row["coef"]) for row in rows)/(2*L))
    pad=ceil(direct_error*SCALE)
    direct_box=(direct[0]-pad,direct[1]+pad,direct[2]-pad,direct[3]+pad)
    assert overlaps(selected_box,direct_box)
    intersection=(max(selected_box[0],direct_box[0]),min(selected_box[1],direct_box[1]),
                  max(selected_box[2],direct_box[2]),min(selected_box[3],direct_box[3]))
    result=dict(Q=Q,K=K,L=L,source_interval=bank["source_interval"],rows=rows,kicks=kicks,
                W=W,surviving=out,lost=lost,reference_mean=refmean,selected_mean=selected_box,
                reference_energy=bounds_sq(refmean),selected_energy=bounds_sq(intersection),source_error=error,
                direct_selected_mean=direct_box,direct_source_error=direct_error,selected_intersection=intersection)
    if not W:return dict(**result,status="empty surviving packet")
    Z=W*L;alpha/=Z;tail_lo/=Z;tail_hi/=Z;inv/=Z;cap/=Z
    aggregate=min(F(1),sqrt_hi(K*alpha)+sqrt_hi(tail_hi))
    assert result["reference_energy"][0]<=cap**2 and inv<=tail_hi
    assert result["selected_energy"][0]<=min(F(1),cap+error)**2
    return dict(**result,status="certified",alpha=alpha,tail=(tail_lo,tail_hi),
                inverse_tail=inv,reference_cap=cap,aggregate_cap=aggregate,
                selected_cap=min(F(1),cap+error))

def fejer_certificate(turns,center,M):
    """Positive angular Fejer contact instrument; no small-contact normality claim."""
    if M<2 or not turns:raise ValueError("population/band")
    f=F(sum(abs((F(t)-center+F(1,2))%1-F(1,2))<=F(1,4*M) for t in turns),len(turns))
    modes=[]
    for h in range(1,M):
        box=divide(sum_boxes([unit(h*t) for t in turns]),len(turns))
        modes.append(bounds_sq(box))
    total_lo=1+2*sum((1-F(h,M))*x[0] for h,x in enumerate(modes,1))
    total_hi=1+2*sum((1-F(h,M))*x[1] for h,x in enumerate(modes,1))
    # 4/pi²>2/5; pair distances <=1/(2M); all omitted terms nonnegative.
    impulse=F(2,5)*M*f*f
    assert total_hi>=impulse
    green_lower=max(F(0),impulse-1)/(20*(M-1)**2)
    actual=SC.S.green(turns)
    assert actual>=green_lower
    return dict(M=M,center=center,mass=f,modes=modes,fejer=(total_lo,total_hi),
                contact_lower=impulse,green_lower=green_lower,green_exact=actual)

def controls():
    # Deliberate non-native witnesses; no phase alterations in source banks.
    p=17;phase=[F(j*j,p) for j in range(p)]
    smooth=fiber(phase,[F(0)]*p,1)
    locked=fiber(phase,[(-x)%1 for x in phase],1)
    assert smooth["alpha"]<F(1,16) and smooth["tail"][1]<F(1,1000000)
    assert locked["mean_energy"][0]>F(999999,1000000) and locked["tail_necessary"]>F(1,2)
    # In a genuinely multiplicative but deliberately wrong single-port transport,
    # exact zero kick can coexist with perfect compensation.
    q=31;stride=18;orbit=[F(pow(B,stride*j,q),q) for j in range(12)]
    aligned=[(-x)%1 for x in orbit]
    assert all((v-B**stride*u)%1==0 for u,v in zip(aligned,aligned[1:]))
    assert all((a+b)%1==0 for a,b in zip(orbit,aligned))
    return dict(chirp_smooth=smooth,chirp_aligned=locked,zero_kick_primary=orbit,
                zero_kick_aligned=aligned,zero_kick_receipt=fiber(orbit,aligned,1),
                delta=fejer_certificate([F(0)]*16,F(0),8),
                grid=fejer_certificate([F(j,16) for j in range(16)],F(0),8))
