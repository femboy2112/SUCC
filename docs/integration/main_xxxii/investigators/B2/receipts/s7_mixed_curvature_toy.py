# B2: hostile toys for the MR-04 mixed curvature M(r,q) (per bank coordinate gamma; the bank multiplies by |Gamma_L|).
# Labels obey the MR-01 isometry (label = i, i.e. v2(Z(i)-Z(j))=v2(i-j)); blocks = genuine prime-birth blocks
# (block starts at t=B and each t in (B,2B) with 2t-1 prime); integer amplitudes -> exact Fractions.
from fractions import Fraction as F
import sys
B=int(sys.argv[1]) if len(sys.argv)>1 else 96
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
starts=[B]+[t for t in range(B+1,2*B) if isprime(2*t-1)]
blk={}
bi=0
for t in range(B,2*B):
    if bi+1<len(starts) and t>=starts[bi+1]: bi+=1
    blk[t-B]=bi
Dspan=bi+1; MB=max(sum(1 for i in blk if blk[i]==k) for k in range(Dspan))
def energy(amp,r,q):
    # amp: list over i of (arm label isometry=i) amplitudes for two arms [(+arm amp, -arm amp)]
    tot=0
    for a in range(-r+1,Dspan):
        bins={}
        for i in range(B):
            if a<=blk[i]<a+r:
                k=i%(2**q)
                bins[k]=bins.get(k,0)+amp[i]
        tot+=sum(v*v for v in bins.values())
    return F(tot,r*B*B)
def table(amp,name):
    qs=7; rs=[1]
    while rs[-1]<Dspan: rs.append(2*rs[-1])
    rs.append(2*rs[-1])
    Uc={(r,q):energy(amp,r,q) for r in rs for q in range(qs+1)}
    M=lambda r,q: Uc[(2*r,q)]-Uc[(r,q)]-Uc[(2*r,q+1)]+Uc[(r,q+1)]
    J=len(rs)-2
    E=2*Uc[(rs[J+1],0)]-Uc[(rs[J],0)]
    S=sum(amp)
    cells=[(rs[j],q,M(rs[j],q)) for j in range(J+1) for q in range(qs)]
    pos=max(c[2] for c in cells); neg=min(c[2] for c in cells)
    tel=sum(sum(M(rs[j],q) for j in range(J))+2*M(rs[J],q) for q in range(qs))
    corners=Uc[(rs[0],0)]+(2*Uc[(2*rs[J],qs)]-Uc[(rs[J],qs)])-Uc[(rs[0],qs)]
    occ_ok=all(Uc[(r,q)]<=2*min(F(r*MB,B),F(1,2**q)+F(1,B)) for (r,q) in Uc)  # one 'atom' per edge here: bound 2*min(..)? see note
    print(f"[{name}] B={B} D_B={Dspan} M_B={MB} E=|S|^2/B^2={float(F(S*S,B*B)):.4f} (2U(2r,0)-U(r,0)={float(E):.4f}) "
          f"tel+corners={float(tel+corners):.4f} max cell={float(pos):.4f} min cell={float(neg):.4f}")
    return cells
# 1. decoupled observer (MR-05 style): every signed amplitude +1 (one atom per edge for simplicity)
table([1]*B,'decoupled all +1')
# 2. parity-alternating signs: total cancels (E small) but sibling cells are large and positive
table([1 if i%2==0 else -1 for i in range(B)],'parity alternating')
# 3. mod-8 pattern: cancellation only visible at binary depth 3
table([1 if (i%8)<4 else -1 for i in range(B)],'mod-8 blocks')
