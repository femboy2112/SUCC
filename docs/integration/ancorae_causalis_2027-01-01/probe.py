#!/usr/bin/env python3
"""Original-zero log2 Padé anchor and block packing, all exact rational arithmetic."""
from fractions import Fraction as F
from math import gcd, lcm, isqrt
from collections import Counter
from pathlib import Path
import gzip, json, sys
sys.set_int_max_str_digits(0)
OUT=Path(__file__).resolve().parent

def force(n):
    c=-2/F(8*n-6)-1/F(8*n-4)-F(1,2)/F(8*n-2)-F(1,4)/F(8*n)
    d=4/F(8*n-7)+2/F(8*n-6)-1/F(8*n-4)-1/F(8*n-3)-F(1,2)/F(8*n-2)+F(1,4)/F(8*n)
    s=4/F(8*n-7)-2/F(8*n-4)-1/F(8*n-3)-1/F(8*n-2)
    assert c+d==s
    return s,c

def coeffs(n):
    c=[(-2)**n]; old=0
    for r in range(2*n):
        num=3*(n-r)*c[-1]+(r-1-2*n)*old
        v,rem=divmod(num,-2*(r+1)); assert rem==0
        old=c[-1]; c.append(v)
    return c

def pade(n):
    c=coeffs(n); A=c[n]; D=lcm(*range(1,n+1)); P=0
    for r,v in enumerate(c):
        k=r-n
        if k>0:P-=v*(2**k-1)*(D//k)
        if k<0:
            j=-k; u,rem=divmod(v,2**j);assert rem==0
            P-=u*(2**j-1)*(D//j)
    Q=A*D
    assert n>=1 and A>0 and Q>0 and D<=4**n and A<6**n
    return P,Q,A,D

def direct_coeffs(n):
    c=[1]
    for _ in range(n):
        z=[0]*(len(c)+2)
        for i,v in enumerate(c):
            z[i]-=2*v;z[i+1]+=3*v;z[i+2]-=v
        c=z
    return c

def log_bounds(n):
    x=F(1,3)
    z=2*sum((x**(2*k+1)/(2*k+1) for k in range(n)),F())
    return z,z+2*x**(2*n+1)/((2*n+1)*(1-x*x))

def calibration():
    low,high=log_bounds(120); prev=F(-1)
    for n in range(1,21):
        assert coeffs(n)==direct_coeffs(n)
        P,Q,A,D=pade(n)
        v=F(P,Q)
        assert prev<v<low<high<v+F(7,40)**n/A
        assert 0<low-v and high-v<F(7,40)**n/A
        prev=v
    # Nonvacuous exact packing and mutation controls: synthetic periodic centers.
    # y=1/15 -> every lag hits. y=1/17 -> only even lags hit.
    # y=1/7 -> only multiples of 3. No assertion that a rational is native.
    checks=[]
    for y,period in [(F(0),1),(F(1,15),1),(F(1,17),2),(F(1,7),3)]:
        eps=F(1,16**12); hits=[k for k in range(1,13) if norm((16**k-1)*y)<=eps]
        assert hits==list(range(period,13,period))
        for d in (1,2,4,8,12):
            allowed=sum(norm((16**t-1)*y)<=(16**t+1)*eps for t in range(1,d))
            cap=((12+d-1)//d)*(1+allowed)
            assert len(hits)<=cap
        g=gcd(*hits)
        assert norm((16**g-1)*y)==0
        checks.append(dict(y=str(y),period=period,hits=hits))
    # In a block of length two the even-only control has one excluded spacing;
    # mutating the certificate to exclude the true even spacing gives a false bound.
    y=F(1,17); hits=[l for l in range(1,13) if norm((16**l-1)*y)==0]
    assert len(hits)>((12+3-1)//3)  # erroneous 'no short differences' at d=3
    return dict(independent_polynomial_checks=20,positive_periodic_controls=checks,
                excluded_true_spacing_mutation_rejected=True)

def norm(x):
    r=x%1
    return min(r,1-r)

def primes(n):
    s=bytearray(b'\x01')*(n+1);s[:2]=b'\x00\x00'
    for p in range(2,isqrt(n)+1):
        if s[p]:s[p*p:n+1:p]=b'\x00'*((n-p*p)//p+1)
    return [i for i,b in enumerate(s) if b]

def atlas(B):
    m=B.bit_length()-1;L=2**(9*m//20); M=1
    while M<2*2**((2*m+4)//5):M*=16
    return L,M,(M.bit_length()-1)//4

def tails(n,digits):
    # Independent original BBP recurrence tail, exact directed grid enclosure.
    G=16**digits; scale=G; lo=[0,0]
    for k in range(1,digits+1):
        scale//=16
        for i,f in enumerate(force(n+k)):
            assert abs(f)<1
            lo[i]+=scale*f.numerator//f.denominator
    return [(F(x,G),F(x+digits+1,G)) for x in lo]

def floor(x):return x.numerator//x.denominator

def atan_bracket(q,n):
    x=F(1,q)
    t=sum(((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n)),F())
    u=t+(-1)**n*x**(2*n+1)/(2*n+1)
    return min(t,u),max(t,u)

def pi_bracket(n):
    a,b=atan_bracket(5,n);c,d=atan_bracket(239,n)
    return 16*a-4*d,16*b-4*c

def recover_entry(B):
    # Only poles determine entry conductor; no observed numerator is an input.
    D=lcm(*(f.denominator for i in range(1,B+1) for f in force(i)))
    # Conservative exact degree and tail budget until interval <1/D.
    n=1; target=4*D*2**(4*B-3)
    while target*7**n>=80**n:n+=1
    P,Q,A,Dp=pade(n)
    rad=2**(4*B-3)*F(7,40)**n/A
    assert rad<F(1,4*D)
    m=1
    while 4*D*(m+1)>=16**m:m+=1
    (slo,shi),(lo,hi)=tails(B,m)
    center=-F(2**(4*B-3)*P,Q)
    left=D*(center-rad-hi); right=D*(center-lo)
    # Closed interval, retain full sign and all carries.
    a=-floor(-left); b=floor(right); assert a==b
    k=1
    while 4*D*16**(B-1)*20>=5**(2*k+1):k+=1
    plo,phi=pi_bracket(k)
    xleft=D*(16**(B-1)*plo-shi);xright=D*(16**(B-1)*phi-slo)
    sa=-floor(-xleft);sb=floor(xright);assert sa==sb
    actual=[F(),F()]
    for i in range(1,B+1):actual=[16*v+f for v,f in zip(actual,force(i))]
    assert a==D*actual[1] and sa==D*actual[0]
    assert not left<=a+1<=right and not left<=a-1<=right
    assert not xleft<=sa+1<=xright and not xleft<=sa-1<=xright
    return dict(B=B,degree=n,tail_terms=m,conductor=str(D),selected_numerator=str(a),
                interval_left=str(left),interval_right=str(right),width=str(right-left),
                scalar_terms=k,scalar_numerator=str(sa),scalar_interval_left=str(xleft),
                scalar_interval_right=str(xright),scalar_width=str(xright-xleft),
                shear_numerator=str(sa+4*a),plus_minus_one_mutations_rejected=True)

def epoch(B,tape):
    L,M,H=atlas(B); K=32 # fixed stress aperture; not calibrated asymptotic K
    assert B%L==0 and H<L-1
    n=2*B; P,Q,A,Dp=pade(n); frac=F(P,Q); P,Q=frac.numerator,frac.denominator
    radius=F(7,40)**n/A
    eta=2**(8*B-3)*radius
    assert eta<F(1,B**8)
    fs=[(F(),F())]+[force(i) for i in range(1,2*B)]
    D=lcm(*(f.denominator for pair in fs for f in pair))
    U=C=0; Z={}; FZ=[]
    for i in range(1,2*B):
        s,c=fs[i]; fi=(int(s*D),int(c*D)); FZ.append(fi)
        U=16*U+fi[0];C=16*C+fi[1]
        if i>=B:Z[i]=(U,C)
    # Original completed coordinate shadow and independent rational BBP tail.
    mod={a:(pow(2,4*a-3,Q)*P)%Q for a in range(B,2*B)}
    checkpoints={}
    for a in (B,B+B//3,2*B-1):
        lo,hi=tails(a,18)[1]
        shadow=-F(2**(4*a-3)*P,Q)
        u=F(Z[a][1],D)
        assert shadow-eta<=u+hi and u+lo<=shadow
        checkpoints[str(a)]=[str(Z[a][0]),str(Z[a][1])]
    # Counterfactual identical forcing & good-prime rails, changed original-zero entry.
    old=lcm(*(p for p in primes(4*B-1) if p>=11))
    entry=lcm(*(f.denominator for pair in fs[:B+1] for f in pair))
    assert entry%old==D%old==0
    (sl,sh),(cl,ch)=tails(B,B+12)
    offs=[]
    for v,lo in zip(Z[B],(sl,cl)):
        offs.append(floor(-old*(F(v%D,D)+lo)+F(1,2)))
    off=tuple(D//old*x for x in offs)
    assert any(off)
    lock={a:tuple(z+16**(a-B)*e for z,e in zip(Z[a],off)) for a in Z}
    # Good-prime bank at both stages; all carry retained for both histories.
    bank=[p for p in primes(8*B-7) if p>=4*B+1 and p%8==1]
    bank=[p for p in bank if pow(16,(p-1)//8,p)==1]
    G=lcm(*bank); assert G>1 and gcd(G,old)==1 and D%G==0 and all(e%G==0 for e in off)
    shocks={2*((p-1)//8)+1:-D//p for p in bank}
    residue_checks=0
    for p in bank:
        u=(p-1)//8; inv=pow(D//p,-1,p)
        for a,(s,c) in Z.items():
            rs=4*pow(16,a-u-1,p)%p
            rc=0 if a<2*u+1 else -pow(4,-1,p)*rs%p
            assert (s*inv%p,c*inv%p,(s+4*c)*inv%p)==(rs,rc,(rs+4*rc)%p)
            assert tuple(v%p for v in lock[a])==(s%p,c%p)
            residue_checks+=1
    def words(z):
        s,c=z; q=(M*s//D,M*c//D,M*(s-c)//D)
        e=q[0]-q[1]-q[2];assert e in (0,1)
        return (*q,e,K*c//D)
    def xyz(z):s,c=z;return s,c,s+4*c
    for a in range(B+1,2*B):
        s,c=FZ[a-1];shock=shocks.get(a,0); sf=(s,c,s+4*c); gs=(0,shock,4*shock)
        assert all((f-g)%G==0 for f,g in zip(sf,gs))
        carries=[];rows=[]
        for z in (Z,lock):
            ks=[]
            for x,y,f,g in zip(xyz(z[a-1]),xyz(z[a]),sf,gs):
                q,r=divmod(x,G);qn,rn=divmod(y,G); k,rr=divmod(16*r+g,G)
                assert y==16*x+f and rn==rr and qn==16*q+(f-g)//G+k
                ks.append(k)
            carries.append(ks)
            u,v=words(z[a-1]),words(z[a]);imp=[v[i]-16*u[i] for i in (0,1,2,4)]
            assert imp[0]==imp[1]+imp[2]+v[3]-16*u[3]
            rows.append([*imp,v[3]])
        assert carries[0]==carries[1]
        tape.append([B,a,*carries[0],*rows[0],*rows[1]])
    # widths from original finite-tail drift, no rounded distance and no seam identification.
    wA=F(1,K)+F(2*L,(8*B+2)*(8*B+3))
    assert wA<F(1,17)
    def possible(res,threshold):
        # distance <= threshold+eta is necessary, exact integer comparison.
        th=threshold+eta
        if th>=F(1,2): return True
        return min(res,Q-res)*th.denominator<=th.numerator*Q
    powers=[pow(16,t,Q) for t in range(L)]
    maxj=min(8,L-H-2)
    js=sorted({1,2,4,maxj} & set(range(1,maxj+1)))
    bounds={}
    for j in js:
        e=wA/16**j
        def cutoff(t):
            th=t+eta
            return Q//2 if th>=F(1,2) else floor(Q*th)
        bounds[j]=(cutoff(e),[cutoff((16**t+1)*(e+eta)) for t in range(L)])
    out={str(j):dict(joint_thin_run_starts=0,anchor_eligible=0,block_cap=0,
                gcd_panel_cap=0,shadow_excluded_lock_thin=0,anchor_possible_shorts=0,
                eligible=0,nontrivial_block_rows=0,strict_block_vs_unfiltered_rows=0,
                conditional_min_cap=0) for j in js}
    counts={}
    actual_tags={a:(words(z)[0]%M,words(z)[4]%K) for a,z in Z.items()}
    lock_tags={a:(words(z)[0]%M,words(z)[4]%K) for a,z in lock.items()}
    assert all(t==(M-1,0) for t in lock_tags.values())
    for label,tags in [('actual',actual_tags),('lock',lock_tags)]:
        joints=scalar=runs=angular=angular_runs=0
        for base in range(B,2*B,L):
            end=base+L
            for lag in range(H+1,L):
                seq=[]
                for a in range(base,end-lag):
                    s,c=tags[a];ss,cc=tags[a+lag]
                    scalar+=s==ss;angular+=c==cc
                    angular_runs+=(c==cc and (a==base or tags[a-1][1]!=tags[a+lag-1][1]))
                    seq.append((s,c)==(ss,cc))
                for i,h in enumerate(seq):
                    if not h:continue
                    joints+=1;runs+=i==0 or not seq[i-1]
                    for j in js:
                        if i+j<len(seq) and all(seq[i:i+j+1]):
                            a=base+i
                            res=mod[a]*(powers[lag]-1)%Q
                            poss=min(res,Q-res)<=bounds[j][0]
                            if label=='actual':
                                assert poss,('native anchor failure',B,a,lag,j)
                                out[str(j)]['joint_thin_run_starts']+=1
                            elif not poss:out[str(j)]['shadow_excluded_lock_thin']+=1
        counts[label]=dict(scalar=scalar,joints=joints,runs=runs,angular=angular,angular_runs=angular_runs)
    for base in range(B,2*B,L):
        end=base+L
        for a in range(base,end-H-1):
            res=[mod[a]*(p-1)%Q for p in powers]
            for j in js:
                dct=out[str(j)]; eps=wA/16**j
                # Thin start may have j future paid entries only inside same cell.
                top=end-a-j-1; low=H+1; N=max(0,top-low+1)
                if not N:continue
                thin=[l for l in range(low,top+1) if min(res[l],Q-res[l])<=bounds[j][0]]
                dct['anchor_eligible']+=len(thin);dct['eligible']+=N
                # Use only short anchor tests, not the above long-lag count.
                s=[0]
                for t in range(1,min(N,L)):
                    s.append(s[-1]+(min(res[t],Q-res[t])<=bounds[j][1][t]))
                ds=sorted({1,N,*[2**k for k in range(N.bit_length()) if 2**k<=N]})
                cap=min(N,*[((N+d-1)//d)*(1+s[d-1]) for d in ds])
                dct['anchor_possible_shorts']+=s[-1]
                assert len(thin)<=cap
                dct['block_cap']+=cap; dct['nontrivial_block_rows']+=cap<N
                dct['strict_block_vs_unfiltered_rows']+=cap<N
                # Exact common-period panel: actual hits (not uncertain shadow set)
                # in low..min(j,top) have a common reduced denominator.
                T=min(j,top); panel=max(0,T-low+1); gcap=panel
                if panel:
                    compatible=[]
                    for g in range(1,T+1):
                        for m in range(max(low,g),T+1):
                            if m%g==0 and possible(res[g],F(16**g-1,16**m-1)*eps):
                                compatible.append(g);break
                    gcap=max((T//g-(low-1)//g for g in compatible),default=0)
                    gcap=min(panel,gcap)
                dct['gcd_panel_cap']+=gcap
                dct['conditional_min_cap']+=min(len(thin),cap,N-panel+gcap)
    for j in js:
        d=out[str(j)]; a=counts['actual']
        assert d['joint_thin_run_starts']<=d['conditional_min_cap']
        assert a['joints']<=j*a['runs']+d['conditional_min_cap']
        d['bound_normalized']=str(F(2*M*K*(j*a['runs']+d['conditional_min_cap']),B*L))
        d['block_only_normalized']=str(F(2*M*K*(j*a['runs']+d['block_cap']),B*L))
        d['anchor_only_persistence_normalized']=str(F(2*M*K*d['anchor_eligible'],B*L))
    assert any(d['shadow_excluded_lock_thin'] for d in out.values())
    print(B,'L/M/K',L,M,K,'actual',counts['actual'],'lock',counts['lock'],
          'j/paidthin/shadow/block/excludedlock',[(j,*[out[str(j)][k] for k in ('joint_thin_run_starts','anchor_eligible','block_cap','shadow_excluded_lock_thin')]) for j in js],flush=True)
    return dict(B=B,L=L,M=M,H=H,K=K,pade_n=n,pade_P=str(P),pade_Q=str(Q),A=str(A),integral_D=str(Dp),
                eta=str(eta),D=str(D),old=str(old),bank=bank,bank_G=str(G),residue_checks=residue_checks,
                offset_numerators=list(map(str,offs)),checkpoints=checkpoints,wA=str(wA),
                counts=counts,renewal=out)

def main():
    cal=calibration();tape=[]; receipts={}
    recovery=[recover_entry(B) for B in (8,31,128,257)]
    print("entry recovery",[(r["B"],r["degree"],r["tail_terms"]) for r in recovery],flush=True)
    for B in (128,256,512,1024,2048):
        receipts[str(B)]=epoch(B,tape)
    (OUT/'receipt.json').write_text(json.dumps(dict(calibration=cal,recovery=recovery,epochs=receipts,carry_rows=len(tape)),indent=1)+'\n')
    payload=json.dumps(dict(columns=['B','clock','kappa_U','kappa_A','kappa_V','native_U_imp','native_C_imp','native_D_imp','native_K_imp','native_seam','lock_U_imp','lock_C_imp','lock_D_imp','lock_K_imp','lock_seam'],rows=tape),separators=(',',':')).encode()
    (OUT/'carry_tape.json.gz').write_bytes(gzip.compress(payload,mtime=0))
if __name__=='__main__':main()
