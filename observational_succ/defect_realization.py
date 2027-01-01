"""RD: actual BBP pair echoes, virtual pole gauge and selected class rigidity.

Local source windows have absolute force clocks, no fresh orbit. All
selected phase gaps use original-zero historical numerator and winding.
Exact conductor price is not a real near-collision lower bound.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from math import gcd,lcm,prod,comb
from collections import Counter

from observational_succ.duck_bbp import forcing,tail_interval
from observational_succ.talisman_overlap import signed_taps
from observational_succ.talisman_tensor import gamma_one,gamma_inverse
from observational_succ.talisman_existential import convolution,fold
from observational_succ.spectral_closure import window,native_exponents,evaluated_rail
from observational_succ.talisman_transcendence import conductor_tower
from observational_succ.talisman_chronological import verify_tower,completed_intervals
from observational_succ.talisman_origin_rigidity import raw_word,quotient_step,floor_bracket
from observational_succ.talisman_riemann_zappa import horizon_atlas,first_split,shell_weight

def nat(x,a=0):
    if type(x) is not int or x<a:raise ValueError("integer clock domain")
    return x

def distance(x):
    x=F(x)%1
    return min(x,1-x)

def virtual_pole(n):
    """Actual paired poles; only the residue constraint is dependent."""
    nat(n,1);t=signed_taps(n);r=forcing(n);a,b,c,d=t
    V=F(-(3*n-1),(2*n-1)*(4*n-1))
    assert b+d==V and V.denominator%2==1
    gauge=(b+F(1,2),d+F(1,2))
    assert all(z.denominator%2 for z in gauge)
    assert b.denominator%4==2 and d.denominator%4==2
    assert a+c+V==r
    pairs=(F(6,(8*n-7)*(8*n-4)),F(4,(8*n-7)*(8*n-3)),
           F(5,(8*n-7)*(8*n-2)))
    assert sum(pairs,F(0))==r and sum((4,-2,-1,-1))==0
    # P(x)=(1-x)Q(x), 4<=Q<=15. Integral difference bounds.
    inc=r-forcing(n+1)
    lower=F(240,(8*n+4)*(8*n+5)*(8*n+6))
    upper=F(240,(8*n-7)*(8*n-6)*(8*n-5))
    assert lower<=inc<=upper
    return dict(clock=n,taps=t,force=r,paired=V,half_gauge=gauge,relative=pairs,
                force_drop=inc,drop_lower=lower,drop_upper=upper)

@lru_cache(maxsize=512)
def virtual_word(start,H):
    """Gamma displacement from original state start, all four lanes retained."""
    nat(start);nat(H,1)
    rows=tuple(virtual_pole(n) for n in range(start+1,start+H+1))
    forces=tuple(z["force"] for z in rows)
    lanes=tuple(gamma_one(tuple(z["taps"][i] for z in rows)) for i in range(4))
    merged=gamma_one(tuple(z["paired"] for z in rows))
    G=gamma_one(forces);assert gamma_inverse(G)==forces
    assert all(gamma_inverse(v)==tuple(z["taps"][i] for z in rows) for i,v in enumerate(lanes))
    assert gamma_inverse(merged)==tuple(z["paired"] for z in rows)
    assert all(sum((v[j] for v in lanes),F(0))==G[j] for j in range(H))
    assert all(lanes[1][j]+lanes[3][j]==merged[j] for j in range(H))
    assert all(v.denominator%4==2 for i in (1,3) for v in lanes[i])
    assert all(v.denominator%2 for v in merged)
    gauges=tuple(tuple(v+F(1,2) for v in lanes[i]) for i in (1,3))
    assert all(v.denominator%2 for g in gauges for v in g)
    assert all(gauges[0][j]+gauges[1][j]-1==merged[j] for j in range(H))
    # Every original tap's ordered convolution, not just the folded result.
    journals=[];terms=[]
    for i,z in enumerate(rows):
        for lane,t in enumerate(z["taps"]):
            rail,journal=convolution(((H-1-i,1),),((0,t),))
            terms.extend(rail);journals.append((z["clock"],lane,rail,journal))
    folded=fold(terms)
    assert sum((16**int(a)*v for a,v in folded),F(0))==G[-1]
    return dict(start=start,H=H,rows=rows,lanes=lanes,paired=merged,gauge= gauges,
                gamma=G,forces=forces,folded=folded,journals=tuple(journals))

def horizon(B,mode=1):
    """Critical H: B^2 <= mode*16^H <=16*B^2, positive H."""
    nat(B,2);nat(mode,1)
    if mode>B*B:raise ValueError("mode outside critical scale")
    H=1
    while mode*16**H<B*B:H+=1
    assert H<=B
    return H

def critical_bounds(B,C,mode):
    nat(C,2);H=horizon(B,mode)
    # For states n in [B, C B], force clocks n+j <= (C+1)B.
    # h*(16^H-1)/15 times lower moment bound, then upper.
    lower=F(15,(8*(C+1)+6)**3*B)
    upper=F(1,2*B)
    return dict(B=B,C=C,mode=mode,H=H,step_lower=lower,step_upper=upper,
                range_bound=F(1,4))

def gamma_value(n,H):
    return gamma_one(tuple(forcing(i) for i in range(n+1,n+H+1)))[-1]

def echo(n,m,H):
    return gamma_value(m,H)-gamma_value(n,H)

def pair_echo(B,C,mode,n,m,epsilon=F(1,16),target=F(0)):
    """Exact real phasor corridor; no floating point comparison."""
    Q=critical_bounds(B,C,mode);nat(n,B);nat(m,B)
    if max(n,m)>C*B:raise ValueError("outside comparable shell")
    H=Q["H"];E=echo(n,m,H);a=mode*E
    d=abs(m-n)
    assert abs(a)<Q["range_bound"]
    assert Q["step_lower"]*d<=abs(a)<=Q["step_upper"]*d
    assert (a<0)==(m>n) and (a>0)==(m<n)
    epsilon=F(epsilon);target=F(target)%1
    if not 0<=epsilon<=F(1,2):raise ValueError("circular radius")
    # The nonwrapping range lies in (-1/4,1/4); at most two arc pieces.
    bound=2*(1+int(2*epsilon/Q["step_lower"]))
    return dict(bounds=Q,n=n,m=m,echo=E,mode_echo=a,epsilon=epsilon,target=target,
                close=distance(a-target)<=epsilon,partner_upper=bound,
                sign=(0 if not a else -1 if a<0 else 1))

def target_census(B,C,mode,n,partners,epsilon,targets):
    """Predetermined per-start target bank: no partner-specific target."""
    partners=tuple(partners);targets=tuple(map(F,targets))
    if len(set(partners))!=len(partners) or not targets:raise ValueError("marked domain")
    rows=[]
    for m in partners:
        E=pair_echo(B,C,mode,n,m,epsilon,targets[0])
        hits=tuple(i for i,a in enumerate(targets) if distance(E["mode_echo"]-a)<=epsilon)
        rows.append((m,E["mode_echo"],hits))
    count=sum(bool(hits) for m,x,hits in rows)
    bound=len(targets)*pair_echo(B,C,mode,n,n,epsilon)["partner_upper"]
    assert count<=bound
    return dict(rows=tuple(rows),targets=targets,epsilon=F(epsilon),count=count,upper=bound)

def overlap_certificate(A,B):
    """Actual same-span windows, one witness prime per first marked pole."""
    if A.length!=B.length or A.cap!=B.cap:raise ValueError("aligned source windows")
    if A!=window(A.start,A.length,A.cap,A.threshold) or B!=window(B.start,B.length,B.cap,B.threshold):
        raise ValueError("changed marked source")
    E=B.gamma[-1]-A.gamma[-1]
    exclusive=[];reused=[];unwitnessed=[];P=1
    for z in A.poles:
        if z.witness is None:
            unwitnessed.append((z.clock,z.lane));continue
        p,e,res=z.witness;power=p**e
        hits=tuple((w.clock,w.lane,w.denominator) for w in B.poles if w.denominator%p==0)
        if hits:reused.append(dict(clock=z.clock,lane=z.lane,p=p,e=e,hits=hits))
        else:
            assert E.denominator%power==0 and E.denominator%(p*power)!=0
            P*=power
            exclusive.append(dict(clock=z.clock,lane=z.lane,p=p,e=e,power=power))
    assert E.denominator%P==0
    assert len(exclusive)+len(reused)+len(unwitnessed)==len(A.poles)
    return dict(echo=E,exclusive=tuple(exclusive),reused=tuple(reused),
                unwitnessed=tuple(unwitnessed),conductor=P,
                complete=A.complete)

def crt_partner_bound(A,B,C):
    """Count all comparable-shell partners reusing >=k witness primes.

    No random sampling; count choices of k marks and second pole residues.
    """
    nat(B,2);nat(C,2);w=sum(p.witness is not None for p in A.poles)
    y=A.threshold+1;k=1
    while y**k<=(C-1)*B:k+=1
    upper=0 if k>w else comb(w,k)*(4*A.length)**k
    return dict(witnesses=w,k=k,threshold=A.threshold,upper=upper,
                modulus_floor=y**k,span=(C-1)*B)

def overlap_census(A,B,C,partners):
    """Retain all partner rows incl. high-overlap witnesses; finite probe."""
    bound=crt_partner_bound(A,B,C);partners=tuple(partners)
    if len(set(partners))!=len(partners) or any(not B<=m<=C*B for m in partners):
        raise ValueError("marked comparable partners")
    rows=[]
    for m in partners:
        W=window(m+1,A.length,A.cap,A.threshold)
        Q=overlap_certificate(A,W)
        rows.append(dict(partner=m,window=W,comparison=Q,heavy=len(Q["reused"])>=bound["k"]))
    heavy=sum(z["heavy"] for z in rows);assert heavy<=bound["upper"]
    return dict(anchor=A,bound=bound,rows=tuple(rows),heavy=heavy)

def selected_gap(T,n,m,H,M,mode=1,threshold=0):
    """Actual original-zero phase pair, rejecting mutated historical prefixes."""
    verify_tower(T)
    return _selected_gap(T,n,m,H,M,mode,threshold)

def _selected_gap(T,n,m,H,M,mode=1,threshold=0):
    """Private specialization for a tower already authenticated by actual_atlas."""
    nat(n);nat(m);nat(H,1);nat(M,1);nat(mode,1)
    if max(n,m)+H>=len(T):raise ValueError("unpaid marked descendant")
    A=window(n+1,H,H,threshold);B=window(m+1,H,H,threshold)
    Q=overlap_certificate(A,B);E=Q["echo"]
    raw=tuple(F(T[i].scaled,T[i].D) for i in (n,m,n+H,m+H))
    phases=tuple(x%1 for x in raw);windings=tuple(x//1 for x in raw)
    assert raw[2]-16**H*raw[0]==A.gamma[-1]
    assert raw[3]-16**H*raw[1]==B.gamma[-1]
    d0=phases[1]-phases[0];dH=phases[3]-phases[2]
    k=16**H*(windings[1]-windings[0])-(windings[3]-windings[2])
    assert dH-16**H*d0==E+k
    L=lcm(d0.denominator,dH.denominator)
    P=Q["conductor"];assert L%P==0
    mode_L=lcm((mode*d0).denominator,(mode*dH).denominator)
    mode_P=P//gcd(P,mode);assert mode_L%mode_P==0
    words=tuple(floor(x*M) for x in phases)
    # Source-sensitive phased difference, as exact rational exponent.
    return dict(n=n,m=m,H=H,mode=mode,words=words,raw=raw,phases=phases,
                windings=windings,gaps=(d0,dH),integer_carry=k,echo=E,
                mode_echo=(mode*E)%1,overlap=Q,gap_lcm=L,mode_lcm=mode_L,
                mode_conductor=mode_P,
                raw_pair_collision=words[0]==words[1],
                descendant_collision=words[2]==words[3])

def floor(x):return x//1

def ramanujan2(delta,j):
    nat(j,1);q=2**j
    return q//2 if delta%q==0 else -q//2 if delta%(q//2)==0 else 0

def shell_partition(labels,rows,M):
    """Marked exact cyclotomic / signed Zappa current kept per class."""
    depth=(M-1).bit_length()
    if 2**depth!=M:raise ValueError("dyadic word chart")
    if any(type(x) is not int or not 0<=x<M for x in labels):raise ValueError("word labels")
    hist=Counter();net=Counter();variation=Counter();seen=set()
    for i,j,c in rows:
        if not 0<=i<j<len(labels) or (i,j) in seen:raise ValueError("distinct ordered forward pairs")
        seen.add((i,j));d=(labels[j]-labels[i])%M;cut=first_split(labels[i],labels[j],depth)
        hist[c,j-i,d]+=1
        for k in range(1,depth+1):
            z=ramanujan2(d,k);assert z==shell_weight(cut,k,depth)
            net[c,k]+=z;variation[c,k]+=abs(z)
    classes=sorted({c for c,lag,d in hist})
    return dict(hist=tuple(sorted(hist.items())),classes=tuple(classes),
                net={c:tuple(net[c,k] for k in range(1,depth+1)) for c in classes},
                variation={c:tuple(variation[c,k] for k in range(1,depth+1)) for c in classes},
                pair_count=len(seen))

def tail_echo_check(n,m,H,depth):
    """Completion cancels both authentic raw echoes with certified endpoints."""
    nat(depth)
    def lane(t):
        left=tail_interval(t,H+depth);right=tail_interval(t+H,depth);G=gamma_value(t,H)
        assert tuple(16**H*x-G for x in left)==right
        return left,right,G
    A,B=lane(n),lane(m)
    E=B[2]-A[2]
    # Differences of two interval endpoints with correct outward orientation.
    left=(B[0][0]-A[0][1],B[0][1]-A[0][0])
    right=(B[1][0]-A[1][1],B[1][1]-A[1][0])
    assert tuple(16**H*x-E for x in left)==right
    return dict(n=n,m=m,H=H,depth=depth,first=A,second=B,echo=E,
                relative_left=left,relative_right=right)

def actual_atlas(B,N,M,mode=1,threshold=0,D=4):
    """Finite original-zero selected census; retain both raw / completed shell classes."""
    nat(B,2);nat(N,2);nat(D);nat(M,16)
    # native RZ prefers radix-16 word aperture
    q=M
    while q>1 and q%16==0:q//=16
    if q!=1:raise ValueError("radix-16 aperture")
    C=1+(B+N-1)//B;H=horizon(B,mode)
    T=conductor_tower(B+N-1+H);verify_tower(T)
    W=tuple(raw_word(t.n,t.D,t.scaled,M) for t in T[B:])
    carries=tuple(quotient_step(a,b,t.force) for a,b,t in zip(W,W[1:],T[B+1:]))
    iv,tail=completed_intervals(T,B,N+H)
    completed=tuple(floor_bracket(v,M) for v in iv)
    raw=tuple(w.residue for w in W[:N])
    rows=[];marks=[];counts=Counter()
    for i in range(N):
        for j in range(i+1,N):
            P=_selected_gap(T,B+i,B+j,H,M,mode,threshold)
            ec=pair_echo(B,C,mode,B+i,B+j,F(1,M))
            assert ec["echo"]==P["echo"]
            cheap=P["mode_lcm"]<=B**D
            cls="echo" if ec["close"] else "cheap" if cheap else "residual"
            marks.append((i,j,cls));counts[cls]+=1
            if P["raw_pair_collision"]:counts["selected_"+cls]+=1
            rows.append(dict(pair=P,echo_certificate=ec,cheap=cheap,classification=cls))
    parts=shell_partition(raw,marks,M);native=horizon_atlas(raw,N,M,0,start=B)
    scale=F(2,N*N)
    assert tuple(scale*sum(v[k] for v in parts["net"].values()) for k in range(native.depth))==native.signed
    assert tuple(scale*sum(v[k] for v in parts["variation"].values()) for k in range(native.depth))==native.variation
    real=None
    if all(x is not None for x in completed):
        labels=tuple(x%M for x in completed[:N])
        real_parts=shell_partition(labels,marks,M);real_native=horizon_atlas(labels,N,M,0,start=B)
        assert tuple(scale*sum(v[k] for v in real_parts["net"].values()) for k in range(real_native.depth))==real_native.signed
        real=dict(parts=real_parts,native=real_native)
    return dict(B=B,N=N,M=M,H=H,mode=mode,tower=T,words=W,carries=carries,
                completed_intervals=iv,completed=completed,tail=tail,
                rows=tuple(rows),counts=dict(counts),parts=parts,native=native,real=real)

def omitted_fourth_control(B,mode=1):
    """Hostile nonnative control: deleting fourth pole changes the echo scale."""
    H=horizon(B,mode);A=[];Z=[]
    for start,out in ((B,A),(2*B,Z)):
        for n in range(start+1,start+H+1):
            t=signed_taps(n);f=sum(t[:3],F(0))
            assert f.denominator%4==2 and f!=forcing(n)
            out.append(f)
    omitted=mode*(gamma_one(Z)[-1]-gamma_one(A)[-1])
    native=mode*echo(B,2*B,H)
    assert omitted<native<0 and abs(native)<F(1,4)
    assert abs(omitted)>=F(B,768)
    return dict(B=B,mode=mode,H=H,native=native,omitted=omitted,
                source_first=tuple(A),source_second=tuple(Z),lower=F(B,768))

def full_good_bank(X):
    """Finite full good-prime selector, rigorous logarithm comparisons."""
    from observational_succ.talisman_overlap import Port,prime
    from observational_succ.source_prime_certificates import rational_log_integer
    nat(X,17);ports=[];cert=[]
    for p in range(X,5*X//4+1):
        if p%8!=1 or not prime(p):continue
        P=Port.make(p);verdict=None
        for terms in (8,16,24,48,96):
            v=rational_log_integer(p,terms=terms)
            lo,hi=(P.order*v.lower)**2,(P.order*v.upper)**2
            if lo>p:verdict=True;break
            if hi<=p:verdict=False;break
        if verdict is None:raise ValueError("unresolved finite good-prime comparison")
        cert.append(dict(port=P,terms=terms,log_interval=(v.lower,v.upper),
                         order_squared_log_bounds=(lo,hi),good=verdict))
        if verdict:ports.append(P)
    return dict(X=X,ports=tuple(ports),certificates=tuple(cert))

def common_bank_probe(X,mode=1,D=4,threshold=0):
    """Finite full-bank actual OT charge partition, in exact symbolic log primes.

    One vector of exponents per start/class; log numerator is sum c_p log p.
    Integer-weight charge() is an independent exact census control only.
    The tower, windows, winding rows and literal pair IDs reconstruct every
    raw/descendant phase and source correction; no resampled history.
    """
    from observational_succ.talisman_overlap import Overlap,aperture,charge
    from observational_succ.talisman_riemann_zappa import frame_current
    bank=full_good_bank(X);ports=bank["ports"]
    if not ports:raise ValueError("finite full good bank empty")
    O=Overlap.replay(tuple(p.p for p in ports));M=aperture(X)
    if M<16:raise ValueError("nontrivial moving aperture")
    B=X//8;H=horizon(B,mode);C=6
    assert B<=O.start<=O.end<=C*B
    T=conductor_tower(O.end+H);verify_tower(T)
    clocks=tuple(range(O.start,O.end+1));N=len(clocks)
    W=tuple(raw_word(t.n,t.D,t.scaled,M) for t in T[O.start:])
    carries=tuple(quotient_step(a,b,t.force) for a,b,t in zip(W,W[1:],T[O.start+1:]))
    for n in clocks:
        assert F(T[n].scaled,T[n].D)==F(O.scaled[n],O.D)
    A=tuple(window(n+1,H,H,threshold) for n in clocks)
    raw=tuple(w.residue for w in W[:N]);desc=tuple(w.residue for w in W[H:H+N])
    baseline=charge(O,M)
    assert raw==baseline.bins
    groups={}
    for i,x in enumerate(raw):groups.setdefault(x,[]).append(i)
    vectors={c:[[0]*len(ports) for _ in clocks] for c in ("echo","cheap","residual")}
    counts=Counter();rows=[];marks=[]
    for cell in groups.values():
        for ix,i in enumerate(cell):
            for j in cell[ix+1:]:
                n,m=clocks[i],clocks[j]
                q=_selected_gap(T,n,m,H,M,mode,threshold)
                e=mode*q["echo"]
                assert q["raw_pair_collision"]
                assert abs(e)<F(1,4)
                assert abs(e)>=critical_bounds(B,C,mode)["step_lower"]*(m-n)
                ec=distance(e)<=F(1,M);cheap=q["mode_lcm"]<=B**D
                cls="echo" if ec else "cheap" if cheap else "residual"
                counts[cls]+=1
                bb=tuple(k for k,p in enumerate(ports) if (m-n)%p.order)
                for k in bb:
                    vectors[cls][i][k]+=1;vectors[cls][j][k]+=1
                # Store pair relative winding and denominators, referenced
                # to shared full tower / marked windows; all raw values
                # and signed primitive valuations are reconstructible.
                rows.append(dict(i=i,j=j,classification=cls,echo_compatible=ec,cheap=cheap,
                                 bank_indices=bb,carry=q["integer_carry"],
                                 gap_denominators=tuple(v.denominator for v in q["gaps"]),
                                 mode_lcm=q["mode_lcm"],required=q["mode_conductor"],
                                 reused=tuple(z["p"] for z in q["overlap"]["reused"]),
                                 descendant_collision=q["descendant_collision"]))
                marks.append((i,j,cls))
    for i in range(N):
        v=sum(sum(vectors[c][i]) for c in vectors)
        # Baseline diagonal carries no complementary charge.
        assert F(M*v,N*len(ports))==baseline.charged(i)
    pair_ids=tuple((i,j) for i,j,c in marks)
    before=dict(enumerate(raw));after=dict(enumerate(desc))
    current=frame_current(before,after,pair_ids)
    rp=shell_partition(raw,marks,M);dp=shell_partition(desc,marks,M)
    return dict(X=X,B=B,M=M,H=H,mode=mode,bank=bank,overlap=O,tower=T,words=W,
                carries=carries,windows=A,baseline=baseline,raw=raw,desc=desc,
                symbolic_log_exponents=vectors,pairs=tuple(rows),counts=dict(counts),
                raw_shells=rp,descendant_shells=dp,frame_current=current)
