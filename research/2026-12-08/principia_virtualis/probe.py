#!/usr/bin/env python3
"""Independent exact finite calibrations for the virtual-field and ramp criteria.
No pi digits are imported. Decimal displays are rounded views of exact rationals.
The matching bank uses certified downward quantization to a 2^48 grid.
"""
from fractions import Fraction as F
from math import comb, gcd, lcm
from collections import Counter
from itertools import product
import json

LANES = (1,4,5,6)
WEIGHTS = (4,-2,-1,-1)
Z = [F(j,8) for j in LANES]


def kick(n):
    return sum(F(w,8*(n-1)+j) for j,w in zip(LANES,WEIGHTS))


def fac_small(x):
    out={}; p=2
    while p*p<=x:
        if x%p==0:
            e=0
            while x%p==0: x//=p; e+=1
            out[p]=e
        p+=1 if p==2 else 2
    if x>1: out[x]=out.get(x,0)+1
    return out


def crt(parts):
    x=0; m=1
    for a,q in parts:
        x+=m*((a-x)*pow(m,-1,q)%q); m*=q
    return x,m


def source_primary(N,S):
    """Compute 15*U_N's selected carry word using only modular numerators."""
    rows=[15*kick(n) for n in range(1,N+1)]
    factors={}; fs=[]
    for r in rows:
        f=fac_small(r.denominator); fs.append(f)
        for p,e in f.items(): factors[p]=max(e,factors.get(p,0))
    L=1
    for p,e in factors.items(): L*=p**e
    assert L%2
    terms=[r.numerator*(L//r.denominator) for r in rows]
    g=1; prime_reads={}; visits=0
    for p,e in sorted(factors.items()):
        pe=p**e
        # The other terms are zero mod p^e; no unwrapped M is built.
        m=sum(pow(16,N-n,pe)*terms[n-1] for n in range(1,N+1) if p in fs[n-1])%pe
        visits+=sum(p in f for f in fs)
        v=0; u=m
        while v<e and u%p==0: u//=p; v+=1
        g*=p**v; prime_reads[p]=(e,m,v)
    q=L//g
    MS=sum(pow(16,N-n,S)*(u%S) for n,u in enumerate(terms,1))%S
    # S=16^B in this application. Older terms vanish in this binary port.
    if S>1:
        B=(S.bit_length()-1)//4
        assert S==16**B
        recent=sum(pow(16,N-n,S)*rows[n-1].numerator*pow(rows[n-1].denominator,-1,S)
                   for n in range(max(1,N-B+1),N+1))%S
        assert recent==MS*pow(L,-1,S)%S
    else: recent=0
    aS=MS*pow(g,-1,S)%S
    parts=[]
    for p,(e,m,v) in prime_reads.items():
        if v<e:
            pe=p**(e-v)
            ar=(m//p**v)*pow(g//p**v,-1,pe)%pe
            parts.append((ar,pe))
    r,q2=crt(parts); assert q==q2
    w=(aS-r)*pow(q,-1,S)%S
    # Independent direct unwrapped recurrence and fraction comparison.
    U=F(0)
    for n in range(1,N+1): U=16*U+kick(n)
    actual=15*U
    C=actual.numerator//actual.denominator
    assert actual.denominator==q and actual.numerator%S==aS
    assert actual.numerator%q==r and C%S==w
    # Unreduced primary lift: retain each literal primary numerator, no CRT floor.
    lifts=[]
    for p,(e,m,v) in prime_reads.items():
        pe=p**e
        lifts.append((m*pow(L//pe,-1,pe)%pe,pe))
    field=sum(F(u,pe) for u,pe in lifts)
    ell=field.numerator//field.denominator
    assert field-ell==F(r,q) and 0<=ell<len(lifts)
    virtual_word=(recent-sum(u*pow(pe,-1,S) for u,pe in lifts))%S
    assert (virtual_word+ell)%S==w
    return w,q,r,aS,C,parts,visits,virtual_word,ell


def energy(xs,D):
    n=len(xs); u=[n*x-j*D for j,x in enumerate(sorted(xs))]
    return F(1,6*n*n)+F(2*(n*sum(v*v for v in u)-sum(u)**2),n**4*D*D)


def signed_green(xs,ys,D):
    assert len(xs)==len(ys)
    n=len(xs); counts=Counter(xs); counts.subtract(ys)
    c=0; last=0; a=b=0
    for x,w in sorted(counts.items()):
        gap=x-last; a+=gap*c; b+=gap*c*c
        c+=w; last=x
    assert c==0
    return F(2*(D*b-a*a),D*D*n*n)


def pair_green(xs,ys,D):
    if ys is None: ys=[]
    n=len(xs); signed=[(x,1) for x in xs]+[(y,-1) for y in ys]
    return sum(a*b*(F(1,6)-F((x-y)%D,D)*(1-F((x-y)%D,D)))
               for x,a in signed for y,b in signed)/n**2


def word_cloud(w,B):
    S=16**B; D=lcm(S,B)
    xs=[((w*16**i)%S)*(D//S) for i in range(B)]
    ys=[(x+i*(D//B))%D for i,x in enumerate(xs)]
    return xs,ys,D


def word_energy(w,B):
    xs,ys,D=word_cloud(w,B)
    return energy(xs,D),signed_green(xs,ys,D)


def alias_units(q,d,rD,aS,S,w):
    # All r' in [0,q) satisfying retained odd and binary constraints.
    r0,_=crt([(rD,d),((aS-q*w)%S,S)])
    return [r for r in range(r0,q,d*S) if gcd(r,q)==1]


def small_alias_checks():
    n=0
    for q in (3,9,15,21,27,35,45,63,75,105,135,315):
        for d in [i for i in range(1,q+1) if q%i==0]:
            for rD in range(d):
                if gcd(rD,d)!=1: continue
                for S in (4,8,16):
                    aS=(q+3)%S
                    old=Counter((aS-r)*pow(q,-1,S)%S for r in range(rD,q,d) if gcd(r,q)==1)
                    new={w:len(alias_units(q,d,rD,aS,S,w)) for w in range(S)}
                    assert all(new[w]==old[w] for w in range(S))
                    # Injection of the arithmetic progression when q/d <= S.
                    if q//d<=S: assert max(new.values())<=1
                    n+=S
    return n


def de_bruijn(k,n):
    a=[0]*(k*n+1); seq=[]
    def db(t,p):
        if t>n:
            if n%p==0: seq.extend(a[1:p+1])
        else:
            a[t]=a[t-p]; db(t+1,p)
            for j in range(a[t-p]+1,k): a[t]=j; db(t+1,t)
    db(1,1); return seq


def choose_alias(q,r,aS,S,parts,w):
    # Greedy retained prime powers with a deliberately large complement.
    D=1; cap=q//(S*(1<<12))
    for _,p in sorted(parts,key=lambda t:t[1],reverse=True):
        if D*p<=cap: D*=p
    assert q%D==0 and gcd(D,S)==1
    if q//D<S: return None
    r0,_=crt([(r%D,D),((aS-q*w)%S,S)])
    for u in range(r0,q,D*S):
        if gcd(u,q)==1:
            assert u%D==r%D and (aS-u)*pow(q,-1,S)%S==w
            return D,u
    return D,None


def direct_p(k):
    """Newton-difference evaluation of the original four Meixner polynomials."""
    if k==0: return F(0)
    out=F(0)
    for z,w in zip(Z,WEIGHTS):
        v,s=F(1),F(1)
        for l in range(1,k+1):
            v*=15*(z+l-1)/l; s+=comb(k,l)*v
        a=[(1-sum(comb(k,l)*(-15)**l*comb(x,l) for l in range(min(x,k)+1))/s)/(x+z) for x in range(k)]
        v=F(0)
        for l in range(k):
            v+=a[0]/15**l; a=[b-a for a,b in zip(a,a[1:])]
        out+=w*v/120
    return out


def moment_tape(n):
    """Exact Wronskian reconstruction, independent direct check at orders 1..8."""
    ds=[]
    for z in Z:
        a,b=F(1),(1+15*z)/16
        seq=[a,b]
        for k in range(1,n+1):
            a,b=b,((17*k+1+15*z)*b-k*a)/(16*(k+1)); seq.append(b)
        ds.append(seq)
    I=[sum(w/(a[k]*a[k+1]) for w,a in zip(WEIGHTS,ds))/(8*(k+1)) for k in range(n+1)]
    Y=F(0); X=[]
    for k,i in enumerate(I):
        Ynew=16*Y+i
        if k<8: assert Ynew/16**(k+1)==direct_p(k+1)
        X.append(Ynew-Y); Y=Ynew
    return X,I


def fixed_floor(a,D): return (a.numerator*D//a.denominator)%D


def moment_matches():
    D=1<<48; err=F(16,D)
    X,I=moment_tape(3*128)
    qx=[fixed_floor(16*x,D) for x in X]
    qi=[fixed_floor(10*i,D) for i in I]
    epss=[F(1,100),F(1,200),F(1,500)]
    data=[]
    for B in (8,16,32,64,128):
        xs=qx[B:2*B]; js=[]
        for j in range(B):
            ys=[(x+qi[k+j])%D for k,x in enumerate(xs,B)]
            J=signed_green(xs,ys,D)
            if B==8: assert J==pair_green(xs,ys,D)
            js.append(J)
        out={"B":B,"J_min":round(float(min(js)),9),"J_max":round(float(max(js)),9),
             "J_mean":round(float(sum(js)/B),9),"J0":round(float(js[0]),9),
             "E":round(float(energy(xs,D)),9),"matches_certified_lower":[sum(v+err<=e for v in js) for e in epss],
             "matches_certified_upper":[sum(v-err<=e for v in js) for e in epss]}
        data.append(out)
    return data


def vf_checks():
    # Real rational unit lifts with vacuum coherence; test exact linear channel
    # C_P(R)=Pi R Pi + discarded trace * |vac><vac|, P keeps first excitation.
    def outer(v): return [[a*b for b in v] for a in v]
    def compress(M,keep):
        R=[[M[i][j] if i in keep and j in keep else F(0) for j in range(len(M))] for i in range(len(M))]
        R[0][0]+=sum(M[i][i] for i in range(len(M)) if i not in keep)
        return R
    def dephase(M): return [[v if (i==0)==(j==0) else F(0) for j,v in enumerate(row)] for i,row in enumerate(M)]
    n=0
    # rational unit sphere from stereographic coordinates, small ball.
    for p,q,r in product([F(-1,4),F(0),F(1,4)],repeat=3):
        norm=p*p+q*q+r*r
        v=[(1-norm)/(1+norm),2*p/(1+norm),2*q/(1+norm),2*r/(1+norm)]
        if sum(x*x for x in v[1:])>F(1,2): continue
        M=outer(v); assert sum(M[i][i] for i in range(4))==1
        Mneg=outer([v[0],*[-x for x in v[1:]]])
        assert dephase(M)==dephase(Mneg)
        if any(v[1:]): assert M!=Mneg
        A=compress(M,{0,1,2}); B=compress(A,{0,1})
        assert B==compress(M,{0,1})
        assert dephase(A)==compress(dephase(M),{0,1,2})
        assert A[0][0]==M[0][0]+M[3][3]
        assert A[0][1]==v[0]*v[1]
        assert sum(A[i][i] for i in range(4))==1
        n+=1
    return n


def main():
    data={"scope":"exact rational arithmetic except rounded displays; no asymptotic inference",
          "small_CRT_word_count_checks":small_alias_checks(),"coherent_projection_checks":vf_checks(),
          "source_terminal":[],"moment_bank":[]}
    # Independent pair-sum and word stability controls on small grids.
    n=0
    for B in (2,3,4):
        for w in (0,1,15,16**B-1,16**(B-1)):
            xs,ys,D=word_cloud(w,B)
            assert energy(xs,D)==pair_green(xs,None,D)
            assert signed_green(xs,ys,D)==pair_green(xs,ys,D); n+=1
    data['exact_energy_pair_checks']=2*n
    for B in (8,16,32,64,128,256,512):
        S=16**B; w,q,r,aS,C,parts,visits,v,ell=source_primary(2*B+1,S)
        E,J=word_energy(w,B)
        Ev,Jv=word_energy(v,B)
        # Distance bound valid for any word, without carrying or digit Hamming assumptions.
        delta=sum(min(F(1,2),F(ell,16**j)) for j in range(1,B+1))/B
        assert abs(E-Ev)<=2*delta and abs(J-Jv)<=8*delta
        zeroE,zeroJ=word_energy(0,B)
        assert zeroE==F(1,6) and zeroJ==F(1,6)*(1-F(1,B*B))
        alias=choose_alias(q,r,aS,S,parts,0)
        row={"B":B,"q_bits":q.bit_length(),"primary_term_visits":visits,
             "E_terminal":round(float(E),10),"J_ramp":round(float(J),10),
             "primary_additive_E":round(float(Ev),10),"primary_additive_J_ramp":round(float(Jv),10),
             "crt_lift_winding":ell,"J_transport_bound":round(float(8*delta),10),
             "zero_alias_found":False}
        if alias and alias[1] is not None:
            D,r0=alias; C0=(C//S)*S; A0=q*C0+r0
            assert A0%S==aS and A0%D==r%D and gcd(A0,q)==1
            assert abs(F(A0,q)-F(q*C+r,q))<S+1
            row.update(zero_alias_found=True,retained_D_bits=D.bit_length(),unknown_q_over_D_bits=(q//D).bit_length())
            if B in (16,256):
                m=1 if B==16 else 2
                digs=de_bruijn(16,m); assert len(digs)==B
                assert len({tuple(digs[(i+j)%B] for j in range(m)) for i in range(B)})==B
                good=0
                for digit in digs: good=16*good+digit
                # Use SAME D and primary/binary labels, not a fresh subset.
                rs=alias_units(q,D,r%D,aS,S,good)
                assert rs
                goodE,goodJ=word_energy(good,B)
                row.update(debruijn_alias_found=True,debruijn_E=round(float(goodE),10),debruijn_J=round(float(goodJ),10))
        data['source_terminal'].append(row)
    data['moment_bank']=moment_matches()
    data['moment_bank_tolerances']=['1/100','1/200','1/500']
    data['moment_bank_J_error_bound']='16/2^48'
    data['independent_exact_moment_orders']=8
    print(json.dumps(data,indent=2,sort_keys=True))

if __name__=='__main__': main()
