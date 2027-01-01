"""Exact native rebasing, paid index budget and RZ replay."""
import argparse,json,sys
from dataclasses import asdict,is_dataclass
from hashlib import sha256
from itertools import product
sys.set_int_max_str_digits(0)
from observational_succ.talisman_invariant_transport import *

def cv(x):
    if isinstance(x,F):return str(x)
    if is_dataclass(x):return cv(asdict(x))
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [cv(v) for v in x]
    if isinstance(x,(set,frozenset)):return [cv(v) for v in sorted(x)]
    return x

def digest(x):return sha256(json.dumps(cv(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()

def run(full):
    native=[];silent=[];cohorts=[];fixed=[]
    for x,n,d,e in [(x,n,8,4) for x,n in product((1,3,27,703,10087,6171),(12,24))]+[(12345,32,12,6),(6171,48,16,8)]:
        T=start(1,2);h=(x-1)//2;t=lag_one(x,n);targets=tuple((i,d,e) for i in range(n+1))
        G=gamma_word(t["C_impulse_delta"],t["B_impulse_delta"])
        exact=decode_full_paid(t["C_impulse_delta"],t["B_impulse_delta"],[(i,t["states"][i]-t["states"][i+1]) for i in (0,1)])
        assert exact["origin"]==x
        restart=exact_restart(t["C_impulse_delta"],t["B_impulse_delta"],[(i,t["states"][i]-t["states"][i+1]) for i in (0,1)],20)
        holdout=lag_one(x,n+20)
        assert tuple(r["after"] for r in restart["predicted"])==holdout["states"][n+2:]
        assert restart["external_reads"]==0
        # The decoder instrument can read only the requested original h digit.
        requests=[]
        def oracle(p,k):
            requests.append((p,k));return h//p**k%p
        O=online_decode(T,n,targets,oracle,4096)
        W=wallet(T,t["letters"][:n],targets)
        assert O["status"]=="complete" and O["letters"]==t["letters"][:n] and O["spent"]==(W["dyadic"],W["ternary"])
        assert len(set(requests))==len(requests)
        for i,j,k,r in O["reports"]:assert r==(t["states"][i]%2**j,t["states"][i]%3**k)
        M=W["modulus"];P=predict_with_cache(T,M,h%M,n,targets);assert P["status"]=="complete"
        controls={}
        for p in (2,3):
            if M%p==0:
                Q=predict_with_cache(T,M//p,h%(M//p),n,targets)
                assert Q["status"]!="complete";controls[p]=dict(status=Q["status"],clock=Q["clock"])
        S=stream_history(x,n,d,e);Z=native_rz(t,d,e)
        V=T;F0=Decoder.build(V,6,5);D=F0
        for a in t["letters"][:n]:
            U,_=advance(V,a);D=D.transport(V,U);V=U
        assert D==F0.transport(T,V)==Decoder.build(V,6,5)
        m=Z["motion"]
        r=dict(seed=x,turns=n,aperture=(d,e),spent=O["spent"],word_bits=W["word_bits"],
               naive_fresh_per_clock=((n+1)*d,(n+1)*e),first_gamma=G["first"],
               exact_inverse_mode=exact["mode"],exact_restart=dict(turns=20,external_reads=0,terminal=restart["terminal"],digest=digest(restart)),deficit_controls=controls,
               final_frame=O["frame"],stream_final=S["frame"],unit_transport=D,
               rz=dict(purities=m["purities"],mergers=m["mergers"],splits=m["splits"],current=m["signed_current"],
                       excluded=m["excluded_current"],lag1=Z["lag_s1"],remaining_lag1=Z["remaining_s1"]),
               digest=digest((t,G,exact,restart,O,W,P,S,Z,D)))
        if full:r.update(source=t,gamma=G,exact=exact,exact_restart=restart,online=O,wallet=W,cache=P,stream=S,rz_full=Z)
        native.append(r)
    for R in (4,5,8):
        L=silent_parameter(R);x=2**(L+1)-1;n=L+2+R;T=start(1,2);h=(x-1)//2;t=lag_one(x,n)
        G=gamma_word(t["C_impulse_delta"],t["B_impulse_delta"]);assert G["letters"]==t["letters"]
        W=wallet(T,t["letters"][:n],((n,8,4),));O=online_decode(T,n,((n,8,4),),lambda p,k:h//p**k%p,4096)
        assert O["status"]=="complete" and O["spent"]==(W["dyadic"],W["ternary"])
        r=dict(R=R,L=L,turns=n,first_gamma=G["first"][0],spent=O["spent"],word_bits=W["word_bits"],digest=digest((t,G,W,O)))
        if full:r.update(source=t,gamma=G,wallet=W,online=O)
        silent.append(r)
    for b,c,d,e in ((2,0,3,1),(3,0,4,2),(4,1,5,2),(3,2,3,3)):
        T=start(3,2**b*3**c);U,_=advance(T,1)
        X=cohort_motion(T,U,d,e,d,e);Y=cohort_motion(T,U,b+2,c+1,b+1,c+2)
        assert Y["motion"]["mergers"]+Y["motion"]["splits"]==0
        for title,C in (("fixed aperture",X),("co-moving aperture",Y)):
            R,S=C["R"],C["S"];P=tuple(F(1,R) for _ in range(R));Q=tuple(F(1,S) for _ in range(S));code=3
            while code<=max(R,S):code*=3
            geom=geometry_motion(STAR,STAR,((0,(0,)),(0,(1,))),((0,(0,)),(0,(1,))),code,code,P,Q)
            assert geom["entropy2_log_argument"]==F(S,R)
            r=dict(mode=title,root_precision=T.precision,aperture=(d,e) if title=="fixed aperture" else (b+2,c+1),
                   rank=(R,S),joint=C["joint"],shared=C["shared"],purities=C["motion"]["purities"],
                   merges=C["motion"]["mergers"],splits=C["motion"]["splits"],geometry_ratio=geom["entropy2_log_argument"],
                   digest=digest((C,geom)))
            if full:r.update(cohort=C,geometry=geom)
            cohorts.append(r)
    for u in (2,4,8,16,32,64):
        Q=predict_with_cache(start(1,2),2**u,0,64)
        assert Q["status"]=="valuation debt" and Q["clock"]==u//2
        fixed.append(dict(source=1,index_bits=u,certified_turns=Q["clock"],status=Q["status"]))
    G=gamma_rebase(128)
    r=dict(native=native,silent=silent,cohorts=cohorts,fixed_point_controls=fixed,
           raw_gamma=dict(rows=len(G["rebasing"]),digest=digest(G)))
    if full:r["raw_gamma_full"]=G
    return cv(r)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(json.dumps(run(a.full),sort_keys=True,indent=2))
