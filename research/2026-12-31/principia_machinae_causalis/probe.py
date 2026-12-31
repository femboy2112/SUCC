"""Deterministic exact bumper, Gamma compiler and marked suspension replay."""
import argparse,json,sys
from dataclasses import asdict,is_dataclass
from hashlib import sha256
from itertools import product
from collections import Counter
sys.set_int_max_str_digits(0)
from observational_succ.talisman_causal_machine import *
from observational_succ.talisman_spectral_relaxation import silent_parameter

def cv(x):
    if isinstance(x,F):return str(x)
    if is_dataclass(x):return cv(asdict(x))
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [cv(v) for v in x]
    return x
def digest(x):return sha256(json.dumps(cv(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()
def brief(T):
    return dict(turns=T["gamma"]["n"],terminal=T["source"]["states"][-1]["x"],merger=T["merger"],
                transitions=T["transitions"],forms=T["chiral_matrix"],boundary=T["chiral_boundary"],
                area=T["area"],exposure=T["exposure"],stopped=T["stopped_exposure"],
                recharge=T["recharge"],loss=T["loss"],ratio=T["primitive_ratio"],
                blocks=tuple((B["start"],B["end"],B["kind"],B["form"],B["exit"],B["complete"]) for B in T["blocks"]),
                digest=digest(T))
def run(full):
    native=[];delayed=[];returns=[];families=[];aliases=[];silent=[];scans=[];words=[]
    for x,n in [(x,n) for x,n in product((1,3,27,233,703,6171),(12,32))]+[(10087,64),(99991,128),(837799,128),(670617279,128)]:
        T=machine(x,n);Z=block_zappa(T,18)
        r=dict(seed=x,**brief(T),zappa=dict(spectra=Z["spectra"],forms=Z["form_spectra"],digest=digest(Z)))
        if full:r.update(history=T,rz=Z)
        native.append(r)
    for k,l,m in ((1,1,4),(1,2,8),(2,3,12),(1,1,24),(4,5,8)):
        D=delayed_discharge(k,l,m);R=D["return_prefix"]
        r=dict(k=k,l=l,m=m,seed=D["seed"],first=D["first"],status=R["status"],turns=R["turns"],target=R["target"],certificate=D["certificate"],digest=digest(D))
        if full:r["history"]=D
        delayed.append(r)
    for x,cap in ((5,8),(13,8),(29,8),(45,8),(61,8),(101,8),(109,4),(10085,12),(29,1)):
        R=bumper_return(x,cap)
        r=dict(seed=x,cap=cap,status=R["status"],target=R["target"],**brief(R["machine"]))
        if full:r["history"]=R
        returns.append(r)
    for k,l,ex,shift in product((1,2,4,8,16),(0,1,2,5,8),("A","D"),(0,2)):
        if l==0 and ex=="A":continue
        R=av_source(k,l,ex,shift);Q=av_return(R["seed"])
        assert Q["target"]==R["target"]==check_word(R["seed"],R["gamma"]["word"])[-1]
        r=dict(k=k,l=l,exit=ex,seed=R["seed"],target=R["target"],growth=R["growth"],digest=digest((R,Q)))
        if full:r["history"]=(R,Q)
        families.append(r)
    for x,n,M in ((27,12,6),(703,24,12),(6171,32,18),(10087,32,30),(837799,64,18)):
        A=alias(x,n,M,3);T=machine(x,n);U=machine(A["alias"],n)
        Z=block_zappa(T,M);W=block_zappa(U,M)
        assert T["gamma"]==U["gamma"] and T["chiral_matrix"]==U["chiral_matrix"]
        assert Z["spectra"]==W["spectra"] and Z["native"]["reports"]==W["native"]["reports"]
        r=dict(seed=x,lifted=A["alias"],turns=n,modulus=M,same_gamma=True,same_reports=True,
               exposure=(T["exposure"],U["exposure"]),digest=digest((T,U,Z,W)))
        if full:r.update(history=(T,U),zappa=(Z,W))
        aliases.append(r)
    for k in (4,5,8):
        L=silent_parameter(k);x=2**(L+1)-1;n=L+2+k;T=machine(x,n)
        row=next(r for r in T["source"]["source"]["source"]["edges"] if r[0]==L+1)
        assert row[14]==k
        r=dict(R=k,L=L,pulse=row[14],**brief(T))
        if full:r["history"]=T
        silent.append(r)
    ec=Counter();fc=Counter()
    for x in range(1,8192,2):
        p=macro_plan(x);z=x;w=[]
        if sector(x) in ("A","V"):
            while sector(z)==sector(x):
                a,z=odd_arrow(z);w.append(a)
        else:
            a,z=odd_arrow(z);w.append(a)
        assert tuple(w)==p["word"] and z==p["target"]
        ec[p["exit"]]+=1;fc[chiral_sector(x)]+=1
        scans.append(p)
    for n in range(1,6):
        for w in product((1,2,3,4),repeat=n):
            G=gamma_word(w);C=cylinder(G);x=C["residue"]
            # Independent direct chronological carry sum, rather than recurrence.
            assert G["C"]==sum(3**(n-i-1)*2**sum(w[:i]) for i in range(n))
            assert decode_gamma(n,G["A"],G["C"])==w
            check_word(x,w);check_word(x+C["modulus"],w)
            for i in range(n-1):adjacent_swap(w,i)
            words.append(dict(gamma=G,cylinder=C))
    out=dict(native=native,delayed=delayed,returns=returns,families=families,aliases=aliases,silent=silent,
             scan=dict(count=len(scans),exits=dict(ec),forms=dict(fc),digest=digest(scans)),
             words=dict(count=len(words),digest=digest(words)),
             noncommuting=dict(AV=gamma_word((1,1,2)),VA=gamma_word((2,1,1)),
                               native_AV=check_word(7,(1,1,2)),native_VA=check_word(9,(2,1,1))))
    if full:out.update(scan_full=scans,words_full=words)
    return cv(out)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(json.dumps(run(a.full),sort_keys=True,indent=2))
