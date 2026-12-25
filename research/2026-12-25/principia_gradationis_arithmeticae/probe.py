"""Exact common-mark rechart, prime-power lift, and legal Collatz certificates.
All arithmetic integer or rational; no digits of pi, no synthetic phase as source.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, prod, lcm
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import gzip, hashlib, json

ROOT=Path(__file__).resolve().parent
spec=spec_from_file_location("gax_rc",ROOT.parent/"principia_resonantiae_continuationis/probe.py")
RC=module_from_spec(spec);spec.loader.exec_module(RC)
CC=RC.CC; B=16; LANES=RC.LANES; LANE=dict(LANES)
factor=lru_cache(None)(RC.factor)
mod_rat=RC.mod_rat


def vp(n,p):
    if not n:raise ValueError("zero has unbounded valuation")
    n=abs(n);v=0
    while n%p==0:n//=p;v+=1
    return v


def vq(x,p):
    x=F(x)
    return vp(x.numerator,p)-vp(x.denominator,p)


def chi4(n):
    if n%2==0:raise ValueError("odd domain")
    return 1 if n%4==1 else -1


def deg(n):return (1-chi4(n))//2


def legendre(a,p):
    a%=p
    if a==0:return 0
    x=pow(a,(p-1)//2,p)
    assert x in (1,p-1)
    return 1 if x==1 else -1


def gauss(a,p):
    if a%p==0:return 0
    return (-1)**sum((a*i)%p>p//2 for i in range(1,(p+1)//2))


def jacobi(a,n):
    if n<1 or n%2==0:raise ValueError("positive odd denominator")
    return prod(legendre(a,p)**e for p,e in factor(n).items())


def unit_character(a,p,e):
    P=p**e
    if gcd(a,P)!=1:return 0
    x=pow(a,(p-1)*p**(e-1)//2,P)
    assert x in (1,P-1)
    return 1 if x==1 else -1


def order(a,Q):
    if gcd(a,Q)!=1:raise ValueError("nonunit")
    v=a%Q;n=1
    while v!=1:v=v*a%Q;n+=1
    return n


def rotor_receipt():
    rows=[]
    for p in (3,5,7,11,13,17,19,23,29,31,41,47,73,97,1093):
        L=order(16,p); w=vp(16**L-1,p)
        # Lifting for small prime depths; known non-growing prime 1093 checked via modular powers.
        for e in ((1,2,3) if p<100 else (1,2)):
            P=p**e;pred=L*p**max(0,e-w)
            assert pow(16,pred,P)==1
            assert all(pow(16,pred//r,P)!=1 for r in factor(pred))
            if P<=100000:
                actual=order(16,P);o2=order(2,P)
                assert pred==actual==o2//gcd(o2,4)
            else:o2=None
            cap=vp(p-1,2);v=vp(pred,2)
            assert v<=max(0,cap-2)
            if p%4==3:assert pred%2
            rows.append({"p":p,"height":e,"phi":(p-1)*p**(e-1),"capacity_depth":cap,"occupation_sign":chi4(P),
                         "capacity_sign":chi4(p),"ord16":pred,"ord2_direct":o2,"initial_lift_depth":w})
    return rows


def contacts(p,J):
    """Enumerate all positive valuation contacts by actual exact e, no double counting."""
    out=[];P=p;e=1
    while P<=8*J+6:
        for t in range(1,(8*J+6)//P+1):
            l=P*t%8
            if l not in LANE or t%p==0:continue
            i=(P*t-l)//8
            if 0<=i<=J:out.append((i,l,e,t))
        P*=p;e+=1
    return sorted(out)


def full_lift(p,J,*,detailed=True):
    """Compute full normalized p-adic word in independently checkable per-depth form."""
    if p<=5 or factor(p)!={p:1}:raise ValueError("p>5 prime required")
    hits=contacts(p,J)
    if not hits:return {"p":p,"J":J,"E":0,"R":0,"shadow":"0","shadow_residue":0,"direct_R":0,"contacts":[]}
    E=max(h[2] for h in hits);PE=p**E; s=legendre(2,p)
    assert s==(1 if p%8 in (1,7) else -1)
    R=direct=dropped=0;shadow=F(0);rows=[]
    for i,l,e,t in hits:
        c=LANE[l];P=p**e;S=(P-1)//(p-1)
        a=F(15,16) if i<J else F(1)
        H=s*pow(2,(p-1)//2,P)%P
        sign=s**(e*t%2)
        unit=pow(H,-S*t,P)
        wt=F(c*sign,t)*F(2)**((l-t)//2)
        reduced=mod_rat(a*wt,P)*unit%P
        term=p**(E-e)*reduced
        dterm=p**(E-e)*(mod_rat(a*F(c,t),P)*pow(16,-i,P)%P)
        assert term==dterm
        R=(R+term)%PE;direct=(direct+dterm)%PE
        dropped=(dropped+p**(E-e)*mod_rat(a*wt,P))%PE
        if e==E:shadow+=a*wt
        if detailed:
            rows.append({"i":i,"l":l,"e":e,"t":t,"a":str(a),"H_mod":H,"S":S,
                         "principal_unit":unit,"term":term,"direct_term":dterm})
    assert R==direct and R%p==mod_rat(shadow,p)
    assert shadow and (shadow>0)==(chi4(p)**E>0)
    # denominator of the normalized C_J; m is dealt with separately on raw clock.
    den_exp=E if R%p else (0 if not R else E-vp(R,p))
    return {"p":p,"J":J,"E":E,"R":R,"direct_R":direct,"shadow":str(shadow),"shadow_residue":R%p,
            "principal_unit_dropped_R":dropped,"sign":chi4(p)**E,"denom_exp_C":den_exp,
            "contacts":rows,"contact_count":len(hits)}


def direct_C(J):
    # Independent from p-selected contacts: exact literal rational prefix.
    return F(15,16)*sum((CC.g(i)*F(16)**(-i) for i in range(J)),F(0))+F(16)**(-J)*CC.g(J)


def direct_contacts(p,J):
    out=[]
    for i in range(J+1):
        for l,c in LANES:
            n=8*i+l
            if n%p==0:
                e=vp(n,p);out.append((i,l,e,n//p**e))
    return sorted(out)


def lift_receipt():
    cases=[];direct_checks=0;deep_checks=0;mut=0;zeros=0;terms=0
    for p in (7,11,13,17,19,23,29,31,41,73):
        Js={0,1,10,27,63}
        for e in (1,2,3):
            P=p**e
            for t in (1,2,3,4,5,6,7,9):
                l=P*t%8
                if l not in LANE:continue
                i=(P*t-l)//8
                # bounded representative checks, preserving endpoints
                if i<=18000:Js.update((max(0,i-1),i,i+1))
        for J in sorted(Js):
            R=full_lift(p,J)
            if R["E"]==0:
                cases.append(R);continue
            E=R["E"];terms+=R["contact_count"]
            if E>1:deep_checks+=1
            if R["shadow_residue"]==0:zeros+=1
            if R["principal_unit_dropped_R"]!=R["R"]:mut+=1
            if J<=130:
                assert contacts(p,J)==direct_contacts(p,J)
                x=direct_C(J)
                assert mod_rat(p**E*x,p**E)==R["R"]
                assert max(0,-vq(x,p))==R["denom_exp_C"]
                direct_checks+=1
            cases.append(R)
    # Large p, arbitrary-level theorem regime shown on actual high-clock cut, not full prefix.
    high=[]
    for p in (1223,1231,2003,2011):
        for e in (1,2):
            P=p**e;t=1 if P%4==1 else 2;l=P*t%8;birth=(P*t-l)//8
            k=1;j=birth+8
            while CC.cut_at(k,j)<birth:j+=1
            J=CC.cut_at(k,j);r=full_lift(p,J)
            assert r["E"]>=e and r["shadow_residue"]!=0
            r.update({"k":k,"j":j,"marked_birth":birth,"claimed_height":e})
            high.append(r)
    return {"cases":cases,"direct_rational_checks":direct_checks,"deep_cases":deep_checks,
            "nonzero_shadow_zero_reduction_cases":zeros,"principal_unit_mutation_detected":mut,
            "primary_contact_terms":terms,"high_local_samples":high}


def prime_powers_from_D(D,primes):
    out=[]
    for p in primes:
        if D%p==0:
            e=vp(D,p);P=p**e;D//=P;out.append((p,e,P))
    assert D==1
    return out


def chart_pair(x,P,Q):
    x=F(x)
    assert gcd(P,Q)==1 and x.denominator%(P*Q)==0
    r=mod_rat(P*x,P);s=mod_rat(Q*x,Q)
    u=mod_rat(P*Q*x,P);v=mod_rat(P*Q*x,Q)
    assert gcd(r,P)==gcd(s,Q)==1
    assert u==Q*r%P and v==P*s%Q
    a=jacobi(u,P)*jacobi(r,P);b=jacobi(v,Q)*jacobi(s,Q)
    assert a==jacobi(Q,P) and b==jacobi(P,Q)
    assert a*b==(-1)**(deg(P)*deg(Q))
    return {"P":P,"Q":Q,"rP":r,"rQ":s,"jointP":u,"jointQ":v,
            "directed_P":a,"directed_Q":b,"exchange":a*b}


def compose(f,g,Q):
    return f[0]*g[0]%Q,(f[0]*g[1]+f[1])%Q


def inv(f,Q):
    x=pow(f[0],-1,Q)
    return x,-x*f[1]%Q


def native_charts():
    windows=[];npairs=0;negative=0;power_pairs=0;loops=0;raw_lifts=0;raw_zero=0
    for k,j,t in ((1,37,6),(2,72,6),(3,115,6),(4,153,6)):
        n=CC.AP.Native(k,j+t);rows=[]
        primes=sorted({2}|{p for i in range(n.cut[-1]+1) for l,c in LANES for p in factor(8*i+l)})
        D=lcm(*(x.denominator for x in n.om[j:j+t+1]))
        Q=D//(2**vp(D,2)) # odd aperture, valuation-zero dyadic safe
        for i in range(j,j+t+1):
            x=n.om[i];J=n.cut[i];fs=prime_powers_from_D(x.denominator,primes)
            pairs=[]
            for (p,e,P),(q,h,S) in combinations([f for f in fs if f[0]!=2],2):
                u=chart_pair(x,P,S)
                assert u["directed_P"]==unit_character(S,p,e)**e
                assert u["directed_Q"]==unit_character(P,q,h)**h
                npairs+=1;negative+=u["exchange"]<0;power_pairs+=e>1 or h>1
                pairs.append(u)
            allp=sorted({p for z in range(J+1) for l,c in LANES for p in factor(8*z+l) if p>5})
            rl=[]
            for p in allp:
                r=full_lift(p,J,detailed=False)
                if not r["E"]:continue
                E=r["E"];P=p**E
                b=n.m*pow(16,i,P)*r["R"]%P
                assert b==mod_rat(P*x,P)
                actual=max(0,-vq(x,p)) if x else 0
                assert actual==max(0,E-vp(n.m,p)-(E if not r["R"] else min(E,vp(r["R"],p))))
                raw_lifts+=1;raw_zero+=r["shadow_residue"]==0
                rl.append({"p":p,"E":E,"R":r["R"],"raw_CRT_cleared":b,"actual_den_exp":actual,"shadow":r["shadow"]})
            row={"j":i,"J":J,"raw":str(x),"Gamma":str(n.gam[i]),"W":str(n.W[i]),"factors":fs,
                 "reciprocal_pairs":pairs,"native_primary_lifts":rl}
            if i<j+t:
                row.update({"kick":str(n.kicks[i]),"winding":n.w[i],"edge":n.edges[i]})
            if i<j+t-1 and Q>1:
                a=D*n.kicks[i];b=D*n.kicks[i+1]
                assert a.denominator==b.denominator==1
                f=(16,-int(a)%Q);g=(16,-int(b)%Q)
                comm=compose(inv(compose(f,g,Q),Q),compose(g,f,Q),Q)
                expect=(15*pow(16,-2,Q)*(int(b)-int(a)))%Q
                assert comm==(1,expect)
                row["affine_loop"]={"Q":str(Q),"a":str(a),"b":str(b),"delta":str(expect)}
                loops+=1
            rows.append(row)
        windows.append({"k":k,"j":j,"t":t,"clearing_D":str(D),"odd_Q":str(Q),"rows":rows})
    return {"windows":windows,"actual_pair_checks":npairs,"negative_exchange_pairs":negative,
            "higher_power_pairs":power_pairs,"actual_affine_loops":loops,"raw_lift_checks":raw_lifts,"raw_top_zero":raw_zero}


def double_mul(A,C,Q,L,twist):
    t,h,z=A;u,k,w=C
    return (t+pow(16,h,Q)*u)%Q,(h+k)%L,(z+w+twist*((h+k)//L))%2


def double_inv(A,Q,L,twist):
    t,h,z=A;k=(-h)%L
    u=(-pow(16,k,Q)*t)%Q
    w=(-z-twist*((h+k)//L))%2
    return u,k,w


def double_receipt():
    rows=[];count=0
    for Q in (3,5,7,11,13,17,21,35,41,49):
        L=order(16,Q)
        # all group elements (one sheet representative) for small groups,
        # bounded subset for larger groups with exact return check.
        pts=list(product(range(Q),range(L),(0,)))
        if len(pts)>240:pts=[(t,h,0) for t in (0,1,2,Q-1) for h in range(L)]
        for twist in (0,1):
            n=0;nontrivial=0
            for f,g in product(pts,repeat=2):
                u=double_mul(f,g,Q,L,twist);v=double_mul(g,f,Q,L,twist)
                W=double_mul(double_inv(u,Q,L,twist),v,Q,L,twist)
                assert W[1:]==(0,0)
                assert W[0]==((v[0]-u[0])*pow(16,-u[1],Q))%Q
                nontrivial+=W[0]!=0;n+=1
            # L-th multiplier return, even/odd lift-choice control
            z=(0,0,0);gen=(0,1%L,twist if L==1 else 0)
            for _ in range(L):z=double_mul(z,gen,Q,L,twist)
            assert z==(0,0,twist)
            gz=(gen[0],gen[1],gen[2]^1);v=(0,0,0)
            for _ in range(L):v=double_mul(v,gz,Q,L,twist)
            assert v==(0,0,twist^(L%2))
            count+=n
            rows.append({"Q":Q,"L":L,"extension":twist,"pairs":n,"nontrivial_translations":nontrivial,
                         "multiplier_return":z,"flipped_multiplier_return":v})
    return {"rows":rows,"commutators_checked":count}


def cocycle(a,b,primes):
    return prod(legendre(q,p) if (a[i]*b[j])%2 else 1
                for i,p in enumerate(primes) for j,q in enumerate(primes) if i!=j)


def overlap_sign(a,b,primes):
    da=sum(x*deg(p) for x,p in zip(a,primes));db=sum(x*deg(p) for x,p in zip(b,primes))
    return (-1)**((da*db-sum(x*y*deg(p) for x,y,p in zip(a,b,primes)))%2)


def xor(a,b):return tuple((x+y)%2 for x,y in zip(a,b))


def rank_f2(rows):
    basis={}
    for x in rows:
        while x:
            i=x.bit_length()-1
            if i in basis:x^=basis[i]
            else:basis[i]=x;break
    return len(basis)


def cocycle_receipt():
    primes=(3,5,7,11,19)
    V=list(product((0,1),repeat=len(primes)))
    K={(a,b):cocycle(a,b,primes) for a,b in product(V,repeat=2)}
    pairs=0;triples=0;correction=0
    for a,b in product(V,repeat=2):
        assert K[a,b]*K[b,a]==overlap_sign(a,b,primes)
        pairs+=1
        if sum(x*deg(p) for x,p in zip(a,primes))*sum(x*deg(p) for x,p in zip(b,primes))%2 != (1-overlap_sign(a,b,primes))//2:correction+=1
        for c in V:
            assert K[a,b]*K[xor(a,b),c]==K[b,c]*K[a,xor(b,c)]
            triples+=1
    ranks=[]
    for n in range(11):
        rows=[sum(1<<j for j in range(n) if j!=i) for i in range(n)]
        v=rank_f2(rows);assert v==2*(n//2)
        ranks.append({"odd_sector_count":n,"rank":v,"minimum_phase_dimension":2**(n//2)})
    return {"primes":primes,"pair_checks":pairs,"triple_checks":triples,"overlap_correction_pairs":correction,
            "directed_pair_table":[[p,q,legendre(q,p)] for p,q in product(primes,repeat=2) if p!=q],
            "rank_table":ranks}


def reciprocity_receipt():
    ps=[p for p in range(3,120,2) if factor(p)=={p:1}]
    rows=[];euler=0
    for p,q in product(ps,repeat=2):
        if p==q:continue
        a=legendre(q,p);b=legendre(p,q)
        assert a==gauss(q,p) and b==gauss(p,q)
        assert a*b==chi4(p)**deg(q)
        for e in (1,2,3):
            assert unit_character(q,p,e)==a
            euler+=1
        rows.append([p,q,a,b])
    return {"prime_pair_checks":len(rows),"half_totient_checks":euler,"rows":rows}


def T(n):
    if n<1 or n%2==0:raise ValueError("positive odd Collatz domain")
    a=vp(3*n+1,2);return (3*n+1)>>a,a


def collatz_word_residue(word):
    n=1;A=0;r=0
    for a in word:
        if a<1:raise ValueError("positive exponent")
        x=n
        for _ in range(r):x=T(x)[0]
        t=((2**a-(3*x+1))//2)*pow(3**(r+1),-1,2**a)%2**a
        n+=2**(A+1)*t;A+=a;r+=1
    return n,2**(A+1)


def collatz_receipt():
    rows=[];overlap=0
    for n in range(1,16000,2):
        x,a=T(n);b=vp(n,3);u=n//3**b
        e=jacobi(3,u)*jacobi(u,3)
        assert chi4(n)==(-1)**b*e
        assert (a==1)==(chi4(n)==-1)
        assert (x>n)==(chi4(n)==-1) and (x<n)==(n>1 and chi4(n)==1)
        assert x%3==pow(2,-a,3)
        overlap+=b>0
        nu=None
        if n>1:
            nu=vp(n-1,2);v=(n-1)>>nu
            if nu==1:assert a==1 and vp(x-1,2)==vp(3*v+1,2)
            elif nu==2:assert a==2+T(v)[1] and x==T(v)[0]
            else:assert a==2 and vp(x-1,2)==nu-2 and x==1+3*2**(nu-2)*v
        rows.append([n,x,a,b,e,nu])
    powers=[]
    for p in (3,5,7,11,13,17,19,23,29,31,41,73):
        for e in range(1,15):
            n=p**e;nu=vp(n-1,2)
            formula=vp(p-1,2) if e%2 else vp(p-1,2)+vp(p+1,2)+vp(e,2)-1
            assert nu==formula
            x,a=T(n);assert (a==1)==(chi4(p)**e<0)
            r=(nu-1)//2;y=n
            for _ in range(r):
                y,b=T(y);assert b==2
            assert y==1+3**r*2**(nu-2*r)*((n-1)>>nu)
            powers.append([p,e,nu,a,r,str(y)])
    runs=[]
    for r,Q in product((1,2,7,17,33,64,127),(1,15,105,1001)):
        n=2**(r+1)*Q-1;x=n;seq=[str(n)]
        for i in range(r):
            y,a=T(x);assert a==1 and y>x and y%Q==(-1)%Q
            x=y;seq.append(str(x))
        assert chi4(x)==1 and x==2*3**r*Q-1
        runs.append({"r":r,"Q":Q,"n":str(n),"states":seq})
    words=[];word_checks=0
    for word in product((1,2,3),repeat=5):
        n,M=collatz_word_residue(word)
        for Q in (7,15,77):
            for residue in (0,1,Q-1):
                t=(residue-n)*pow(M,-1,Q)%Q
                x=n+M*t;assert x%Q==residue
                q=x
                for a in word:
                    q,b=T(q);assert a==b
                word_checks+=1
        words.append({"word":word,"residue":n,"modulus":M})
    slopes=[]
    for seed,p,e in product((7,19,27,45,63,97,871),(5,7,11,17,19,41),(1,2,3)):
        P=p**e;n=seed;A=0;slope=1;shift=0
        for r in range(1,17):
            v,a=T(n);A+=a
            mult=3*pow(2,-a,P)%P;offs=pow(2,-a,P)
            slope=mult*slope%P;shift=(mult*shift+offs)%P
            assert (slope*seed+shift)%P==v%P
            assert slope==pow(3,r,P)*pow(2,-A,P)%P
            expected=(chi4(p)*legendre(p,3))**r*legendre(2,p)**A
            assert unit_character(slope,p,e)==expected
            assert unit_character(mult,p,e)==chi4(p)*legendre(p,3)*legendre(2,p)**a
            n=v
        slopes.append({"seed":seed,"p":p,"e":e,"r":16,"A":A,"slope":slope,"shift":shift})
    return {"odd_rows":rows,"overlap_3_count":overlap,"prime_power_rows":powers,"rising_runs":runs,
            "valuation_words":words,"word_crt_checks":word_checks,"slope_cases":slopes,"slope_step_checks":16*len(slopes)}


def main():
    rot=rotor_receipt();li=lift_receipt();charts=native_charts();d=double_receipt()
    c=cocycle_receipt();r=reciprocity_receipt();col=collatz_receipt()
    receipt={"rotors":rot,"lifts":li,"actual_charts":charts,"double_covers":d,"cocycle":c,"reciprocity":r,"collatz":col,
             "source_lanes":LANES,"scope":"Exact finite common-mark evidence; full proofs use stated arithmetic domains. No flagship or physical result."}
    data=json.dumps(receipt,sort_keys=True,separators=(",",":")).encode()
    blob=gzip.compress(data,mtime=0)
    # Bounded binary Git blobs; concatenate in manifest order to recover the exact gzip.
    parts=[]
    for i in range(0,len(blob),480000):
        part=blob[i:i+480000];name=f"receipt.json.gz.part{i//480000:02d}"
        (ROOT/name).write_bytes(part)
        parts.append({"file":name,"bytes":len(part),"sha256":hashlib.sha256(part).hexdigest()})
    manifest={"format":"concatenate in listed order, then gunzip","gzip_bytes":len(blob),
              "gzip_sha256":hashlib.sha256(blob).hexdigest(),"parts":parts}
    (ROOT/"RECEIPT_MANIFEST.json").write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\n")
    for old in ROOT.glob("receipt.json.gz.part*"):
        if old.name not in {x["file"] for x in parts}:old.unlink()
    result={"receipt_sha256":hashlib.sha256(blob).hexdigest(),"rotor_rows":len(rot),
            "primary_cut_cases":len(li["cases"]),"deep_primary_cases":li["deep_cases"],
            "primary_contact_terms":li["primary_contact_terms"],"direct_rational_checks":li["direct_rational_checks"],
            "zero_reduction_cases":li["nonzero_shadow_zero_reduction_cases"],
            "principal_unit_mutation_detected":li["principal_unit_mutation_detected"],
            "high_local_samples":[{k:x[k] for k in ("k","j","J","p","E","shadow","shadow_residue","contact_count")} for x in li["high_local_samples"]],
            "native_raw_rows":sum(len(w["rows"]) for w in charts["windows"]),
            **{k:v for k,v in charts.items() if k!="windows"},
            "double_cover_commutators":d["commutators_checked"],"cocycle_pairs":c["pair_checks"],
            "cocycle_triples":c["triple_checks"],"overlap_correction_pairs":c["overlap_correction_pairs"],
            "reciprocity_pair_checks":r["prime_pair_checks"],"half_totient_checks":r["half_totient_checks"],
            "collatz_odd_rows":len(col["odd_rows"]),"collatz_prime_power_rows":len(col["prime_power_rows"]),
            "collatz_rising_runs":len(col["rising_runs"]),"collatz_word_crt_checks":col["word_crt_checks"],
            "collatz_slope_step_checks":col["slope_step_checks"],"collatz_overlap_3_rows":col["overlap_3_count"]}
    (ROOT/"RESULTS.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__=="__main__":main()
