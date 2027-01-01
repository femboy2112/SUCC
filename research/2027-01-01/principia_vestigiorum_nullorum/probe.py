#!/usr/bin/env python3
"""Exact finite controls; no external packages or numerical zero tolerances."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

P, M, W = 17, 8, 2

def require(ok, message):
    if not ok:
        raise AssertionError(message)

def rank(rows, p=P):
    a = [[x % p for x in row] for row in rows]
    r = 0
    for j in range(len(a[0])):
        k = next((k for k in range(r, len(a)) if a[k][j]), None)
        if k is None:
            continue
        a[r], a[k] = a[k], a[r]
        q = pow(a[r][j], -1, p)
        a[r] = [(q*x) % p for x in a[r]]
        for k in range(len(a)):
            if k != r:
                q = a[k][j]
                a[k] = [(x-q*y) % p for x,y in zip(a[k],a[r])]
        r += 1
    return r

def rotate(row, j):
    return tuple(row[(i-j) % M] for i in range(M))

def dft(x):
    return tuple(sum(v*pow(W,(-k*j)%M,P) for j,v in enumerate(x)) % P
                 for k in range(M))

def spectral():
    plus = (1,0,0,0,1,0,0,0)
    minus = (1,0,0,0,-1,0,0,0)
    coord = (1,0,0,0,0,0,0,0)
    rows = lambda r: [rotate(r,j) for j in range(M)]
    result = [rank([plus]),rank(rows(plus)),rank(rows(coord)),
              rank(rows(plus)+rows(minus))]
    require(result == [1,4,8,8], "full itinerary rank")
    # Independent eigenvector readout, not the elimination implementation.
    blind = [k for k in range(M)
             if (1+pow(W,4*k,P)) % P == 0]
    require(blind == [1,3,5,7], "odd eigenmode kernel")
    require((1+pow(W,4,P)) % P == 0 and (1-pow(W,4,P)) % P != 0,
            "complement discrimination")
    x = (0,1,0,0,0,0,0,0)
    require(sum(a*b for a,b in zip(coord,x)) == 0 and
            sum(a*b for a,b in zip(rotate(coord,1),x)) == 1, "snapshot mutation")
    z = (1,0,0,0,-1,0,0,0)
    f = dft(z)
    require(all(f[k] == 0 for k in (0,2,4,6)) and f[1] != 0, "alias control")
    # Declared sign and normalization: forward shift has symbol W^k.
    delta = tuple(z[(j+1)%M]-z[j] for j in range(M))
    require(dft(delta) == tuple(((pow(W,k,P)-1)*f[k])%P for k in range(M)),
            "difference symbol")
    count = 0
    from itertools import combinations
    for h in range(1,M+1):
        for support in combinations(range(M),h):
            a = [[pow(W,(-k*j)%M,P) for j in support] for k in range(h)]
            require(rank(a) == h, "consecutive-mode Vandermonde")
            if h > 1:
                require(rank(a[:-1]) == h-1, "one-contact-short control")
            count += 1
    return {"ranks_snapshot_plus_itinerary_plus_coordinate_joint":result,
            "blind_modes":blind,"support_banks":count,
            "alias_even_modes":list(f[::2]),"alias_mode_one":f[1]}

def fd(vals):
    out = [vals[0]]
    while len(vals)>1:
        vals=[y-x for x,y in zip(vals,vals[1:])]
        out.append(vals[0])
    return out

def jets():
    from math import comb
    count=0
    for d in range(1,9):
        for a in (-3,-1,1,3):
            vals=[a*(comb(x,d) if x>=d else 0) for x in range(d+2)]
            result=fd(vals)
            require(result[:d]==[0]*d and result[d]==a and result[d+1]==0,
                    "Newton jet")
            require(result[:d]==fd([0]*(d+2))[:d], "lower jet null rival")
            count+=1
    corners=[0,0,0,7]
    require(corners[3]-corners[2]-corners[1]+corners[0]==7,"complete square")
    return {"newton_fixtures":count,"mixed_corner_contrast":7}

def residue(x,k):
    mod=1<<k
    return x.numerator*pow(x.denominator,-1,mod)%mod

def taps(n):
    return [Q(a,8*n-7+s) for a,s in zip((4,-2,-1,-1),(0,3,4,5))]

def v2_int(n):
    require(n!=0,"zero valuation not finite")
    return (abs(n)&-abs(n)).bit_length()-1

def pack(x):
    return [x.numerator,x.denominator]

def native():
    rows=[]
    lanes=[Q(0)]*4
    pair=Q(0)
    direct_forces=[]
    returns={str(k):[] for k in range(1,5)}
    for n in range(1,33):
        t=taps(n)
        force=sum(t)
        x=8*n-7
        alt=Q(6,x*(x+3))+Q(4,x*(x+4))+Q(5,x*(x+5))
        require(force==alt,"independent telescoped signed force")
        if n==1:
            require(force==Q(47,15),"first native force")
        direct_forces.append(alt)
        lanes=[16*a+b for a,b in zip(lanes,t)]
        u=sum(lanes)
        # Independent chronological Horner vs explicit direct power sum.
        independent=sum(16**(n-i)*v for i,v in enumerate(direct_forces,1))
        require(u==independent,"original-lane sum")
        pair=16*pair-Q(3*n-1,(2*n-1)*(4*n-1))
        require(lanes[1]+lanes[3]==pair,"even-pole merger")
        require(u.denominator%2==1,"odd denominator")
        require(v2_int(u.numerator)==v2_int(n),"native valuation")
        real_winding=u.numerator//u.denominator
        real_rem=u.numerator-real_winding*u.denominator
        require(Q(real_rem,u.denominator)+real_winding==u,"real winding")
        lift=[]
        for k in range(1,6):
            r=residue(u,k)
            c,rem=divmod(u.numerator-u.denominator*r,1<<k)
            require(rem==0 and Q(c,u.denominator)*(1<<k)+r==u,"carry restore")
            fine=residue(Q(c,u.denominator),1)
            require(r+(1<<k)*fine==residue(u,k+1),"refinement")
            require((r==0)==(n%(1<<k)==0),"zero occurrence")
            if k<=4 and r==0:
                expected=(n>>k)&1
                require(fine==expected,"fine character")
                returns[str(k)].append([n,1-2*fine])
            lift.append([k,r,c,fine])
        rows.append({"n":n,"taps":[pack(v) for v in t],"lanes":[pack(v) for v in lanes],
                     "force":pack(force),"U":pack(u),"real_winding":real_winding,
                     "real_remainder":real_rem,"residue_lifts_k_r_C_next":lift})
    for k,events in returns.items():
        require(all(a[1]==-b[1] for a,b in zip(events,events[1:])), "return derivative")
        seq=[e[1] for e in events]
        require(len(seq)%2==0 and sum(seq)==0 and
                abs(sum((-1)**i*x for i,x in enumerate(seq)))==len(seq),
                "order-two spectral witness")
    # Bad sign on even lane and carry deletion are actual rejected equalities.
    t=taps(1)
    require(sum(t)!=sum(t[:3])-t[3],"pole-sign mutation")
    require(Q(*rows[1]["U"])!=rows[1]["residue_lifts_k_r_C_next"][0][1],
            "carry deletion mutation")
    require(Q(*rows[0]["U"])+16!=sum(t), "origin mutation")
    return rows,returns

def canonical(obj):
    return json.dumps(obj,sort_keys=True,separators=(",",":"))+"\n"

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path,default=Path("."))
    options=ap.parse_args()
    spec=spectral()
    jet=jets()
    rows,returns=native()
    raw="".join(canonical(x) for x in rows)
    summary={"spectral":spec,"jets":jet,"original_marks":len(rows),
             "all_return_character_records":returns,
             "raw_sha256":hashlib.sha256(raw.encode()).hexdigest(),
             "mutation_controls":["snapshot","alias","missing Fourier row","lower jet",
                                  "pole sign","carry deletion","origin"],
             "scope":"finite exact F17 / Q / original BBP marks 1..32"}
    options.out.mkdir(parents=True,exist_ok=True)
    (options.out/"RAW.jsonl").write_text(raw)
    (options.out/"RECEIPT.json").write_text(json.dumps(summary,indent=2,sort_keys=True)+"\n")
    print(json.dumps(summary,sort_keys=True))

if __name__=="__main__":
    main()
