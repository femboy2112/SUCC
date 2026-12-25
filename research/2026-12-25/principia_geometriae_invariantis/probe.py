"""Exact finite invariants of native marked Gamma holonomy; no physical calibration."""
from collections import Counter
from fractions import Fraction as F
from importlib.util import spec_from_file_location, module_from_spec
from math import gcd, lcm, prod
from pathlib import Path
import json, gzip, hashlib

path = Path(__file__).resolve().parents[1] / "principia_nexus_vacui/probe.py"
spec = spec_from_file_location("gi_nv", path)
NV = module_from_spec(spec); spec.loader.exec_module(NV)
B = 16


def decode_force(Q, q, primes, delta):
    """Input only oriented loops and marked CRT domain, not birth positions."""
    if len(delta) < 4 or Q != q*prod(primes) or gcd(B*(B-1), Q) != 1:
        raise ValueError("invalid aperture/domain")
    out = {}
    for p in primes:
        a = [0]
        for d in delta:
            a.append((a[-1] + B*B*pow(B-1, -1, p)*d) % p)
        mode, count = Counter(a).most_common(1)[0]
        if count != len(a)-2 or count <= len(a)//2:
            raise ValueError("not a two-hit word with strict zero majority")
        out[p] = [(v-mode) % p for v in a]
    crt = [NV.HA.crt([0]+[out[p][i] for p in primes], [q]+primes)
           for i in range(len(delta)+1)]
    if any((B-1)*pow(B,-2,Q)*(y-x)%Q != d%Q
           for x,y,d in zip(crt,crt[1:],delta)):
        raise ValueError("inconsistent old or fresh residue")
    return out, crt


def section_flux(q, m, w, carry, C=0):
    """Complete orbit class and constructive minimum disagreement with C."""
    u = [0]*q
    classes = []
    for orbit in NV.cycles(q,w):
        L = len(orbit); A = G = 0
        for d in orbit:
            A = (B*A+carry[d])%m; G = (B*G+1)%m
        g = gcd(1-pow(B,L,m),m)
        ob = (A-G*C)%g
        classes.append((orbit[0],L,g,A%g,ob))
        if not ob:
            u[orbit[0]] = next(x for x in range(m)
                               if ((1-pow(B,L,m))*x-A+G*C)%m == 0)
        for d,e in zip(orbit,orbit[1:]):
            u[e]=(B*u[d]+carry[d]-C)%m
    changed = [(carry[d]+B*u[d]-u[(B*d+w)%q])%m for d in range(q)]
    defect = sum(v!=C%m for v in changed)
    assert defect == sum(bool(r[-1]) for r in classes)
    return classes, defect, u, changed


