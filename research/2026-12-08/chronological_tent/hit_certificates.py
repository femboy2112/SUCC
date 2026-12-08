"""Decode actual even-lag census hits using a binary center and chronological carry."""
import hashlib
import json
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path


def kick(n):
    return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)


def residue(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def signature(m,h):
    v=(h & -h).bit_length()-1
    return 2*m + (m+1)-(m+1).bit_count() + v


def center_mod(n,m,Q):
    # Start an auxiliary two-tick recurrence at zero. Its mth forward
    # difference divided by 255^m is the center on the original fresh tape.
    v=0
    diff=0
    choose=1
    for j in range(m+1):
        diff += (-1 if (m-j)%2 else 1)*choose*v
        if j<m:
            i=n+2*j
            v=(256*v+16*residue(kick(i+1),Q)+residue(kick(i+2),Q))%Q
            choose=choose*(m-j)//(j+1)
    return diff*pow(255,-m,Q)%Q


def main():
    events=json.loads(Path(__file__).with_name("all_shell_tracking_receipt.json").read_text())["exact_selected_pairs"]
    wanted={t for e in events for t in e["clocks"]}
    state={}
    carries=[0]
    grids=[1]
    a=x=F(0)
    winding=0
    for i in range(1,max(wanted)+1):
        force=kick(i)
        old=a
        y=16*x+force
        winding=16*winding+y.__floor__()
        x=y%1
        H=lcm(grids[-1],3,2*i-1)
        k=(H*x).__floor__()
        a=x-F(k,H)
        c=H*(16*old+force-a)
        assert c.denominator==1
        carries.append(int(c))
        grids.append(H)
        if i in wanted:
            state[i]=(winding,a,k)
    records=[]
    for event in events:
        n,l=event["clocks"]
        h=l-n
        hn,H=grids[n],grids[l]
        wn,an,kn=state[n]
        wl,al,kl=state[l]
        raw_num=kl-(H//hn)*kn
        actual=raw_num%H
        w=wl-wn+(raw_num//H)
        d=(H//hn)*gcd(hn,16**h-1)
        N=H//d
        future=0
        for i in range(n+1,l+1):
            future=(16*(grids[i]//grids[i-1])*future+carries[i])%grids[i]
        odd=future%d
        assert actual%d == odd
        sha=hashlib.sha256(actual.to_bytes((actual.bit_length()+7)//8,"big")).hexdigest()
        rec={"clocks":[n,l],"numerator_bits":actual.bit_length(),
             "R_sha256_unsigned_big_endian":sha,"odd_modulus_bits":d.bit_length()}
        if h%2==0:
            m=1
            while (1 << (1+signature(m,h))) < N:
                m+=1
            kappa=signature(m,h)
            Q=1 << (1+kappa)
            g=(center_mod(n,m,Q)-center_mod(l,m,Q))%Q
            numeric=residue(F(1 << kappa)-w-al+an,Q)
            binary=H*(numeric+g)%Q
            rebuilt=odd+d*((binary-odd)*pow(d,-1,Q)%Q)
            assert d*Q>=H and rebuilt==actual
            # Opposite orientation of the independent fresh center, and a
            # one-bit error in the winding, must alter this recovered residue.
            assert H*(numeric-g)%Q != binary
            assert H*(numeric+g+1)%Q != binary
            rec.update(order=m,winding_bits=1+kappa,unique_R=True)
        g=(kick(n+1)-kick(l+1))/15
        dist=(F(actual,H)-g)%1
        dist=min(dist,1-dist)
        B=event["shell_starts"][0]
        scaled=dist * B**3*B.bit_length()/h
        assert 0<=scaled<=1
        rec["fraction_of_tube_radius_at_first_shell_floor_ppm"]=(10**6*scaled).__floor__()
        records.append(rec)
    print(json.dumps(records,indent=2))


if __name__ == "__main__":
    main()
