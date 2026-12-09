"""Exact BBP grouped-CRT digit vertices; finite entropy diagnostics, not a proof of normality."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd, lcm, log2, isqrt
import json

B_LIST = (64, 127, 256, 511, 1024, 2048, 4096)
BANKS = ((3, 5), (3, 5, 7, 11, 13))
LANES = ((1, 60), (4, -30), (5, -15), (6, -15))
counts = Counter()


def forcing(n):
    ds = [8*n-8+j for j, _ in LANES]
    d = lcm(*ds)
    a = sum(w*(d//v) for (_, w), v in zip(LANES, ds))
    g = gcd(a, d)
    return a//g, d//g


def source():
    a, D, K, x = 0, 1, 1, 0
    birth = [0]
    snaps, history = {}, []
    wanted = {2*B+1 for B in B_LIST}
    for n in range(1, max(wanted)+1):
        c,d = forcing(n)
        assert d % 2 == 1
        DD = lcm(D,d); m = DD//D; ell = 16*m
        inj = c*(DD//d); KK = K*ell
        a = ell*a+inj; x = (ell*x+inj)%KK
        assert x == a%KK
        counts['source_steps'] += 1
        if m > 1:
            assert gcd(inj,m) == 1
            counts['odd_births'] += 1
        birth.append(birth[-1]+int(m>1))
        if n <= 96:
            history.append((n,DD,KK,inj,x,F(a,DD),F(c,d)))
        D,K = DD,KK
        if n in wanted:
            g = gcd(a,D); snaps[n] = (a//g,D//g,D)
    return snaps,birth,history


def path_checks(hist):
    for N in (1,2,5,9,16,32,64,96):
        _,_,K,_,x,R,_ = hist[N-1]
        for h in (-7,-1,1,2,15,31):
            k0 = h*16**(N//2)%K; k=k0; phase=0
            for j in range(N-1,-1,-1):
                _,_,Kj,c,_,_,_ = hist[j]
                phase += k*c*(K//Kj)
                if j: k %= hist[j-1][2]
            assert (phase-k0*x)%K == 0
            counts['backward_charge_paths'] += 1
        for hs in ((1,2,-3),(-4,0,7),(3,-2,5)):
            js = (1,max(1,N//2),N)
            H = sum(h*16**j for h,j in zip(hs,js))
            visible = sum(h*hist[j-1][5] for h,j in zip(hs,js))
            tail = sum(h*sum((hist[k-1][6]/16**(k-j) for k in range(j+1,N+1)),F(0)) for h,j in zip(hs,js))
            assert H*R/16**N-visible == tail
            counts['retarded_insertions'] += 1


def inv(a,m):
    return pow(a,-1,m) if m>1 else 0


def bank_factor(q,bank):
    Q=1
    for p in bank:
        z=q
        while z%p==0: Q*=p; z//=p
    return Q


def split(a,q,Q,S):
    E=q//Q; C=a*inv(E,Q)%Q; U=a*inv(Q,E)%E
    lift=a-C*E-U*Q
    assert lift%q==0
    z=lift//q; w=(z+C*inv(Q,S))%S
    assert w==(a*inv(q,S)-U*inv(E,S))%S
    counts['grouped_crt']+=1
    return Q,E,C,U,z,w


def tape(s,B,N,birth):
    Q,E,C,U,z,w=s; r=C; prevF=0; prevZ=C%Q; prevA=C; iz=inv(16,Q)
    out={L:[] for L in (1,2,3)}; zz=z*Q+C
    for t in range(1,B+1):
        d=1<<(4*t); r=r*iz%Q; f=w%d; zn=(r*d+f*Q)%(d*Q)
        assert zn==zz%(Q*d)
        assert 16*r%Q==prevA and f%(d//16)==prevF and zn%(Q*d//16)==prevZ
        counts['phase_vertices']+=1; counts['radix_checks']+=3
        for L in out:
            M=16**L; A=M*r//Q; Fd=M*f//d; Z=M*zn//(Q*d)
            carry=((M*r%Q)*d+(M*f%d)*Q)//(d*Q)
            assert carry in (0,1) and Z==(A+Fd+carry)%M
            counts['carry_vertices']+=1
            if t>=L:
                assert Z==(z%d)//(d//M)
                counts['visible_integer_digits']+=1
            n=N-t
            good=t>=L and birth[n+L]==birth[n]
            out[L].append((t,A,Fd,Z,good))
            counts['clock_masks']+=1
        prevA,prevF,prevZ=r,f,zn
    return out


def entropy(c,n):
    return -sum((v/n)*log2(v/n) for v in c.values())


def h2(p):
    return -p*log2(p)-(1-p)*log2(1-p) if 0<p<1 else 0.0


def stats(rows,L,J,good=False):
    groups=defaultdict(list); M=16**L
    for t,a,f,z,g in rows:
        if not good or g: groups[t%J].append((a,f,z))
    n=sum(map(len,groups.values()))
    if not n: return None
    ha=hf=hz=haf=0.0; tn=0
    for rs in groups.values():
        k=len(rs); w=k/n
        A=Counter(a for a,_,_ in rs); Fd=Counter(f for _,f,_ in rs); Z=Counter(z for _,_,z in rs); AF=Counter((a,f) for a,f,_ in rs)
        ha+=w*entropy(A,k); hf+=w*entropy(Fd,k); hz+=w*entropy(Z,k); haf+=w*entropy(AF,k)
        tn+=sum(abs(M*v-k) for v in A.values())+(M-len(A))*k
    tv=tn/(2*n*M); mi=ha+hf-haf
    assert mi+1e-8>=ha-hz-1 and -1e-8<=mi<=min(ha,hf)+1e-8
    assert ha+1e-8>=log2(M)-tv*log2(M-1)-h2(tv)
    counts['entropy_ledgers']+=1
    return dict(n=n,tv=round(tv,9),tv_num=tn,tv_den=2*n*M,primary_bits_per_digit=round(ha/L,9),visible_bits_per_digit=round(hz/L,9),mutual_bits_per_digit=round(mi/L,9),lower_bits_per_digit=round(max(0,ha-hz-1)/L,9))


def reference_fibers():
    for M in (2,4,16,32,64):
        for Fd in (1,3,5,9):
            for E in (1,3,5,7,11,15,25,81,127):
                if gcd(Fd,E)!=1: continue
                for r0 in (0,Fd-1):
                    c=Counter((r0+Fd*j)*inv(Fd*E,M)%M for j in range(E))
                    assert len(c)==min(M,E)
                    assert all(c[s] in (E//M,(E+M-1)//M) for s in range(M))
                    counts['reference_fibers']+=1


def main():
    snaps,birth,hist=source(); path_checks(hist); reference_fibers(); data=[]
    for B in B_LIST:
        N=2*B+1; S=16**B; a,q,D=snaps[N]
        Q3=bank_factor(q,(3,)); Q5=bank_factor(q,(5,))
        for h in range(1,isqrt(isqrt(B**3))+1):
            q3=Q3//gcd(Q3,h); q5=Q5//gcd(Q5,h)
            assert q3*q5*h>=Q3*Q5
            counts['harmonic_product']+=1
            for d in (1,3,5,15,B//3,B-1):
                q3d=q3//gcd(q3,pow(16,d,q3)-1); q5d=q5//gcd(q5,pow(16,d,q5)-1)
                assert 15*d*h*q3d*q5d>=Q3*Q5
                counts['lag_product']+=1
        for bank in BANKS:
            Q=bank_factor(q,bank); s=split(a,q,Q,S); rec=tape(s,B,N,birth)
            lock=None
            if s[1]>16**N*B**2:
                mult=16**N*Q; aa=a-(a//mult)*mult
                assert 0<=aa*B**2<q
                v=split(aa,q,Q,S)
                assert v[2]==s[2] and (aa-a)%S==0
                lock=tape(v,B,N,birth); counts['same_envelope_aliases']+=1
            for L in rec:
                if lock:
                    assert all(x[1]==y[1] and x[4]==y[4] for x,y in zip(rec[L],lock[L]))
                row=dict(B=B,bank=bank,L=L,births=birth[2*B]-birth[B],birth_free=sum(x[4] for x in rec[L]),alias=bool(lock),labels=[])
                for J in sorted({1,4,16,isqrt(B)}):
                    row['labels'].append(dict(J=J,actual=stats(rec[L],L,J),birth_free=stats(rec[L],L,J,True),lock=stats(lock[L],L,J) if lock else None,lock_birth_free=stats(lock[L],L,J,True) if lock else None))
                data.append(row)
    print(json.dumps(dict(schema=1,counts=counts,data=data,notes='All integer and Fraction assertions exact; TV counts rational; entropy values and Fannes/entropy inequality replays floating diagnostics. Alias changes only the seed and preserves the common envelope, bank, and binary register. No asymptotic claim inferred from finite values.'),indent=2))


if __name__=='__main__':
    main()
