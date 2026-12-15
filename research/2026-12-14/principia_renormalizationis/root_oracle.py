"""Independent literal accelerated oracle; standard library only."""
from collections import defaultdict
from pathlib import Path
import hashlib,json

def C(x):
    x=3*x+1
    while x%2==0:x//=2
    return x

def run():
    H=131071
    fibers=[defaultdict(list) for _ in range(3)]
    for n in range(3,H+1,6):
        y=n
        for d in range(3):
            y=C(y);fibers[d][y].append(n)
    # Independent bounded forward enumeration on fresh endpoint slab.
    # Finite cap on source is respected: no unbounded conclusion here.
    def inverse(y,d,lane):
        if not d:
            if y%3==0 and (not lane or y%4==3):yield y
            return
        # Independent height cutoff: any source <=H has each preceding
        # state <=(3/2)^j*(H+1)-1. A conservative integer bound suffices.
        bound=2**(d-1)*(H+1)
        a=1
        while (2**a*y-1)//3<=bound:
            z=2**a*y-1
            if z%3==0:
                yield from inverse(z//3,d-1,lane)
            a+=1
    counts=[]
    for d in range(1,4):
        count=0
        for y in range(4097,8192,2):
            if y%3==0:continue
            for lane in (False,True):
                exp=min((n for n in fibers[d-1].get(y,[]) if not lane or n%4==3),default=None)
                got=min((n for n in inverse(y,d,lane) if n<=H),default=None)
                assert got==exp,(d,y,lane,got,exp)
                count+=1
        counts.append([d,count])
    # Independently inspect exact depth-h witnesses at small h using
    # literal forward replay and direct modular search (no inverse cap).
    witnesses=[]
    for h in range(1,5):
        B=3**h; A=2**h; modulus=B*B
        t=next(t for t in range(modulus) if (A*((pow(4,t+1,3*modulus)-1)//3)-(B-A))%modulus==0)
        while A*((4**(t+1)-1)//3)<=B-A:t+=modulus
        y=(4**(t+1)-1)//3;n=(A*y-B+A)//B
        assert n%3**h==0 and n%4==3
        z=n
        for _ in range(h):
            assert (3*z+1)%4==2
            z=C(z)
        assert z==y and y>1 and C(y)==1
        witnesses.append([h,t,n.bit_length()])
    return dict(height=H,counts=counts,witnesses=witnesses)

if __name__=='__main__':
    b=Path(__file__).read_bytes();print(json.dumps(dict(blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(),**run()),indent=2))
