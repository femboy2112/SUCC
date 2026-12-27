"""Exact rational gyroscopic anchor and finite measurement sieve; separate from live state access."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd,lcm,prod
from pathlib import Path
import gzip,hashlib,json

PATH=Path(__file__).resolve().parents[1]/"principia_geometriae_invariantis/probe.py"
SPEC=spec_from_file_location("ar_gi",PATH); GI=module_from_spec(SPEC); SPEC.loader.exec_module(GI)
AP=GI.NV.AP; DLG=GI.NV.DLG; B=16

# Independent literal pole implementation; no Native instance in any decoder.
@lru_cache(None)
def g(t):
    if t<1:raise ValueError("pole index")
    return sum((F(c,8*(t-1)+a) for a,c in ((1,4),(4,-2),(5,-1),(6,-1))),F(0))

def E(J):return g(J+1)-g(J+2)
def H(J):return E(J)-E(J+1)
def d(J):return E(J)/B**J
def ratio(J):return H(J+1)/H(J)
def pulse_ratio(J):return d(J+1)/d(J)
def lane_ratio(J):return F((8*J+5)*(8*J+13),(8*J+1)*(8*J+9))

def invert_increasing(fn,value,limit):
    """Strict increasing exact sequence with proved limit; terminate even for malformed inputs."""
    if not fn(0)<=value<limit:raise ValueError("ratio outside range")
    lo,hi=0,1
    while fn(hi)<value:lo,hi=hi,2*hi
    while lo<hi:
        mid=(lo+hi)//2
        if fn(mid)<value:lo=mid+1
        else:hi=mid
    if fn(lo)!=value:raise ValueError("ratio between source cut labels")
    return lo

def label_from_scale(A):
    """A=(16^k-1)16^j; j,k recovered without search over observer levels."""
    if A.denominator!=1 or A<=0:raise ValueError("nonintegral observer scale")
    x=A.numerator;j=0
    while x%B==0:x//=B;j+=1
    m=x; x+=1;k=0
    while x%B==0:x//=B;k+=1
    if x!=1 or k<1:raise ValueError("non-native scale")
    return k,j,m

@lru_cache(None)
def potential(J):
    """Normalized source boundary, from independent finite poles, no W/Gamma/raw input."""
    if J<0:raise ValueError("negative cut")
    return (B-1)*sum((g(t)/B**t for t in range(1,J+1)),F(0))+g(J+1)/B**J

def eligible(m,j,J):
    return J>=0 and m*F(B)**(j-J)*g(J+1)>=B-1

def replay(k,j,J,t):
    """Maximal source cutoff and literal impulse check; reference not a live-state measurement."""
    m=B**k-1; A=m*B**j; cuts=[J];forces=[];lanes=[]
    for r in range(t+1):
        J=cuts[-1]
        if not eligible(m,j+r,J) or eligible(m,j+r,J+1):
            raise ValueError("inadmissible source cut")
        if r==t:break
        nxt=J+int(eligible(m,j+r+1,J+1))
        if eligible(m,j+r+1,nxt+1):raise ValueError("nonunit source jump")
        cuts.append(nxt)
        f=m*F(B)**(j+r-J)*E(J) if nxt!=J else F(0)
        lane=[m*F(B)**(j+r-J)*c*(F(1,8*J+a)-F(1,8*J+8+a))
              if nxt!=J else F(0) for a,c in ((1,4),(4,-2),(5,-1),(6,-1))]
        assert sum(lane)==f
        forces.append(f);lanes.append(lane)
    origin=A*potential(cuts[0]);ref=[origin]
    for f in forces:ref.append(B*ref[-1]-f)
    assert ref[-1]==A*B**t*potential(cuts[-1])
    return {"k":k,"j":j,"J":cuts[0],"cuts":cuts,"scale":A,
            "force":forces,"lanes":lanes,"ref":ref}

def rational_loops(f):
    """Independent composition of maps on an arbitrary trial rational."""
    loops=[]
    for a,b in zip(f,f[1:]):
        x=F(7,11)
        def U(y,c):return B*y-c
        def I(y,c):return (y+c)/B
        loops.append(I(I(U(U(x,a),b),a),b)-x)
    return loops

def decode_loops(delta):
    """Exact rational oriented loops only; not finite residue-only holonomy."""
    ds=list(map(F,delta));t=len(ds)+1
    r=next((i for i in range(len(ds)-2) if all(v<0 for v in ds[i:i+3])),None)
    if r is None:raise ValueError("no certified three-pulse run")
    J=invert_increasing(ratio,ds[r+1]/ds[r],F(1))
    scale= -F(B*B,B-1)*ds[r]/H(J)*F(B)**(J-r)
    k,j,m=label_from_scale(scale)
    # r predecessors may contain plateaus; recover start cut from literal eligibility,
    # searching backward at most r unit cut transitions, accepting only a unique cut.
    candidates=[c for c in range(max(0,J-r),J+1)
                if eligible(m,j,c) and not eligible(m,j,c+1)]
    if len(candidates)!=1:raise ValueError("start cut ambiguous or inconsistent")
    out=replay(k,j,candidates[0],t)
    if out["cuts"][r]!=J or rational_loops(out["force"])!=ds:
        raise ValueError("loop word not native replay")
    out.update({"run_index":r,"run_cut":J,"ratio":ds[r+1]/ds[r],
                "ratio_gap_right":ratio(J+1)-ratio(J)})
    return out

def decode_pulses(f):
    """Two consecutive nonzero events; entire word observed, zeros are marked."""
    f=list(map(F,f))
    if any(x<0 for x in f):raise ValueError("negative force")
    hits=[i for i,x in enumerate(f) if x]
    if len(hits)<2:raise ValueError("requires two observed impulses")
    r,s=hits[:2]
    J=invert_increasing(pulse_ratio,f[s]/(B**(s-r)*f[r]),F(1,B))
    A=f[r]/d(J)/B**r
    k,j,m=label_from_scale(A)
    out=replay(k,j,J,len(f))
    if out["force"]!=f:raise ValueError("force replay mismatch")
    return out

def decode_plateau(delta):
    """Additional certified zero and nonnegativity allow restoring forces from exact loops."""
    f=[F(0)]
    for x in delta:f.append(f[-1]+F(B*B,B-1)*x)
    m=min(f)
    return decode_pulses([x-m for x in f])

def decode_lanes(lanes,offset):
    """Single exact oriented four-lane impulse, relative offset only."""
    a,b,c,d0=map(F,lanes)
    if not(a>0 and b<0 and c<0 and d0<0):raise ValueError("sign/zero lane")
    J=invert_increasing(lambda j:-lane_ratio(j),a/(4*c),F(-1))
    A=sum((a,b,c,d0),F(0))/d(J)/B**offset
    k,j,m=label_from_scale(A)
    if not eligible(m,j+offset,J) or eligible(m,j+offset,J+1) or not eligible(m,j+offset+1,J+1):
        raise ValueError("lane not native cut transition")
    expected=[m*F(B)**(j+offset-J)*v*(F(1,8*J+u)-F(1,8*J+8+u))
              for u,v in ((1,4),(4,-2),(5,-1),(6,-1))]
    if expected!=[a,b,c,d0]:raise ValueError("lane replay mismatch")
    return k,j,J

def modular_labels(Q,q,ps,D,delta,advances):
    """Finite reduced GI holonomy, certified fresh single-pole primes and advance word.
    No exact force, birth positions, lane labels, k,j,J or raw state inputs.
    Returns all admissible model labels, not an inferred live state.
    """
    if not ps or len(advances)!=len(delta)+1 or any(e not in (0,1) for e in advances):
        raise ValueError("missing certified domain/advance word")
    if any(D%p or D%(p*p)==0 for p in ps):raise ValueError("wrong clearing chart")
    word,crt=GI.decode_force(Q,q,ps,delta)
    t=len(advances);progress=[0]
    for e in advances:progress.append(progress[-1]+e)
    # Unique pole in each of four lanes up to J_end+1 => J_end+1 < p.
    limit=min(ps)-1-progress[-1]
    profiles={}
    for p in ps:
        r,s=[i for i,v in enumerate(word[p]) if v]
        if not advances[r] or not advances[s] or progress[s]-progress[r]!=1:
            raise ValueError("invalid two-hit cut progression")
        profiles[p]=(r,s,word[p][r]*pow(D//p,-1,p)%p,
                     word[p][s]*pow(D//p,-1,p)%p)
    cut_candidates=[];out=[];P=prod(ps)
    for J in range(max(0,limit)):
        Jend=J+progress[-1]; residues=[]
        for p,(r,s,a,c0) in profiles.items():
            # Exactly one native pole in whole prefix; solve first n in each lane mod p.
            hits=[]
            for lane,c in ((1,4),(4,-2),(5,-1),(6,-1)):
                n=(-lane*pow(8,-1,p))%p+1
                if n<=Jend+1:hits.append((n,lane,c,8*(n-1)+lane))
            if len(hits)!=1:break
            n,lane,c,den=hits[0]; Jr=J+progress[r]; Js=J+progress[s]
            if n!=Jr+2 or den%(p*p)==0:break
            residue=-a*(den//p)*pow(B,Jr-r,p)*pow(c,-1,p)%p
            if not residue or c0!=residue*pow(B,s-Js,p)*c*pow(den//p,-1,p)%p:break
            residues.append(residue)
        else:
            res=GI.NV.HA.crt(residues,ps)
            lo=F((B-1)*B**J)/g(J+1);hi=F((B-1)*B**(J+1))/g(J+2)
            powers=[];s=1
            while (B-1)*B**(s-1)<hi:
                if B**s>lo:powers.append(s)
                s+=1
            cut_candidates.append({"J":J,"scale_residue":str(res),"exponents":powers})
            for s in powers:
                for j in range(s):
                    k=s-j;scale=B**s-B**j
                    if not(lo<=scale<hi) or scale%P!=res:continue
                    try: v=replay(k,j,J,t)
                    except ValueError:continue
                    if [b-a for a,b in zip(v["cuts"],v["cuts"][1:])]!=list(advances):continue
                    if any((D*x).denominator!=1 for x in v["force"]+v["ref"]):continue
                    if [int(D*x)%Q for x in v["force"]]!=crt:continue
                    # Recheck no other p gives inconsistent zero/two-hit source mark;
                    # exact full source word remains a prediction, not a live observation.
                    out.append({"k":k,"j":j,"J":J,"scale":str(scale)})
    return {"cut_candidates":cut_candidates,"labels":out,
            "P":str(P),"order_P":str(lcm(*(GI.NV.order(p) for p in ps))),
            "input_cut_bound_exclusive":max(0,limit)}

def transport_residual(candidate,reference,scale):
    if len(candidate)!=len(reference):raise ValueError("length mismatch")
    return [(x-y)/F(scale*B**r) for r,(x,y) in enumerate(zip(candidate,reference))]

def floor(x):return F(x).__floor__()
def ceil(x):return F(x).__ceil__()

def seed_fibre(D,ref,forces,floors,marks):
    """Exact candidate z=D*x_0 in Z. Candidate denominators divide D; marks read D*x_r mod m.
    floors=[(r,W_r)] ; marks=[(r,m,value)] . No truth state supplied.
    Ref only used to express residual lattice, not to reject rivals.
    """
    if D<=0 or (D*ref).denominator!=1:raise ValueError("invalid grid")
    a=[F(0)]
    for f in forces:a.append(B*a[-1]+f)
    if any((D*x).denominator!=1 for x in a):raise ValueError("D must clear forces")
    lower=None;upper=None
    for r,w in floors:
        if not 0<=r<len(a):raise ValueError("floor index")
        lo=ceil(D*(w+a[r])/B**r);hi=ceil(D*(w+1+a[r])/B**r)
        lower=lo if lower is None else max(lower,lo)
        upper=hi if upper is None else min(upper,hi)
    residue=0;mod=1
    for r,m,value in marks:
        if m<1 or not 0<=r<len(a):raise ValueError("mark domain")
        # B^r z == value + D*a[r] mod m
        rhs=(value+int(D*a[r]))%m
        u=gcd(B**r,m)
        if rhs%u:return {"compatible":False,"reason":"nondivisible transported residue","count":0}
        mm=m//u
        rr=(rhs//u*pow(B**r//u,-1,mm))%mm if mm>1 else 0
        g0=gcd(mod,mm)
        if (rr-residue)%g0:return {"compatible":False,"reason":"inconsistent congruences","count":0}
        step=mm//g0
        t=((rr-residue)//g0*pow(mod//g0,-1,step))%step if step>1 else 0
        residue=(residue+mod*t)%lcm(mod,mm);mod=lcm(mod,mm)
    out={"compatible":True,"residue":residue,"modulus":mod,"lower":lower,"upper_exclusive":upper,
         "residual_residue":(residue-int(D*ref))%mod}
    if lower is None:
        out.update({"count":None,"first":None,"last":None});return out
    first=residue+mod*ceil(F(lower-residue,mod))
    count=max(0,ceil(F(upper-first,mod)))
    out.update({"count":count,"first":first if count else None,
                "last":first+(count-1)*mod if count else None,"compatible":bool(count)})
    return out

def compare_graph(nodes,edges,pins):
    """Exact relative errors along oriented graph; components without a pin retain one free parameter."""
    graph={v:[] for v in nodes}
    for u,v,s in edges:
        s=F(s);graph[u].append((v,s));graph[v].append((u,-s))
    found={};components=[]
    for root in nodes:
        if root in found:continue
        todo=[root];found[root]=F(0);vs=[]
        while todo:
            u=todo.pop();vs.append(u)
            for v,s in graph[u]:
                if v in found:
                    if found[v]!=found[u]+s:raise ValueError("inconsistent cycle")
                else:found[v]=found[u]+s;todo.append(v)
        offsets={F(pins[u])-found[u] for u in vs if u in pins}
        if len(offsets)>1:raise ValueError("inconsistent pin")
        pin=next(iter(offsets)) if offsets else None
        components.append({"nodes":vs,"root":root,"offset":pin,
                           "relative":{v:found[v] for v in vs}})
    return components

def native(k,j,t):
    n=AP.Native(k,j+t);f=n.kicks[j:j+t];raw=n.om[j:j+t+1]
    # Independent loops by composition and direct formula.
    delta=rational_loops(f)
    assert delta==[F(B-1,B*B)*(y-x) for x,y in zip(f,f[1:])]
    a=decode_loops(delta); b=decode_pulses(f)
    assert (a["k"],a["j"],a["J"])==(k,j,n.cut[j])
    assert a["ref"]==b["ref"]==raw
    assert a["cuts"]==n.cut[j:j+t+1]
    assert a["force"]==f
    true_lanes=[[ (B-1)*n.m*F(B)**(j+r-n.cut[j+r])*F(v)
                for v in e["signed_G_lanes"]] for r,e in enumerate(n.edges[j:j+t])]
    assert a["lanes"]==true_lanes
    for r,z in enumerate(true_lanes):
        if any(z):assert decode_lanes(z,r)==(k,j,n.cut[j+r])
    if not all(f):assert decode_plateau(delta)["ref"]==raw
    D=lcm(*(x.denominator for x in a["ref"]),*(x.denominator for x in a["force"]))
    z=[int(D*x) for x in raw]
    assert all(D*x==v for x,v in zip(raw,z))
    # One late floor plus enough dyadic aperture to separate every possible grid point.
    rr=t;L=0
    while B**L*B**rr<D:L+=1
    marks=[(rr,B**(L+rr),z[-1]%B**(L+rr))]
    floors=[(rr,n.W[j+rr])]
    sieve=seed_fibre(D,a["ref"][0],f,floors,marks)
    assert sieve["count"]==1 and sieve["first"]==z[0]
    floor_only=seed_fibre(D,a["ref"][0],f,floors,[])
    # Each actual fresh prime packet independently corresponds to a reduced oriented loop.
    bp=GI.NV.AC.birth_partition(k,j,t); P=int(bp["P"]); q=GI.NV.HA.common_frame(k,j,t+1)["q"]
    Q=int(q)*P
    # Parent GI uses D from raw, which already clears rational forces.
    assert D==int(bp["D"])
    mod_loops=[int(D*(y-x))* (B-1)*pow(B,-2,Q)%Q for x,y in zip(f,f[1:])]
    ps=[v["p"] for v in bp["profiles"]]
    decoded,crt=GI.decode_force(Q,int(q),ps,mod_loops)
    assert crt==[x%Q for x in map(lambda v:int(D*v),f)]
    modular=modular_labels(Q,int(q),ps,D,mod_loops,[e["e"] for e in n.edges[j:j+t]])
    assert modular["labels"]==[{"k":k,"j":j,"J":a["J"],"scale":str(a["scale"])}]
    # Actual paired reading of the odd conductor can trade against late dyadic width.
    Lmix=0
    while B**(Lmix+rr)*Q<D:Lmix+=1
    mix_marks=[(rr,B**(Lmix+rr),z[-1]%B**(Lmix+rr)),(rr,Q,z[-1]%Q)]
    mix=seed_fibre(D,a["ref"][0],f,floors,mix_marks)
    assert mix["count"]==1 and mix["first"]==z[0]
    # Compare actual signed spread with modulus without passing it as a prior bound.
    Hmax=max(abs(int(D*(y-x))) for x,y in zip(f,f[1:]))
    return {"k":k,"j":j,"t":t,"J":a["J"],"cuts":a["cuts"],"run_index":a["run_index"],
            "run_cut":a["run_cut"],"ratio":str(a["ratio"]),"ratio_gap_right":str(a["ratio_gap_right"]),
            "D":str(D),"scale":str(a["scale"]),"raw":list(map(str,raw)),
            "reference":list(map(str,a["ref"])),"forces":list(map(str,f)),
            "Gamma":list(map(str,n.gam[j:j+t+1])),"W":list(map(str,n.W[j:j+t+1])),
            "edge_marks":n.edges[j:j+t],"loops":list(map(str,delta)),
            "signed_lanes":[list(map(str,row)) for row in a["lanes"]],
            "fresh_prime_packets":len(ps),"P":str(P),"q":str(q),"Q":str(Q),
            "crt_forces":list(map(str,crt)),"crt_loops":list(map(str,mod_loops)),
            "modular_label_sieve":modular,
            "absolute_difference_height":str(Hmax),"Q_gt_twice_actual_height":Q>2*Hmax,
            "late_floor_only":floor_only,"late_floor_plus_mark":sieve,
            "physical_mark_width_hex":L+rr,"effective_mark_width_hex":L,
            "mixed_mark_width_hex":Lmix+rr,"mixed_seed_fibre":mix,
            "plateau":not all(f),"single_lane_decodes":sum(bool(x) for x in f)}

def lock_control(k,j,t,bits):
    lock=DLG.exact_force_lock(k,j,t,bits)
    f=list(map(F,lock["shared_forces"]));true=list(map(F,lock["literal_raw"]));bad=list(map(F,lock["locked_raw"]))
    a=decode_loops(rational_loops(f));assert a["ref"]==true
    residual=transport_residual(bad,true,a["scale"])
    assert len(set(residual))==1 and residual[0]!=0
    D=lcm(*(x.denominator for x in true),*(x.denominator for x in f))
    assert all((x*D).denominator!=1 for x in bad)
    assert any(floor(x)!=floor(y) for x,y in zip(true,bad))
    assert all(AP.residue(x-y,2**bits)==0 for x,y in zip(true,bad))
    return {"k":k,"j":j,"t":t,"bits":bits,"lock":lock,"D":str(D),
            "constant_relative_defect":str(residual[0]),"all_outside_grid":True,
            "floor_mismatches":sum(floor(x)!=floor(y) for x,y in zip(true,bad))}

def near_clone(k,j,t,bits):
    n=AP.Native(k,j+t);true=n.om[j:j+t+1];f=n.kicks[j:j+t]
    D=lcm(*(x.denominator for x in true))
    modulus=B**bits*D
    # Choose new denominator prime to all recorded moduli and native source denominators.
    Q=2*modulus+1
    gap=min(F(1)-x%1 for x in true)
    while F(modulus*B**t,Q)>=gap:Q*=2*modulus+1
    eta=F(modulus,Q);bad=[x+B**r*eta for r,x in enumerate(true)]
    assert all(floor(x)==floor(y) for x,y in zip(true,bad))
    assert all(AP.residue(D*(y-x),modulus)==0 for x,y in zip(true,bad))
    assert all((D*x).denominator!=1 for x in bad)
    assert [B*x-y for x,y in zip(bad,bad[1:])]==f
    return {"k":k,"j":j,"t":t,"eta":str(eta),"D":str(D),"modulus":str(modulus),
            "true":list(map(str,true)),"clone":list(map(str,bad)),
            "same_floors":True,"same_forces":True,"same_modular_marks":True}

def cross_clock():
    cases=[AP.Native(k,140) for k in (1,2,3)]
    # independent observers at common actual cut, not same tick; normalized coordinates.
    maps=[]
    for n in cases:
        by={}
        for j,J in enumerate(n.cut):by.setdefault(J,j)
        maps.append(by)
    common=sorted(set.intersection(*(set(x) for x in maps)))
    records=[]
    for J in common:
        ticks=[m[J] for m in maps]
        x=[n.om[j]/(n.m*B**j) for n,j in zip(cases,ticks)]
        assert x==[potential(J)]*3
        records.append({"cut":J,"ticks":ticks,"normalized":str(x[0])})
    # Distinct-cut seam: source differences only, exact and composable.
    return records

def main():
    windows=[(1,64,13),(2,122,17),(1,495,12),(3,171,23),(3,200,16),(4,70,20),(2,800,15)]
    rr=[native(*v) for v in windows]
    locks=[lock_control(*v,96) for v in windows[:4]]
    cross=cross_clock()
    clone=near_clone(1,64,13,96)
    full={"scope":"exact rational source and conditional live-state sieve; no physical/normality theorem",
          "native":rr,"wrong_seed":locks,"cross_clock":cross,"near_clone":clone}
    dest=Path(__file__).parent
    data=json.dumps(full,sort_keys=True,indent=2).encode()+b"\n"
    (dest/"receipt.json.gz").write_bytes(gzip.compress(data,mtime=0))
    summary={"windows":[{k:r[k] for k in ("k","j","t","J","run_cut","run_index","fresh_prime_packets","single_lane_decodes","physical_mark_width_hex","effective_mark_width_hex","mixed_mark_width_hex","Q_gt_twice_actual_height","plateau")} for r in rr],
             "rational_holonomy_decodes":len(rr),"modular_label_singletons":sum(len(r["modular_label_sieve"]["labels"])==1 for r in rr),"pulse_lane_decodes":sum(r["single_lane_decodes"] for r in rr),
             "fresh_primary_packets":sum(r["fresh_prime_packets"] for r in rr),
             "locked_wrong_origins_rejected_by_grid":len(locks),"wrong_origin_floor_mismatches":sum(r["floor_mismatches"] for r in locks),
             "shared_cut_triplets":len(cross),"unique_conditional_seed_fibres":len(rr),"near_clone_survives_floors_and_marks_without_grid":True}
    (dest/"RESULTS.json").write_text(json.dumps(summary,sort_keys=True,indent=2)+"\n")
    print(json.dumps(summary,indent=2))
if __name__=="__main__":main()
