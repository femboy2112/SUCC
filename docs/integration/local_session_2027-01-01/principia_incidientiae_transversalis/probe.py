#!/usr/bin/env python3
"""Native two-stage incidence, exact common-conductor and alternate-entry controls."""
from fractions import Fraction as F
from collections import defaultdict,Counter
from math import gcd,lcm,isqrt,prod
from pathlib import Path
import json,gzip,sys,bisect
sys.set_int_max_str_digits(0)
OUT=Path(__file__).resolve().parent

def force(n):
    # derive independently from rational C and D atoms; scalar checked against 4-tap
    c=-2/F(8*n-6)-1/F(8*n-4)-F(1,2)/F(8*n-2)-F(1,4)/F(8*n)
    d=4/F(8*n-7)+2/F(8*n-6)-1/F(8*n-4)-1/F(8*n-3)-F(1,2)/F(8*n-2)+F(1,4)/F(8*n)
    s=4/F(8*n-7)-2/F(8*n-4)-1/F(8*n-3)-1/F(8*n-2)
    assert c+d==s
    return s,c

def primes(n):
    sieve=bytearray(b'\x01')*(n+1);sieve[:2]=b'\x00\x00'
    for p in range(2,isqrt(n)+1):
        if sieve[p]:sieve[p*p:n+1:p]=b'\x00'*((n-p*p)//p+1)
    return [i for i,b in enumerate(sieve) if b]

def order(p):
    k=1;x=16%p
    while x!=1:x=x*16%p;k+=1
    return k

def log_bounds(p):
    def ser(x):
        z=(x-1)/(x+1);n=24
        v=2*sum(z**(2*j+1)/(2*j+1) for j in range(n))
        return v,v+2*z**(2*n+1)/((2*n+1)*(1-z*z))
    k=p.bit_length()-1;a,b=ser(F(2));c,d=ser(F(p,2**k))
    return k*a+c,k*b+d

def bank(B,L):
    ps=[]
    for p in primes(8*B-7):
        if p<4*B+1 or p%8!=1:continue
        o=order(p);lo,hi=log_bounds(p)
        if o*o*lo*lo<=p:
            assert o*o*hi*hi<=p,('uncertified order threshold',p)
            continue
        u=(p-1)//8;birth=2*u+1
        assert u+1<=B and 4*u>=2*B-1 and pow(16,u,p)==1
        ps.append((p,o,birth))
    return ps

def atlas(B):
    m=B.bit_length()-1;L=2**(9*m//20);M=1
    while M<2*2**((2*m+4)//5):M*=16
    return L,M,(M.bit_length()-1)//4

def primitive(x,y):
    g=gcd(x,y);assert g
    x//=g;y//=g
    return (x,y) if x>0 or (x==0 and y>0) else (-x,-y)

def tail_brackets(B):
    # exact outward intervals on a grid. |both forces| < 1 after this clock.
    j=0
    while 16**j<B**8:j+=1
    m=B+j+4;G=16**m;lo=[0,0];scale=G
    for k in range(1,m+1):
        scale//=16
        f=force(B+k)
        assert all(abs(x)<1 for x in f)
        for t in range(2):lo[t]+=(scale*f[t].numerator)//f[t].denominator
    # all remaining terms together <1/G, independent proven by pole bound for n>=B
    return G,m,lo,[v+m+1 for v in lo]

def lock_offset(Z,D,old,G,lo):
    # round negative old*(phase+tail_lower); no completion oracle
    n=-old*((Z%D)*G+lo*D);d=D*G
    return (2*n+d)//(2*d)

def rect_stats(B,L,M,H,K,D,phase,active,force_den,cone):
    births=[q[2] for q in active]; ps_by_birth={q[2]:q for q in active}
    ans=dict(K=K,scalar_pairs=0,rect_pairs=0,mixed_pairs=0,mixed_directions=0,mixed_lines=0,
             same_panel_pairs=0,direction_capacity_sum=0,triangle_checks=0,direction_checks=0,
             projective_checks=0,local_area_checks=0,cone_pairs=0,max_mixed_dir_multiplicity=0,decoder_checks=0,radial_capacity_sum=0,exact_mixed_vectors=0,
             max_scaled_cone_ratio=0,rank_incidences=0,holdout_witnesses=[])
    full=0;short=0
    for a0 in range(B,2*B,L):
        nrange=range(a0,a0+L);J=1
        for n in range(a0+1,a0+L): J=lcm(J,force_den[n])
        assert D%J==0
        coords={n:phase[n] for n in nrange}
        tags={n:(M*coords[n][0]//D,K*coords[n][1]//D) for n in nrange}
        groups=defaultdict(list)
        for n in nrange:groups[tags[n]].append(n)
        N={u:len(v) for u,v in groups.items()}
        full+=sum(v*v for v in N.values())
        short+=L+2*sum(tags[a]==tags[b] for a in nrange for b in range(a+1,min(a0+L,a+H+1)))
        panels={n:bisect.bisect_right(births,n) for n in nrange};pcnt=Counter(panels.values())
        dirs={};lines=set();vectors=set();mixed=Counter();mixed_capacity={};radial_capacity={}
        base=panels[a0];end=panels[a0+L-1]
        # precompute per-cut inverse lag decoder on the declared short range only.
        lagmap={p:{pow(16,l,p):l for l in range(1,L)} for p,o,birth in active if a0<birth<a0+L}
        for p,lmap in lagmap.items():assert len(lmap)==L-1
        for a in nrange:
            sa,ca=coords[a]
            for b in range(a+H+1,a0+L):
                sb,cb=coords[b]
                if tags[a][0]==tags[b][0]:ans['scalar_pairs']+=1
                if cone:
                    assert sb>sa and cb<ca and B*(sb-sa)<=32*(ca-cb)
                    ans['cone_pairs']+=1
                    ans['max_scaled_cone_ratio']=max(ans['max_scaled_cone_ratio'],(10**6*B*(sb-sa))//(ca-cb))
                if tags[a]!=tags[b]:continue
                ans['rect_pairs']+=1
                x,y=sb-sa,cb-ca
                assert abs(x)*M<D and abs(y)*K<D
                l=b-a;i,j=panels[a],panels[b]
                # active bank guarantees every distinct-time chord nonzero
                if not active and (x,y)==(0,0):continue
                key=primitive(x,y)
                signature=(i,j,l if i!=j else None)
                if key in dirs:assert dirs[key]==signature
                else:
                    # Decode from the exact primitive ray alone, never from its occurrence IDs.
                    ds,da=key;dv=ds+4*da;symbols=[];lags=[]
                    for birth in births[base:end]:
                        p,_,_=ps_by_birth[birth]
                        if da%p==0: sym=0;assert dv%p
                        elif dv%p==0: sym=2
                        else:
                            sym=1
                            lags.append(lagmap[p][4*da*pow(dv,-1,p)%p])
                        symbols.append(sym)
                    assert symbols==sorted(symbols,reverse=True)
                    ai=base+symbols.count(2);bj=ai+symbols.count(1)
                    rec=(ai,bj,lags[0] if lags else None)
                    assert all(v==lags[0] for v in lags)
                    assert rec==signature
                    dirs[key]=rec
                    ans['decoder_checks']+=1
                ans['direction_checks']+=1
                if i==j:ans['same_panel_pairs']+=1;continue
                ans['mixed_pairs']+=1
                ans['rank_incidences']+=j-i
                mixed[key]+=1
                cap=sum(panels[n]==i and panels.get(n+l)==j for n in nrange)
                # one certified ray => one lag; exact radial multiplier count, both orientations.
                limit=max(M*abs(key[0]),K*abs(key[1]))
                rad=2*((D-1)//limit)
                mixed_capacity[key]=min(cap,rad)
                radial_capacity[key]=rad
                # no two mixed chords can share the exact vector: residues recover both endpoints.
                assert (x,y) not in vectors;vectors.add((x,y))
                # a cross-panel angular line cannot contain any third event in the cell
                line=(key,key[0]*ca-key[1]*sa)
                assert line not in lines;lines.add(line)
                for birth in births[i:j]:
                    p,o,_=ps_by_birth[birth]
                    dv=(x+4*y)%p;da=y%p
                    assert dv and da and (4*da-pow(16,l,p)*dv)%p==0
                    ans['projective_checks']+=1
                if len(ans['holdout_witnesses'])<3:
                    ans['holdout_witnesses'].append([a,b,l,births[i:j],i,j])
        assert all(v<=mixed_capacity[k] for k,v in mixed.items())
        ans['mixed_directions']+=len(mixed);ans['mixed_lines']+=len(lines);ans['exact_mixed_vectors']+=len(vectors);ans['radial_capacity_sum']+=sum(radial_capacity.values())
        ans['direction_capacity_sum']+=sum(mixed_capacity.values())
        ans['max_mixed_dir_multiplicity']=max(ans['max_mixed_dir_multiplicity'],max(mixed.values(),default=0))
        # Explicit mixed triangles, up to one triple for each rectangle and each cut.
        for v in groups.values():
            if len(v)<3:continue
            for birth in births[bisect.bisect_right(births,v[0]):bisect.bisect_right(births,v[-1])]:
                p,o,_=ps_by_birth[birth]
                pre=[n for n in v if n<birth];post=[n for n in v if n>=birth]
                if not pre or not post:continue
                tri=pre[:2]+post[:1] if len(pre)>=2 else pre[:1]+post[:2]
                if len(tri)!=3:continue
                a,b,c=tri;xa,ya=coords[a];xb,yb=coords[b];xc,yc=coords[c]
                det=(xb-xa)*(yc-ya)-(xc-xa)*(yb-ya)
                assert det%p!=0 and det%(D//J)==0
                assert abs(det)*M*K<=D*D # two-dimensional box double-area bound
                ans['triangle_checks']+=1;ans['local_area_checks']+=1
        # The asserted area floor also implies a quantitative cap when a mixed group is noncollinear.
        for v in groups.values():
            if len(v)>=3 and panels[v[0]]!=panels[v[-1]]:
                assert (len(v)-2)*M*K<=2*D*J
    assert full==short+2*ans['rect_pairs']
    assert ans['mixed_pairs']<=ans['direction_capacity_sum']
    ans.update(full_ordered=full,short_ordered=short,
               F=str(F(2*M*ans['scalar_pairs'],B*L)),
               Frect=str(F(2*M*K*ans['rect_pairs'],B*L)),
               Grect=str(F(M*K*full,B*L)),
               debt=str(F(M*K*short,B*L)))
    return ans

def epoch(B,tape):
    L,M,H=atlas(B);K=4 # fixed diagnostic; not asymptotic calibration
    fs=[(F(0),F(0))]+[force(n) for n in range(1,2*B)]
    ds=da=1;entry_ds=entry_da=None
    fden=[1]*len(fs)
    for n,(s,a) in enumerate(fs):
        ds=lcm(ds,s.denominator);da=lcm(da,a.denominator);fden[n]=lcm(s.denominator,a.denominator)
        if n==B:entry_ds,entry_da=ds,da
    D=lcm(ds,da)
    bank_all=bank(B,L);active=[q for q in bank_all if q[1]>=L]
    P=prod(p for p,o,t in bank_all)
    assert P>1
    for p,o,t in bank_all:assert D%p==0 and D%(p*p)!=0
    old=prod(p for p in primes(4*B-1) if p>=11)
    assert entry_ds%old==0 and entry_da%old==0 and gcd(old,P)==1
    assert D%old==0
    forceI=[(int(D*s),int(D*a)) for s,a in fs]
    # unwrapped zero-origin from the beginning, one common historical grid
    S=A=0;z0={}
    for n in range(1,2*B):
        s,a=forceI[n];S=16*S+s;A=16*A+a
        if n>=B:z0[n]=(S,A)
    G,m,lo,hi=tail_brackets(B)
    os=lock_offset(z0[B][0],D,old,G,lo[0]);oa=lock_offset(z0[B][1],D,old,G,lo[1])
    off=(D//old*os,D//old*oa)
    error=16**(B-1)*(F(1,2*old)+F(m+2,G))
    assert error<F(1,10*(16*B+10)**3)
    z1={}
    for n in range(B,2*B):
        v=z0[n];z1[n]=(v[0]+16**(n-B)*off[0],v[1]+16**(n-B)*off[1])
    assert off[0]%P==off[1]%P==0 and off!=(0,0)
    phase0={n:tuple(x%D for x in z) for n,z in z0.items()}
    phase1={n:tuple(x%D for x in z) for n,z in z1.items()}
    # independently validate residues directly against primary-label formula (both histories)
    residue_checks=0
    for p,o,birth in bank_all:
        u=(p-1)//8;inv=pow(D//p,-1,p)
        for n in range(B,2*B):
            S,A=z0[n];s,a=z1[n]
            rs=4*pow(16,n-u-1,p)%p
            ra=0 if n<birth else -pow(4,-1,p)*rs%p
            rv=rs if n<birth else 0
            assert (S*inv%p,A*inv%p,(S+4*A)*inv%p)==(rs,ra,rv)
            assert (s%p,a%p)==(S%p,A%p)
            residue_checks+=1
    # signed bank carry and raw scalar/D/C floor carries; integral bank coordinates no reset.
    shocks={t:-D//p for p,o,t in bank_all}
    def xyz(z):return z[0],z[1],z[0]+4*z[1]
    def words(z):
        S,A=z;qc=M*A//D;qd=M*(S-A)//D;qs=M*S//D;eps=qs-qc-qd
        assert eps in (0,1)
        return qs,qc,qd,eps
    min_kappa=0;max_kappa=0;neg=0;start_b=[x%P for x in xyz(z0[B])]
    for n in range(B+1,2*B):
        fs_,fa=forceI[n];g=shocks.get(n,0);gs=(0,g,4*g);f=(fs_,fa,fs_+4*fa)
        assert all((x-y)%P==0 for x,y in zip(f,gs))
        kappas=None;impl=[]
        for Z in [z0,z1]:
            before=xyz(Z[n-1]);after=xyz(Z[n]);ks=[]
            for x,y,g_,f_ in zip(before,after,gs,f):
                q,b=divmod(x,P);qn,bn=divmod(y,P)
                k,b2=divmod(16*b+g_,P)
                assert y==16*x+f_ and bn==b2 and qn==16*q+(f_-g_)//P+k
                ks.append(k)
            if kappas is None:kappas=ks
            else:assert ks==kappas # full bank low rail identical in wrong entry
            w=words(Z[n-1]);v=words(Z[n]);di=[v[i]-16*w[i] for i in range(3)]
            assert di[0]==di[1]+di[2]+v[3]-16*w[3]
            impl.append([*di,v[3]])
        neg+=sum(k<0 for k in kappas);min_kappa=min(min_kappa,*kappas);max_kappa=max(max_kappa,*kappas)
        tape.append([B,n,*kappas,*impl[0],*impl[1]])
    assert all(M*s//D==M-1 and M*a//D==0 for s,a in phase1.values())
    # actual and held-out locked histories: full rectangular return directions in the same cells
    a=rect_stats(B,L,M,H,K,D,phase0,active,fden,False)
    b=rect_stats(B,L,M,H,K,D,phase1,active,fden,True)
    assert b['scalar_pairs']==b['rect_pairs']==(B//L)*(L-H-1)*(L-H)//2
    # Check the geometric prefix Haar contraction as well as all actual ordered tags.
    haar={}
    for model,phase in [('actual',phase0),('lock',phase1)]:
        gs=[];es=[];Fv=[]
        for k in (1,2,4,8):
            full=short=0
            for s0 in range(B,2*B,L):
                tags=[(M*phase[n][0]//D,k*phase[n][1]//D) for n in range(s0,s0+L)]
                N=Counter(tags);full+=sum(v*v for v in N.values())
                short+=L+2*sum(tags[i]==tags[j] for i in range(L) for j in range(i+1,min(L,i+H+1)))
            gs.append(F(M*k*full,B*L));es.append(F(M*k*short,B*L));Fv.append(gs[-1]-es[-1])
        assert all(gs[i]<=gs[i+1] for i in range(3))
        assert all(Fv[0]<=Fv[i]+es[i]-es[0] for i in range(4))
        haar[model]=[dict(K=k,G=str(g),E=str(e),F=str(v)) for k,g,e,v in zip((1,2,4,8),gs,es,Fv)]
    receipt=dict(B=B,L=L,M=M,H=H,K=K,D=str(D),P=str(P),old=str(old),
        entry_ds=str(entry_ds),entry_da=str(entry_da),old_bits=old.bit_length(),D_bits=D.bit_length(),
        tail_grid=str(G),tail_terms=m,tail_lo=list(map(str,lo)),tail_hi=list(map(str,hi)),
        offset_numerators=[str(os),str(oa)],error_bound=str(error),
        bank=bank_all,active_count=len(active),prescribed_bank_count=sum(p<=5*B for p,o,t in bank_all),
        residue_checks=residue_checks,min_kappa=min_kappa,max_kappa=max_kappa,negative_kappas=neg,
        start_bank=list(map(str,start_b)),
        checkpoints={model:{str(n):list(map(str,Z[n])) for n in (B,2*B-1)} for model,Z in [('actual',z0),('lock',z1)]},
        actual=a,lock=b,haar=haar)
    print(B,'L,M',L,M,'actual',a['scalar_pairs'],a['rect_pairs'],a['mixed_pairs'],'lock',b['scalar_pairs'],b['rect_pairs'],b['mixed_pairs'],'dirs',b['mixed_directions'],'tri',b['triangle_checks'],'bank',len(bank_all), 'negative',neg,flush=True)
    return receipt

def main():
    epochs={};tape=[]
    for B in ((128,256,512,1024,2048,4096) if "--extended" in sys.argv else (128,256,512,1024,2048)):
        epochs[str(B)]=epoch(B,tape)
    # Exact small mutation and nonvacuous prime-stage witness p=521.
    p=521;u=(p-1)//8;b=2*u+1;rs=4*pow(16,u,p)%p
    assert rs==4 and (-pow(4,-1,p)*rs)%p==520
    # if reflected birth erased, V remains scalar unit instead of cancellation
    assert (rs+4*0)%p!=0
    # two mixed chord slopes differing at lag by one must separate mod p
    assert pow(16,2,p)!=pow(16,3,p)
    out=dict(epochs=epochs,carry_rows=len(tape),mutation={'p':p,'birth':b,'erased_reflection_rejected':True,'lag_change_detected':True})
    (OUT/'receipt.json').write_text(json.dumps(out,indent=1))
    with gzip.open(OUT/'carry_tape.json.gz','wt') as f:
        json.dump(dict(columns=['B','n','kappa_S','kappa_A','kappa_V','actual_S_impulse','actual_C_impulse','actual_D_impulse','actual_seam','lock_S_impulse','lock_C_impulse','lock_D_impulse','lock_seam'],rows=tape),f,separators=(',',':'))
if __name__=='__main__':main()
