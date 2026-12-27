"""Exact reproducible receipts. No inference from finite sample to global conjecture."""
from fractions import Fraction as F
from itertools import product
import json
import fractal as f
def run():
    counts={'vacuum_words':0,'renormalized_splits':0,'periodic_words':0,'positive_periodic':0,
            'positive_above_1_noninteger':0,'crt_roundtrips':0,'prefix_suffix_checks':0,'projection_words':0}
    signs={'negative':0,'zero':0,'positive':0}
    for n in range(1,8):
        for w in product(range(1,5),repeat=n):
            E=f.defect(w);A=sum(w)
            assert E==f.defect_sum(w) and (E==0)==(w==(2,)*n)
            signs['negative' if E<0 else 'positive' if E>0 else 'zero']+=1
            if E:
                r=next(i for i,a in enumerate(w) if a!=2)
                assert f.valuation(E)==2*r+min(w[r],2)
            for r in range(1,4):
                assert f.defect((2,)*r+w)==4**r*E
                assert f.defect(w+(2,)*r)==3**r*E
            x,dx,z,dz=f.lattice(w)
            assert 2**A*(z-1)==3**n*(x-1)+E
            q,L=list(f.filter_rows(w))[-1]
            assert L-q==F(E,4**n) and q*z==L+F(3,4)**n*(x-1)
            if E<=0 and x>1:assert z<x
            counts['vacuum_words']+=1
            if n in (3,5,7):
                u,v,sign=f.plot_projection(w)
                assert 0<u<1 and F(1,3)<v<1 and sign==E
                counts['projection_words']+=1
            if n>6:continue
            assert f.real_word(w,F(123,17))==f.apply(w,F(123,17))
            y,N=f.target_class(w)
            for j in range(n+1):
                assert f.ren_compose(w[:j],w[j:])==f.ren(w)
                counts['renormalized_splits']+=1
                a,b=f.cylinder(w[:j]);assert x%b==a
                a,b=f.target_class(w[j:]);assert y%b==a
                counts['prefix_suffix_checks']+=1
            u=f.periodic(w);v=u
            for a in w:
                v,k=f.rational_step(v);assert k==a
            assert v==u;counts['periodic_words']+=1
            if u>0:counts['positive_periodic']+=1
            if u>1 and u.denominator!=1:counts['positive_above_1_noninteger']+=1
            for k in [0,2,17]:
                seed=x+dx*k;end=z+dz*k
                b=A+1+n%3;s=n%4
                depths={2:b,3:s,5:1+n%2,7:1,11:1,13:1,17:1,19:1,23:1,29:1,31:1}
                r=f.make_report(seed,depths)
                t=f.local_transport(w,r,b,s)
                dd=dict(depths);dd[2]-=A;dd[3]+=n
                assert t==f.make_report(end,dd) and f.local_inverse(w,t)==r
                a,M=f.fold_report(r);z0,N=f.fold_report(t)
                assert F(N,M)==F(3**n,2**A)
                lo=seed-F(M-1,2);hi=seed+F(M-1,2)
                assert f.fold_interval(a,M,lo,hi)==seed
                assert f.fold_interval(z0,N,f.apply(w,lo),f.apply(w,hi))==end
                counts['crt_roundtrips']+=1
    stats={'odds':149999,'floor_found':0,'unseen':0,'max_n':0,'first_cross_negative':0,'first_cross_zero':0,'first_cross_positive':0}
    for x in range(3,300000,2):
        y=x;P=B=1;E=0;cross=False
        for n in range(1,401):
            z,a=f.step(y);E=3*E+P*(4-2**a);P*=2**a;B*=3
            assert P*(z-1)==B*(x-1)+E
            if not cross and P>B:
                cross=True;stats['first_cross_negative' if E<0 else 'first_cross_zero' if E==0 else 'first_cross_positive']+=1
            if E<=0:
                assert z<x;stats['floor_found']+=1;stats['max_n']=max(stats['max_n'],n);break
            y=z
        else:stats['unseen']+=1
    admissions=[]
    for x,w,width in [(7,(1,1,2),32000000),(15,f.itinerary(15,4)[0],2**9*10**12),
                      (27,f.itinerary(27,37)[0],2**60*10**16),(31,f.itinerary(31,35)[0],2**57*10**20)]:
        j,R,D,K,lanes,r=f.native_admission(x,w,0,width)
        assert f.fold_interval(*f.fold_report(r),0,width)==x
        t=f.local_transport(w,r,r[2][1],r[3][1])
        y=f.fold_interval(*f.fold_report(t),f.apply(w,0),f.apply(w,width))
        assert y==f.apply(w,x) and f.local_inverse(w,t)==r
        if j:
            prevD=1 if j==1 else list(f._cc.talisman_rows(j-1))[-1][2]
            assert 2**r[2][1]*prevD<=width
        admissions.append({'seed':x,'end':y,'row':j,'native_D':str(D),'source_modulus':str(f.fold_report(r)[1]),'target_modulus':str(f.fold_report(t)[1])})
    return {'counts':counts,'vacuum_signs':signs,'floor_scan':stats,'native_admissions':admissions,
            'rational_cycle':['19/5','31/5','49/5','19/5']}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
