"""Exact finite quantum-lift certificates sourced from AP/HA/AC, no quantum hardware."""
from fractions import Fraction as F
from math import gcd,prod,isqrt
from collections import Counter
from itertools import combinations
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import json,gzip,hashlib

SRC=Path(__file__).resolve().parents[2]/"2026-12-24/principia_curvaturae_arithmeticae/probe.py"
SPEC=spec_from_file_location("ac_source",SRC)
AC=module_from_spec(SPEC); SPEC.loader.exec_module(AC)
HA=AC.HA; AP=AC.AP; DLG=AC.DLG; CV=AC.CV; B=16

def order(m):
    assert gcd(B,m)==1
    x=B%m; n=1
    while x!=1:
        x=x*B%m;n+=1
    return n

def cycles(q,w):
    seen=set();out=[]
    for x in range(q):
        if x in seen:continue
        c=[]; y=x
        while y not in seen:
            seen.add(y);c.append(y);y=(B*y+w)%q
        assert y==x
        out.append(c)
    return out

def nested(q,m,w):
    assert gcd(B,q*m)==1
    carry=[((B*d+w)//q)%m for d in range(q)]
    cs=cycles(q,w)
    hist=Counter(carry)
    # Exact Choi Schmidt weights: full affine permutation splits into
    # orthogonal fine Choi translations labelled by this carry.
    for d in range(q):
        for k in (0,1,m-1):
            assert (B*(d+q*k)+w)%(q*m)==(B*d+w)%q+q*((B*k+carry[d])%m)
    u=[0]*q; constraints=[]
    for orbit in cs:
        d0=orbit[0]; n=len(orbit); drift=0; geom=0
        for d in orbit:
            drift=(B*drift+carry[d])%m;geom=(B*geom+1)%m
        # Independent closed-loop computation via affine power.
        y=d0
        for _ in orbit:y=(B*y+w)%(q*m)
        assert y%q==d0 and y//q==drift
        divisor=gcd(1-pow(B,n,m),m)
        constraints.append({"start":d0,"length":n,"drift":drift,
                            "geom":geom,"divisor":divisor})
        # Choose a section which suppresses carry except at last edge.
        for d,e in zip(orbit,orbit[1:]):
            u[e]=(B*u[d]+carry[d])%m
    thin=[(carry[d]+B*u[d]-u[(B*d+w)%q])%m for d in range(q)]
    assert sum(c!=0 for c in thin)<=len(cs)
    # Solve constant-carry gauge on every cycle, including nonunit case.
    constants=[C for C in range(m) if all((v["drift"]-C*v["geom"])%v["divisor"]==0 for v in constraints)]
    if constants:
        C=constants[0]; vsec=[0]*q
        for orbit,v in zip(cs,constraints):
            n=v["length"]; d0=orbit[0]
            vsec[d0]=next(u0 for u0 in range(m) if
                         ((1-pow(B,n,m))*u0-v["drift"]+C*v["geom"])%m==0)
            for d,e in zip(orbit,orbit[1:]):
                vsec[e]=(B*vsec[d]+carry[d]-C)%m
        assert all((carry[d]+B*vsec[d]-vsec[(B*d+w)%q])%m==C for d in range(q))
    hist_thin=Counter(thin)
    return {"q":q,"m":m,"w":w,"spectrum":dict(sorted(hist.items())),
            "purity":str(F(sum(n*n for n in hist.values()),q*q)),
            "thin_spectrum":dict(sorted(hist_thin.items())),
            "thin_purity":str(F(sum(n*n for n in hist_thin.values()),q*q)),
            "thin_nonzero":sum(c!=0 for c in thin),"cycle_constraints":constraints,
            "cycle_count":len(cs),"constant_sections":constants}

def prime_lift(p,a,w):
    q=p**a; r=nested(q,p,w); L=order(q)
    assert p>5 and all(p%d for d in range(2,isqrt(p)+1))
    grows=pow(B,L,q*p)!=1
    assert grows==(order(q*p)==p*L)
    r.update({"p":p,"a":a,"order":L,"grows":grows})
    if grows:
        assert not r["constant_sections"]
        # Each affine unit orbit must contain a nonconstant carry.
        unit_cycles=(q-q//p)//L
        for hist in (r["spectrum"],r["thin_spectrum"]):
            assert max(hist.values())<=q-unit_cycles
        r["unit_cycle_defect_lower"]=unit_cycles
    if pow(B,order(p),p*p)!=1:
        assert r["cycle_count"]==1+a*(p-1)//order(p)
    return r

def stages(profiles,j,t):
    return [tuple(0 if r<=v["earlier"] else 1 if r<=v["later"] else 2
                  for v in profiles) for r in range(j,j+t+1)]

def gram_hist(vectors):
    T=len(vectors); h=Counter(vectors)
    return sorted(h.values()),F(sum(n*n for n in h.values()),T*T)

def pair_herald(stage,i,k):
    # Unnormalised coefficient counts after coherent projection of reference.
    M=[[0]*3 for _ in range(3)]; T=len(stage)
    for v in stage:M[v[i]][v[k]]+=1
    Z=sum(x*x for row in M for x in row)
    det=M[0][0]*M[2][2]-M[0][2]*M[2][0]
    assert det>0 and (M[0][2]==0 or M[2][0]==0)
    G=[[sum(M[a][c]*M[b][c] for c in range(3)) for b in range(3)] for a in range(3)]
    purity=F(sum(x*x for row in G for x in row),Z**2)
    minors=sum((M[a][c]*M[b][d]-M[a][d]*M[b][c])**2
               for a,b in combinations(range(3),2) for c,d in combinations(range(3),2))
    assert 1-purity==F(2*minors,Z**2)>0
    return {"matrix":M,"corner_minor":det,"success":str(F(Z,T*T)),
            "purity":str(purity),"linear_entropy":str(1-purity),
            "minor_square_sum":minors}

def entropy_product(lengths):return prod(x**x for x in lengths)

def history_receipt(k,j,t):
    n=AP.Native(k,j+t); T=t+1
    bp=AC.birth_partition(k,j,t); profiles=bp["profiles"]; P=int(bp["P"])
    st=stages(profiles,j,t); marks=list(zip(*(p["marks"] for p in profiles)))
    assert all((st[a]==st[b])==(marks[a]==marks[b]) for a in range(T) for b in range(T))
    lengths,purity=gram_hist(st)
    assert sorted(bp["lengths"])==lengths and purity==F(bp["unweighted_gram"])
    # Actual old common-cover frame is an injective chronological reference.
    old=HA.common_frame(k,j,T)
    q=int(old["q"]); D=int(old["D"])
    assert D==int(bp["D"]) and gcd(q,P)==1
    old_addr=old["addresses"];assert len(set(old_addr))==T
    # Geometry: Hamming separating marks and path total variation, exact metric bounds.
    path=[sum(v) for v in st]
    for a in range(T):
        for b in range(a,T):
            H=sum(x!=y for x,y in zip(st[a],st[b]))
            dist=path[b]-path[a]
            assert H<=dist<=2*H
            assert (dist==0)==(st[a]==st[b])
    # Partition entropy submodularity: compare integers, not floating logs.
    def lent(S):return gram_hist([tuple(v[i] for i in S) for v in st])[0]
    conditional_checks=0
    for i,k0 in combinations(range(len(profiles)),2):
        a=entropy_product(lent([i])); b=entropy_product(lent([k0]))
        c=entropy_product(lent([i,k0]))
        assert a*b<=c*T**T
        conditional_checks+=1
    pairs=[]
    for i,k0 in combinations(range(len(profiles)),2):
        x=pair_herald(st,i,k0)
        x.update({"p":profiles[i]["p"],"p2":profiles[k0]["p"]})
        pairs.append(x)
    # Coarse-graining by trace: coherence loss of adding one mark.
    lost_per_prime=[]
    for i,pr in enumerate(profiles):
        h=Counter(v[i] for v in st)
        # overlap of coarse pure state with its reductions after recording new info
        overlap=F(sum(x*x for x in h.values()),T*T)
        assert overlap<1
        lost_per_prime.append({"p":pr["p"],"coarse_fidelity_after_trace":str(overlap)})
    # Full shared old+new cleared deck holonomy: one collection of adjacent
    # counterfactual commutators, not independent hypothetical prime moves.
    Q=q*P; f=[int(D*x) for x in n.kicks[j:j+t]]
    assert all(D*x==v and v%q==0 for x,v in zip(n.kicks[j:j+t],f))
    delta=[(B-1)*(y-x)*pow(B,-2,Q)%Q for x,y in zip(f,f[1:])]
    assert gcd(Q,*delta)==q
    fresh_survivors={str(pr["p"]):[i for i,d in enumerate(delta) if d%pr["p"]]
                     for pr in profiles}
    assert all(fresh_survivors.values())
    # Raw commutator calculation independent of modular expression.
    x=int(D*n.om[j])
    for i,d in enumerate(delta):
        a,b=f[i:i+2]
        U=lambda x,v:(B*x-v)%Q
        inv=lambda x,v:((x+v)*pow(B,-1,Q))%Q
        y=inv(inv(U(U(x,a),b),a),b)
        assert (y-x)%Q==d
    return {"K":k,"j":j,"t":t,"T":T,"raw":[str(x) for x in n.om[j:j+t+1]],
            "decks":n.W[j:j+t+1],"gamma":[str(x) for x in n.gam[j:j+t+1]],
            "edges":n.edges[j:j+t],"old_q":q,"old_bank":old["chosen"],
            "D":str(D),"old_addresses":old_addr,"birth_partition":bp,
            "schmidt_counts":lengths,"purity":str(purity),
            "separable_fidelity_upper":str(F(max(lengths),T)),
            "path_coordinates":path,"submodular_checks":conditional_checks,
            "heralded_pairs":pairs,"trace_loss":lost_per_prime,
            "joint_curvature":{"Q":str(Q),"delta":list(map(str,delta)),
                               "invariant_dimension":q,"fresh_P":str(P),
                               "per_prime_nonzero_loops":fresh_survivors}}

def wrong_origin():
    lock=DLG.exact_force_lock(1,64,13,96); n=AP.Native(1,77)
    b=AC.birth_partition(1,64,13);T=14
    for pr in b["profiles"]:
        p=pr["p"]
        observed=[DLG.p_primary(F(x),p)*pow(B,T-1-i,p)%p for i,x in enumerate(lock["locked_raw"])]
        assert observed==pr["marks"]
    w=n.w[64:77]
    q=next(p["p"] for p in b["profiles"] if p["p"]>max(map(abs,w)))
    # Choi inner product is trace of relative translation divided by q.
    overlaps=[sum((B*d+v)%q==(B*d)%q for d in range(q))//q for v in w]
    assert overlaps==[int(v==0) for v in w]
    return {"lock":lock,"literal_w":w,"lock_w":[0]*len(w),"q":q,
            "choi_overlaps":overlaps,"fresh_spectra_preserved":True}

def propagation_receipt(w,q):
    """Exact gauge equivalence of propagation graph with seed transport."""
    T=len(w)+1
    V=[list(range(q))]
    for v in w:V.append([(B*d+v)%q for d in V[-1]])
    assert all(len(set(z))==q for z in V)
    # H entries by actual source; transform by inverse cumulative permutations.
    H=Counter()
    for i,v in enumerate(w):
        for d in range(q):
            a=(i,d);b=(i+1,(B*d+v)%q)
            H[a,a]+=F(1,2);H[b,b]+=F(1,2);H[a,b]-=F(1,2);H[b,a]-=F(1,2)
    inv=[{d:r for r,d in enumerate(z)} for z in V]
    mapped={( (i,inv[i][d]),(j,inv[j][e])):a for ((i,d),(j,e)),a in H.items() if a}
    expected=Counter()
    for i in range(T-1):
        for d in range(q):
            a=(i,d);b=(i+1,d)
            expected[a,a]+=F(1,2);expected[b,b]+=F(1,2)
            expected[a,b]-=F(1,2);expected[b,a]-=F(1,2)
    assert mapped==dict(expected)
    return {"w":w,"q":q,"T":T,"cumulative":V,
            "exact_gauge_matrix_entries":len(mapped),"gap_lower_with_seed_pin":str(F(1,4*T*T))}

def geometry_receipt(history):
    # Chronological cell lengths must not be sorted: reconstruct the
    # consecutive coordinates from actual stage path (no fresh index).
    path=history["path_coordinates"]; hist=Counter(path)
    verts=sorted(hist); T=history["T"]
    lam=[F(hist[v],T) for v in verts]; M=len(verts)
    steps=[b-a for a,b in zip(verts,verts[1:])]
    assert all(d>0 for d in steps) and sum(lam)==1
    def lap(u):
        out=[F(0)]*M
        for k,d in enumerate(steps):
            cur=(u[k]-u[k+1])/d
            out[k]+=cur;out[k+1]-=cur
        return out
    assert lap([F(1)]*M)==[F(0)]*M
    resistance=[]
    for a,b in combinations(range(M),2):
        # independent path flux and potential calculation
        u=[F(0)]
        for k,d in enumerate(steps):
            u.append(u[-1]-(d if a<=k<b else 0))
        mean=sum(x*y for x,y in zip(lam,u));u=[x-mean for x in u]
        rhs=[F(int(k==a)-int(k==b)) for k in range(M)]
        assert lap(u)==rhs and sum(x*y for x,y in zip(lam,u))==0
        energy=sum(x*y for x,y in zip(rhs,u))
        assert energy==u[a]-u[b]==verts[b]-verts[a]
        resistance.append([a,b,str(energy)])
    mean_dist=sum(lam[a]*lam[b]*abs(verts[a]-verts[b]) for a in range(M) for b in range(M))
    return {"vertices":verts,"weights":list(map(str,lam)),"edge_resistances":steps,
            "pair_resistances":resistance,"weighted_mean_distance":str(mean_dist),
            "gap_lower":str(2/mean_dist) if mean_dist else None}

def main():
    windows=[(1,64,13),(2,122,17),(1,495,12),(3,171,23)]
    histories=[history_receipt(*v) for v in windows]
    nested_rows=[]
    # actual winding at first hit of every genuine fresh source prime.
    for v,h in zip(windows,histories):
        n=AP.Native(v[0],v[1]+v[2])
        for pr in h["birth_partition"]["profiles"]:
            r=prime_lift(pr["p"],1,n.w[pr["earlier"]])
            r.update({"K":v[0],"j":pr["earlier"]})
            nested_rows.append(r)
    # Higher-section holdouts (actual native w; declared other prime covers).
    n=AP.Native(1,80)
    levels=[prime_lift(p,a,n.w[64]) for p,a in ((7,1),(7,2),(7,3),(7,4),(17,1),(17,2))]
    geometries=[geometry_receipt(h) for h in histories]
    lock=wrong_origin()
    prop=propagation_receipt(n.w[64:70],7)
    controls={"coprime":nested(7,11,n.w[64]),"non_growth":prime_lift(1093,1,n.w[64])}
    assert controls["coprime"]["constant_sections"]
    assert not controls["non_growth"]["grows"] and controls["non_growth"]["constant_sections"]
    receipt={"history":histories,"native_birth_prime_charts":nested_rows,
             "level_holdouts":levels,"geometries":geometries,"wrong_origin":lock,"propagation":prop,"section_controls":controls}
    here=Path(__file__).resolve().parent
    raw=(json.dumps(receipt,sort_keys=True,indent=2)+"\n").encode()
    comp=gzip.compress(raw,compresslevel=9,mtime=0)
    (here/"receipt.json.gz").write_bytes(comp)
    result={"receipt_sha256":hashlib.sha256(comp).hexdigest(),
            "raw_sha256":hashlib.sha256(raw).hexdigest(),"raw_bytes":len(raw),"gzip_bytes":len(comp),
            "history_cells":[len(h["schmidt_counts"]) for h in histories],
            "schmidt_counts":[h["schmidt_counts"] for h in histories],
            "history_purity":[h["purity"] for h in histories],
            "heralded_pairs":[len(h["heralded_pairs"]) for h in histories],
            "heralded_min_linear_entropy":[str(min(F(v["linear_entropy"]) for v in h["heralded_pairs"])) for h in histories],
            "heralded_max_linear_entropy":[str(max(F(v["linear_entropy"]) for v in h["heralded_pairs"])) for h in histories],
            "old_invariant_dimensions":[h["joint_curvature"]["invariant_dimension"] for h in histories],
            "native_lift_growth":sum(r["grows"] for r in nested_rows),
            "native_lift_tested":len(nested_rows),"constant_section_count":sum(bool(r["constant_sections"]) for r in nested_rows),
            "wrong_origin_orthogonal_choi_edges":lock["choi_overlaps"].count(0),
            "coprime_constant_sections":len(controls["coprime"]["constant_sections"]),
            "non_growth_control_prime":1093,"non_growth_constant_sections":len(controls["non_growth"]["constant_sections"]),
            "geometry_gap_lower":[g["gap_lower"] for g in geometries],
            "geometry_pair_checks":[len(g["pair_resistances"]) for g in geometries],
            "thin_level_nonzero":[[v["p"],v["a"],v["thin_nonzero"],v["q"]] for v in levels]}
    (here/"RESULTS.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print(json.dumps(result,indent=2))
if __name__=="__main__":main()
