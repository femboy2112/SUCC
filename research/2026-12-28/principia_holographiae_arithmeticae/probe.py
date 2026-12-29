"""Fresh exact boundary, resolution-projection and native carry holdouts."""
import argparse,hashlib,json,sys
from dataclasses import fields,is_dataclass
from fractions import Fraction as F
from random import Random
from observational_succ.talisman_holography import (
    boundary,power_sum,moments,pascal_report,power_to_pascal,recover_power,gamma_rebase,
    native_boundary,word_fiber,native_word_fiber,prouhet,exact_projection,projection_energy,
    integer_power,birth_taylor_error,rank_dual,native_resolution,
)
from observational_succ.talisman_activation import alias_safe_age,power_age,tail_intervals,quantized_intervals
from observational_succ.talisman_overlap import Overlap,certified_bank,aperture
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_history import seam_control,history
from observational_succ.talisman_realization import realize,completion_seam_control
from observational_succ.talisman_memory import completed_words
from observational_succ.talisman_pascal_growth import native_pair
from observational_succ.talisman_logarithm import log_transport

if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)

def digest(x):
    """Canonical typed binary digest; large carried integers never stringify."""
    h=hashlib.sha256()
    def blob(tag,b):
        h.update(tag);h.update(len(b).to_bytes(8,"big"));h.update(b)
    def visit(v):
        if v is None:h.update(b"0")
        elif isinstance(v,bool):h.update(b"T" if v else b"F")
        elif isinstance(v,int):blob(b"-" if v<0 else b"+",abs(v).to_bytes((abs(v).bit_length()+7)//8,"big"))
        elif isinstance(v,F):h.update(b"R");visit(v.numerator);visit(v.denominator)
        elif isinstance(v,str):blob(b"S",v.encode())
        elif is_dataclass(v):
            h.update(b"C");visit(type(v).__name__);visit(tuple((f.name,getattr(v,f.name)) for f in fields(v)))
        elif isinstance(v,dict):
            h.update(b"D");visit(tuple(sorted(v.items(),key=lambda x:str(x[0]))))
        elif isinstance(v,(list,tuple)):
            h.update(b"L");h.update(len(v).to_bytes(8,"big"))
            for w in v:visit(w)
        else:raise TypeError(type(v))
    visit(x);return h.hexdigest()

def unpack(x):
    if is_dataclass(x):return {f.name:unpack(getattr(x,f.name)) for f in fields(x)}
    if isinstance(x,dict):return {str(k):unpack(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [unpack(v) for v in x]
    return x

def pure(B,K,full):
    L=integer_power(B,9,20);base,marks=tail_intervals(B,B,0,4)
    regimes=[]
    for name,t in (("slow",power_age(B,41,20)),("alias_safe",alias_safe_age(B,K))):
        q=quantized_intervals(tuple((16**t*a,16**t*b) for a,b in base))
        rows=[]
        for k in range(1,K+1):
            r=projection_energy(q,k,L,2,4096);debt=birth_taylor_error(B,t,k,L)
            assert 1-r[1]<=debt
            rows.append((k,r,debt))
        result={"name":name,"age":t,"rank":rows[0][1][3],
                "leakage_upper":sum((min(1-r[1][0],r[2]) for r in rows),F(0)),
                "analytic":sum((r[2] for r in rows),F(0)),
                "generic_dual":F(K*rows[0][1][3],B),
                "digest":digest(rows)}
        if full:result["marks"]=unpack(rows)
        regimes.append(result)
    r={"B":B,"K":K,"L":L,"prescribed_aperture":aperture(B),"regimes":regimes,"tail_digest":digest(marks)}
    if full:r["tails"]=unpack(marks)
    return r

def native(X,full):
    print("native",X,file=sys.stderr,flush=True)
    o=Overlap.replay(certified_bank(X));B=o.start;N=B;K=4;d=2;L=integer_power(B,9,20)
    ages=(("slow",power_age(B,41,20)),("alias_safe",alias_safe_age(B,K)))
    tmax=max(t for _,t in ages)
    assert B+N-1+tmax<=o.end
    actual=source_states(o);lock=literal_force_lock(o,16,N-1+tmax)
    seam,idx=seam_control(o);cs=completion_seam_control(o,d);cases={};refs={}
    for name,tape in (("literal",actual),("wrong_entry",lock.scaled),("primary_seam",seam),("completion_seam",cs)):
        rc=realize(o,d,scaled=tape);mt=completed_words(o,d,scaled=tape);H=history(o,d,scaled=tape)
        assert (rc.completed.integer,rc.completed.completed,rc.completed.carry)==(mt.integer,mt.completed,mt.carry)
        assert bool(rc.origin[1][0])==(name!="literal") and not any(rc.origin[1][1:])
        if name=="primary_seam":assert idx in H.seam_starts
        if name=="completion_seam":assert rc.completed.carry[0]==1
        boundary_rows=tuple(native_boundary(o,B+i,h,c,scaled=tape) for i,h,c in ((0,9,3),(5,13,7),(17,7,0)))
        fiber=[]
        for n,h,wd in ((B,0,1),(B,5,2),(B+11,17,4)):
            f,z,e=native_word_fiber(o,n,h,wd,scaled=tape)
            assert f.kernel==1 and f.count>0 and o.D%2==1
            fiber.append((f,z,e))
        records=[];summary=[]
        for label,t in ages:
            A=native_resolution(o,B,N,t,K,L,scaled=tape,grid=2048)
            if label not in refs:refs[label]=(A["relative_energy"],A["trace"])
            assert refs[label]==(A["relative_energy"],A["trace"])
            projected=tuple((k,w[0],w[1],z[0],z[1],e,l,bound) for k,w,z,e,l,bound in A["bound"][1])
            if name=="wrong_entry":assert A["actual_energy"][0]>F(9*K,10)
            words=[]
            for r in A["rows"]:
                n=r.n+t;lo,hi=r.completed;w=mt.completed[n-o.start]
                a=(16**d*lo).__floor__();b=(16**d*hi).__floor__()
                assert any(v%16**d==w for v in range(a,b+1))
                words.append((n,a,b,w,mt.carry[n-o.start]))
            records.append((label,A,tuple(words)))
            summary.append({"label":label,"age":t,"relative":A["relative_energy"][:2],
                "actual":A["actual_energy"][:2],"resolved_origin":(sum((r[1] for r in projected),F(0)),sum((r[2] for r in projected),F(0))),
                "birth_leakage":sum((r[6] for r in projected),F(0)),"analytic_leakage":sum((r[5] for r in projected),F(0)),
                "generic_projected":K*A["trace"][2],"rank":A["trace"][0],"bound":A["bound"][0],
                "modes":projected})
        raw={"resolution":records,"boundary_rows":boundary_rows,"word_fibers":fiber,
             "RC":rc,"MT":mt,"history":H,"LE":tuple(log_transport(o,H,j,scaled=tape) for j in range(d)),
             "pair":tuple(native_pair(o,B,h,tape) for h in (1,3,tmax)),"tape":tape,"taps":o.taps,
             "bank":(o.D,o.Q,o.L,o.ports)}
        cases[name]={"origin_nonzero":bool(rc.origin[1][0]),"completion_changes":sum(bool(c) for c in rc.completed.carry),
                     "fiber_counts":[(f.h,f.M,f.kernel,f.count,f.images,f.word) for f,_,_ in fiber],
                     "regimes":summary,"digest":digest(raw)}
        if full:cases[name]["marks"]=unpack(raw)
    return {"X":X,"B":B,"N":N,"L":L,"K":K,"overlap":o.N,"word_depth":d,
            "prescribed_aperture":aperture(X),"bank":[p.p for p in o.ports],"cases":cases}

def main():
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    rng=Random(291208);boundary_rows=[];fiber=[];hidden=[]
    for m in (5,9,17,29,37):
        w=tuple(F(rng.randrange(-50,51),rng.randrange(2,31)) for j in range(m))
        z=moments(w,m-1);pr=power_to_pascal(z);assert pr==pascal_report(w) and recover_power(z)==w
        R=gamma_rebase(w,m//2,7)
        sums=tuple((k,power_sum(k,3,10**12+m)) for k in range(11))
        assert all(power_sum(k,3,10**12+m)-power_sum(k,3,10**12+m-1)==(10**12+m-1)**k for k in range(11))
        boundary_rows.append((m,w,z,pr,R,sums))
    for D,Q in ((144,9),(245,7),(275,5),(592,37),(625,5)):
        for h in (0,1,3,9):
            b=Q-1;force=rng.randrange(-D,D);M=16
            fs=tuple(word_fiber(D,Q,b,h,force,M,j) for j in range(M))
            assert sum(f.count for f in fs)==D//Q
            for f in fs:
                assert f.count==sum(M*((16**h*z+force)%D)//D==f.word for z in range(b,D,Q))
            fiber.append((D,Q,h,force,fs))
    for d in (1,2,3,5):
        w=prouhet(d);N=len(w);P=exact_projection(w,(0,)*N,N,d)
        Z=exact_projection(tuple(x*x for x in w),(0,)*N,N,d)
        assert P[0]==0 and Z[0]==1
        hidden.append((d,w,P,Z,sum(x*16**(N-1-j) for j,x in enumerate(w))))
    out={"boundary_holdouts":len(boundary_rows),"boundary_digest":digest(boundary_rows),
         "fiber_holdouts":len(fiber),"fiber_digest":digest(fiber),"hidden_controls":len(hidden),"hidden_digest":digest(hidden),
         "pure":[pure(B,K,a.full) for B,K in ((263,4),(1031,8),(2053,12))],
         "native":[native(X,a.full) for X in (1232,1712,2304)]}
    if a.full:out.update(boundary=unpack(boundary_rows),fiber=unpack(fiber),hidden=unpack(hidden))
    print(json.dumps(unpack(out),sort_keys=True,indent=2,default=str))

if __name__=="__main__":main()
