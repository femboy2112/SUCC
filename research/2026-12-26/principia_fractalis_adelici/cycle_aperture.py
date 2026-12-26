"""Prime-resolved rational cycle obstruction; exact arithmetic only."""
from fractions import Fraction as F
from itertools import product
from math import gcd
import fractal as f

def order(a,m):
    a%=m
    if gcd(a,m)!=1:raise ValueError("unit required")
    x=a;k=1
    while x!=1:x=x*a%m;k+=1
    return k

def fixed_data(w):
    n,A,C,_,_=f.mark(w);d=2**A-3**n
    if not n:raise ValueError("nonempty word")
    x=F(C,d)
    return n,A,C,d,x

def above_floor(w):
    """Independently step with reduced common denominator and exact valuations."""
    n,A,C,d,x=fixed_data(w)
    if x<=1:return False
    z=x.numerator;m=x.denominator
    for a in w:
        t=3*z+m
        if f.valuation(t)!=a:raise AssertionError("illegal rational word")
        z=t//2**a
        if z<=m:return False
    assert z==x.numerator
    return True

def cofinal_word(p,e):
    """Every prime power p^e, p>=5, has a witness in a reduced cycle denominator."""
    if p<5 or e<1:raise ValueError("prime p>=5 and positive depth required")
    mod=p**e
    k=order(2,mod);t=order(4*pow(3,-1,mod),mod)
    n=t*((3*k)//t+1)  # n>3k, so 2^(2n-k)>3^n
    u=(1,2)+(1,)*(k-1)+(2,)*(n-k-1)
    v=(2,1)+u[2:]
    assert len(u)==n and len(v)==n
    W=next(w for w in (u,v) if f.mark(w)[2]%p)
    n,A,C,d,x=fixed_data(W)
    assert d%mod==0 and C%p!=0 and x.denominator%mod==0
    assert above_floor(W)
    return W

def native_witness(w,p,max_rows=96):
    n,A,C,d,x=fixed_data(w)
    e=f.valuation(d,p)
    if not e:raise ValueError("prime absent in raw denominator")
    m=p**e
    for j,R,D,K,lanes in f._cc.talisman_rows(max_rows):
        if D%m:continue
        phase=f._cc.masked_report(R,C,m)
        residue=int(phase*m)
        assert residue==C%m
        return {'p':p,'depth':e,'source_row':j,'carry_residue':residue,'obstructs_integrality':bool(residue)}
    raise ValueError("native conductor not yet sufficient")

EXAMPLES={23:(1,1,1,1,1,3,4),29:(1,2,2,2,1,3,2,2,2),31:(1,)+(2,)*11}

def run():
    examples={}
    for p,w in EXAMPLES.items():
        n,A,C,d,x=fixed_data(w)
        assert above_floor(w) and x.denominator%p==0
        assert min(f.odd_factors(x.denominator))==p
        prev=[(j,B) for j in range(1,n) for B in range(j,2*j)
              if 2**B>3**j and (2**B-3**j)%p==0]
        assert not prev
        examples[str(p)]={'word':w,'n':n,'A':A,'C':str(C),'raw_d':str(d),'gcd':str(gcd(C,d)),
                          'fixed_point':str(x),'reduced_factors':f.odd_factors(x.denominator),
                          'native':native_witness(w,p)}
    assert not native_witness(EXAMPLES[29],23)['obstructs_integrality']
    cofinal=[]
    for p,e in product([5,7,11,13,17,19,23,29,31],[1,2]):
        w=cofinal_word(p,e);n,A,C,d,x=fixed_data(w)
        cofinal.append({'p':p,'requested_depth':e,'length':n,'A':A,
                        'reduced_depth':f.valuation(x.denominator,p),'carry_mod_p':C%p})
    banks=[(5,7,11,13,17,19),(5,7,11,13,17,19,23),
           (5,7,11,13,17,19,23,29),(5,7,11,13,17,19,23,29,31)]
    # Separate finite all-phase scan; count words, never assert distinct cycles.
    survivor=[0]*4;detected=0;scans={}
    for n in range(1,10):
        for w in product(range(1,5),repeat=n):
            x=f.periodic(w)
            if x.denominator==1 or not above_floor(w):continue
            detected+=1
            for i,bank in enumerate(banks):
                if all(x.denominator%p for p in bank):survivor[i]+=1
        if n in (7,9):scans[str(n)]={'above_floor_nonintegral_words':detected,'undetected_by_banks':survivor[:]}
    return {'minimal_prime_examples':examples,'cancelled_23_in_29_word':native_witness(EXAMPLES[29],23),
            'cofinal_witnesses':cofinal,'bounded_word_scans':scans}
if __name__=='__main__':
    import json
    print(json.dumps(run(),sort_keys=True,indent=2))
