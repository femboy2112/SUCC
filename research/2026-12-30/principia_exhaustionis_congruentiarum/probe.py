"""Replay exact native and marked same-force EC atlas. --full streams marks."""
import argparse,json,sys,hashlib
from dataclasses import fields,is_dataclass
from fractions import Fraction as F
from math import floor
from collections import Counter
from observational_succ.talisman_congruence_exhaustion import *
from observational_succ.talisman_transcendence import conductor_tower
from observational_succ.talisman_chronological import verify_tower
from observational_succ.talisman_overlap import certified_bank,prime

if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)

def encode(x):
    if isinstance(x,F):return ("fraction",hex(x.numerator),hex(x.denominator))
    if is_dataclass(x):return (type(x).__name__,tuple((f.name,encode(getattr(x,f.name))) for f in fields(x)))
    if type(x) is int:return ("integer",hex(x))
    if isinstance(x,(tuple,list)):return tuple(map(encode,x))
    if isinstance(x,dict):return {k:encode(v) for k,v in x.items()}
    if type(x) in (bool,str) or x is None:return x
    raise TypeError(type(x))

def digest(rows,full=False,kind=""):
    h=hashlib.sha256()
    for x in rows:
        v=json.dumps(encode(x),sort_keys=True,separators=(",",":")).encode()
        h.update(len(v).to_bytes(8,"big"));h.update(v)
        if full:print(json.dumps([kind,encode(x)],separators=(",",":")),file=sys.stdout)
    return h.hexdigest()

def carry_rows(T,W):
    a=W[0]
    yield (a.clock,a.D,a.scaled,a.quotient,a.remainder,a.residue)
    for b in W[1:]:
        t=T[b.clock]
        c,r=divmod(16*t.ratio*a.remainder+a.M*t.increment,b.D)
        assert b.quotient==16*a.quotient+c and b.remainder==r
        assert b.scaled==16*t.ratio*a.scaled+t.increment
        yield (b.clock,t.ratio,t.increment,c,b.quotient,r,b.residue)
        a=b

def completion_rows(T,W,shift=F(0)):
    B=W[0].clock;R=T[2*B+8];M=W[0].M
    # Completed shifted branch at descendant depth; same exact force.
    a=R.scaled+shift.numerator*(R.D//shift.denominator)*16**(R.n-B)
    cap=source_tail_budget(R.n)
    for w in W:
        v=16**(R.n-w.clock);D=R.D*v
        q,r=divmod(M*a,D)
        assert (D-r)*cap.denominator > M*R.D*cap.numerator
        assert q-w.quotient in (0,1)
        yield (w.clock,q,r,D,q-w.quotient)

def one(T,m,full):
    B,L,K=epoch(m);M=word_aperture(K);H=(M.bit_length()-1)//4
    bank=certified_bank(4*B)
    D,E,S,P,Q=native_fiber(T,B,K,L,bank)
    bound=exceptional_grid_bound(B,L,M,S)
    x,k,err,caps,locked=lock_entry(T,B,S,M)
    assert (D*x)%E==0 and x%1!=0
    print("epoch",B,L,K,M,"bank",len(bank),"reserve bits",S.bit_length(),file=sys.stderr,flush=True)
    results={}
    native=translated_words(T,B,M)
    for name,W,shift in (("native",native,F(0)),("anchored_lock",locked,x)):
        marks=collision_counts(W,L,H)
        # Independently count all pairs, not just same-word occurrence lists.
        brute=sum(a.residue==b.residue for i in range(0,B,L) for a in W[i:i+L] for b in W[i:i+L])
        assert brute==marks["total"]
        carr=digest(carry_rows(T,W),full,name+"_carry")
        comp=list(completion_rows(T,W,shift));completed_sq=sum(sum(n*n for n in Counter(c[1]%M for c in comp[i:i+L]).values()) for i in range(0,B,L))
        assert marks["total"]<=2*completed_sq and completed_sq<=2*marks["total"]
        row=dict(total=marks["total"],short=marks["short"],long=marks["long"],
                 charge=str(marks["charge"]),long_charge=str(marks["long_charge"]),
                 max_occupancy=max(n for c in marks["cells"] for _,n in c[1]),
                 completion_carries=sum(c[-1] for c in comp),completed_sq=completed_sq,
                 carry_digest=carr,completion_digest=digest(comp,full,name+"_completion"),
                 histogram_digest=digest(marks["cells"],full,name+"_cells"),
                 pair_digest=digest(marks["pairs"],full,name+"_pairs"))
        if name=="native":
            fresh=0;count=0;hh=hashlib.sha256()
            primes={b:8*b-3 for b in range(B+1,2*B) if prime(8*b-3)}
            for a,b,_,short in marks["pairs"]:
                if short:continue
                found=False
                for birth in range(a+1,b+1):
                    if birth in primes and primes[birth]>4*b:
                        mark=fresh_prime_mark(W[a-B],W[b-B],primes[birth],birth)
                        val=json.dumps(encode((a,b,mark)),separators=(",",":")).encode()
                        hh.update(len(val).to_bytes(8,"big"));hh.update(val)
                        if full:print(json.dumps(["fresh_prime",encode((a,b,mark))]))
                        count+=1;found=True
                fresh+=found
            row.update(fresh_pairs=fresh,fresh_marks=count,fresh_digest=hh.hexdigest())
        else:assert marks["charge"]==M and all(w.residue==M-1 for w in W)
        results[name]=row
    return dict(B=B,L=L,K=K,M=M,H=H,bank_count=len(bank),anchor_count=len(late_anchors(T,B,K,L)),
                D_bits=D.bit_length(),E_bits=E.bit_length(),S_bits=S.bit_length(),
                grid_atoms_bits=bound["atom_bound"].bit_length(),local_atoms_bits=bound["local_atom_bound"].bit_length(),haar_bound=str(bound["haar"]),
                typical_charge_bound=str(bound["charge"]),grid_discrepancy_bits=S.bit_length()-bound["atom_bound"].bit_length(),
                lock_margin=True,lock_digest=digest((D,E,S,P,Q,bank,x,k,err,caps),full,"fiber"),
                results=results)

def toy(full):
    R=(Readout(0,F(-3,7),16),Readout(1,F(19,13),16),Readout(2,F(-23,17),16))
    edges=((0,1),(1,2));pred=lambda s:s[0]==s[1]==s[2]
    v,n,rows,atoms=interval_census(R,pred,65537,F(2,19))
    assert v==separated_probability(R,edges)==F(1,256)
    assert n==sum(pred(tuple(r.label(F(2,19)+F(j,65537)) for r in R)) for j in range(65537))
    return dict(measure=str(v),grid_count=n,grid_size=65537,atoms=atoms,digest=digest(rows,full,"toy_atoms"))

def main():
    p=argparse.ArgumentParser();p.add_argument("--scales",nargs="+",type=int,default=[12,13]);p.add_argument("--full",action="store_true");args=p.parse_args()
    T=conductor_tower(2*2**max(args.scales)+10)
    assert verify_tower(T)
    print("tower checked",len(T),file=sys.stderr,flush=True)
    rows=dict(scales=[one(T,m,args.full) for m in args.scales],toy=toy(args.full),
              tower_digest=digest(T,args.full,"native_tower"))
    print(json.dumps(rows,sort_keys=True,indent=2),file=sys.stderr if args.full else sys.stdout)
if __name__=="__main__":main()