def prime_section(p,a,w):
    q=p**a
    L=NV.order(p); v=1
    while pow(B,L,p**(v+1))==1: v+=1
    expected=max(0,a-v+1)*(p-1)*p**(v-1)//L
    carry=[((B*d+w)//q)%p for d in range(q)]
    classes, defect, u, changed=section_flux(q,p,w,carry)
    assert defect==expected
    assert all((r[2]==1 or pow(B,r[1],p)==1) for r in classes)
    return {"p":p,"a":a,"w":w,"valuation":v,"cycles":len(classes),
            "defect":defect,"modal_fraction":str(F(q-defect,q)),
            "classes":classes,"section":u,"sparse_carry":changed}


def charge_orbit_count(primes,L):
    """No enumeration of huge P: accumulate phi(d) grouped by order mod d."""
    hist = {1:1}
    for p in primes:
        o=NV.order(p); o//=gcd(o,L)
        h=Counter(hist)
        for d,n in hist.items(): h[lcm(d,o)]+=n*(p-1)
        hist=dict(h)
    assert sum(hist.values())==prod(primes)
    assert all(n%d==0 for d,n in hist.items())
    return sum(n//d for d,n in hist.items()),hist


def charge_orbits(P,L,steps=()):
    """Small finite gold standard: actual connectivity under shifts and dilation."""
    b=pow(B,L,P)
    seen=set(); out=[]
    for h in range(P):
        if h in seen:continue
        S={h}; todo=[h]
        while todo:
            x=todo.pop()
            for y in [b*x%P,*[(x+k)%P for k in steps],*[(x-k)%P for k in steps]]:
                if y not in S:S.add(y);todo.append(y)
        seen.update(S);out.append(sorted(S))
    return out


def resistance_bounds(p,delta,d):
    """Rational Fourier enclosure from 8||x||^2 <= 1-cos <= 20||x||^2."""
    def norm2(x):
        r=x%p
        return F(min(r,p-r)**2,p*p)
    den=10**12; lo=hi=0
    for h in range(1,p):
        s=sum((norm2(h*a) for a in delta),F(0))
        assert s>0
        n=norm2(h*d)
        lo+=(den*F(4,5)*n/s/p).__floor__()
        hi+=(den*5*n/s/p).__ceil__()
    return F(lo,den),F(hi,den)


def kernel_coeff(P,delta):
    c=Counter({0:F(len(delta))})
    for d in delta:
        c[d%P]-=F(1,2);c[-d%P]-=F(1,2)
    return {x:y for x,y in c.items() if y}


def resistance(P,delta,b):
    """Small exact rational grounded linear solve; b zero-sum dipole/vector."""
    assert sum(b)==0
    k=kernel_coeff(P,delta)
    A=[[k.get((x-y)%P,F(0)) for y in range(P-1)]+[F(b[x])]
       for x in range(P-1)]
    for i in range(P-1):
        row=next(j for j in range(i,P-1) if A[j][i])
        A[i],A[row]=A[row],A[i]
        v=A[i][i];A[i]=[x/v for x in A[i]]
        for j in range(P-1):
            if j!=i and A[j][i]:
                v=A[j][i];A[j]=[x-v*y for x,y in zip(A[j],A[i])]
    u=[row[-1] for row in A]+[F(0)]
    assert all(sum(k.get((x-y)%P,0)*u[y] for y in range(P))==b[x]
               for x in range(P))
    return sum(x*y for x,y in zip(b,u))


def native(K,j,t):
    n=NV.AP.Native(K,j+t)
    r=NV.history_receipt(K,j,t)
    q=r["old_q"]; c=r["joint_curvature"]; Q=int(c["Q"]); P=int(c["fresh_P"])
    D=int(r["D"]); delta=list(map(int,c["delta"]))
    profiles=r["birth_partition"]["profiles"]; ps=[v["p"] for v in profiles]
    word, crt=decode_force(Q,q,ps,delta)
    assert crt==[int(D*f)%Q for f in n.kicks[j:j+t]]
    births=[]
    for v in profiles:
        p=v["p"]; a=word[p]; scale=pow(D//p,-1,p)
        hits=[(j+i,a0*scale*pow(B,t-1-i,p)%p) for i,a0 in enumerate(a) if a0]
        assert hits==[(v["earlier"],-B*v["beta"]%p),(v["later"],v["beta"])]
        # independently check by raw rational primary, no use of marks as inputs to decoder
        assert [x*scale%p for x in a]==[NV.DLG.p_primary(f,p) for f in n.kicks[j:j+t]]
        sections=prime_section(p,1,n.w[j])
        bounds=resistance_bounds(p,delta,1)
        # Birth certificate pins the starting fresh residue to zero.
        reconstructed=[0]
        for a0 in a:reconstructed.append((B*reconstructed[-1]-a0)%p)
        assert reconstructed==[int(D*x)%p for x in n.om[j:j+t+1]]
        births.append({"p":p,"two_hits":hits,"decoded_residues":a,
                       "decoded_anchored_states":reconstructed,
                       "lift_defect":sections["defect"],
                       "modal_fraction":sections["modal_fraction"],
                       "cycle_classes":sections["classes"],
                       "unit_dipole_R_bounds":list(map(str,bounds))})
        # True convolution projects exactly through every prime quotient.
        parent=Counter()
        for x,v0 in kernel_coeff(P,delta).items():parent[x%p]+=v0
        assert {x:y for x,y in parent.items() if y}==kernel_coeff(p,delta)
    lengths=Counter(map(len,NV.cycles(q,0)))
    parallel=[]
    for L,num in sorted(lengths.items()):
        dim,h=charge_orbit_count(ps,L)
        parallel.append({"old_length":L,"old_orbits":num,"parallel_dimension_each":str(dim),
                         "character_order_hist_size":len(h),
                         "character_order_hist_sha256":hashlib.sha256(json.dumps(sorted(h.items()),separators=(",",":")).encode()).hexdigest(),
                         "prime_orders":[[p,NV.order(p)] for p in ps]})
    return {"K":K,"j":j,"t":t,"D":str(D),"q":q,"P":str(P),"Q":str(Q),
            "raw":r["raw"],"gamma":r["gamma"],"winding":r["decks"],"edges":r["edges"],
            "raw_forces":[str(f) for f in n.kicks[j:j+t]],
            "oriented_loops":list(map(str,delta)),"decoded_crt":list(map(str,crt)),
            "births":births,"old_cycle_lengths":dict(lengths),"parallel":parallel,
            "marked_algebra_complex_dimension":str(sum(num*(L*P)**2 for L,num in lengths.items())),
            "translation_twirl_dimension":str(P*sum(num*L*L for L,num in lengths.items())),
            "relative_matrix_algebra_dimension":str(P*P)}


def wrong_seed():
    r=NV.DLG.exact_force_lock(1,64,13,96)
    n=NV.AP.Native(1,77)
    assert list(map(F,r["shared_forces"]))==n.kicks[64:77]
    assert FCAP(r["literal_raw"])!=FCAP(r["locked_raw"])
    return r


def FCAP(raw):return [F(x).__floor__() for x in raw]


def main():
    receipts=[native(*v) for v in ((1,64,13),(2,122,17),(1,495,12),(3,171,23),
                                  (3,200,16))]
    control=wrong_seed()
    full={"scope":"exact finite marked operator receipts; no physical/normality theorem",
          "native":receipts,"wrong_seed":control}
    dest=Path(__file__).parent
    data=json.dumps(full,sort_keys=True,indent=2).encode()+b"\n"
    (dest/"receipt.json.gz").write_bytes(gzip.compress(data,mtime=0))
    summary={"windows":[{"K":r["K"],"j":r["j"],"t":r["t"],"q":r["q"],"P":r["P"],
                        "fresh_primes":len(r["births"]),
                        "parallel_dimensions":[[x["old_length"],x["old_orbits"],x["parallel_dimension_each"]] for x in r["parallel"]],
                        "relative_matrix_algebra_dimension":r["relative_matrix_algebra_dimension"]}
                        for r in receipts],
             "decoded_prime_packets":sum(len(r["births"]) for r in receipts),
             "exact_prime_quotient_intertwining_checks":sum(len(r["births"]) for r in receipts),
             "anchored_fresh_histories":sum(len(r["births"]) for r in receipts),
             "wrong_seed_same_forces":True}
    (dest/"RESULTS.json").write_text(json.dumps(summary,sort_keys=True,indent=2)+"\n")
    print(json.dumps(summary,indent=2))


if __name__=="__main__":main()
