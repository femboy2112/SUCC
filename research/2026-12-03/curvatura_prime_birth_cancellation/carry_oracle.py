"""Full-shell prime-primary congruences for the actual signed two-tent sum."""
from math import prod
from probe import source_small, primes, block_partition, gap, tent_sum
import json


def orient_counts(xs,D,K):
    counts=[]
    for x in xs:
        s=0
        for y in xs:
            t=(x-y)%D
            if 2*t>D: t-=D
            if 0<K*abs(t)<D: s+=1 if t>0 else -1
        counts.append(s)
    assert sum(counts)==0
    return counts


def crt(pairs):
    x=0; M=1
    for a,p in pairs:
        x+=M*((a-x)*pow(M,-1,p)%p); M*=p
    return x,M


def run():
    rows=[]; checks=0
    for B in (32,64,128,256):
        d=16; D,u,v=source_small(B,d); ps=primes(8*(2*B+d))
        for p in (1,4):
            b=16**p; I=list(range(B,2*B,p)); xs=[v[n] for n in I]
            s=orient_counts(xs,D,2); t=orient_counts(xs,D,2*b)
            S0=tent_sum(xs,D,2); S1=tent_sum(xs,D,2*b); S=b*S1-S0
            assert S>=0
            residues=[]; nonzero=0
            for j,k,l in block_partition(B,p,d,ps):
                if l is None: continue
                assert D%l==0 and D%(l*l)!=0
                inv=pow(D//l,-1,l); alpha=[x*inv%l for x in xs]
                assert all(z==0 for z in alpha[:j]) and all(z!=0 for z in alpha[j:])
                m0=-4*sum(a*z for a,z in zip(alpha,s))%l
                m1=-4*b*sum(a*z for a,z in zip(alpha,t))%l
                assert S0*inv%l==m0 and S1*inv%l==m1
                m=(b*m1-m0)%l
                assert S*inv%l==m
                residues.append((m*(D//l)%l,l)); nonzero+=m!=0; checks+=1
            rho,P=crt(residues)
            assert S%P==rho and D%P==0
            q=(S-rho)//P
            assert S==rho+P*q and 0<=q<=(b-1)*len(xs)**2*(D//P)
            rows.append(dict(B=B,p=p,prime_constraints=len(residues),nonzero_gap_residues=nonzero,prime_product_bits=P.bit_length(),complement_bits=(D//P).bit_length(),carry_quotient_bits=q.bit_length()))
    return dict(full_shell_prime_checks=checks,rows=rows)


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,separators=(',',':')))
