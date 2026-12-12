"""Independent exact finite replay; no network or non-stdlib dependencies."""
from math import gcd
from fractions import Fraction
from itertools import product

B, G = 73728, 64
N = (B + G) // 4
lo = 0
for j in range(1, N + 1):
    scale = 1 << (B + G - 4*j)
    lo += sum((a*scale)//(8*j-k) for a,k in ((4,7),(-2,4),(-1,3),(-1,2)))
prefix = lo >> G
assert prefix == (lo + 4*N + 1) >> G
assert hex(prefix)[-32:] == '867353fe74b23e08214d19143cd01bbd'
actual = [int(x,16) for x in f'{prefix:0{B//4}x}']
# Different rational implementation: one combined rational coefficient per clock.
u, d = 0, 1
raw = []
for i in range(len(actual)):
    raw.append(16*u//d)
    n = i+1
    a = 120*n*n-89*n+16
    b = (2*n-1)*(4*n-1)*(8*n-7)*(8*n-3)
    g = gcd(d,b)
    u = (16*u*(b//g) + a*(d//g)) % (d*(b//g))
    d *= b//g
assert actual[16:] == raw[16:]
# Independent winding formula from trailing run lengths (after both symbols seen).
def winding(word):
    last = None
    run = 0
    out = []
    for bit in word:
        h = 1 if run % 2 == 0 else -1
        out.append((1-2*bit)*h)
        run = run+1 if bit==last else 1
        last = bit
    return out

def corr(d,J):
    total=0
    for i in range(len(d)-max(J)):
        v=1
        for j in J: v*=d[i+j]
        total+=v
    return total

Jsets=[(0,),(0,1),(0,2),(0,1,2),(0,3,7),(0,1,3,7),(0,7,11,19,23)]
# Reconstruct dense-error control via exact fractions only over the needed digits.
pattern = [7]*32
for i in range(8): pattern += [i+1]+[0]*(1024+i*13)+[15]
pattern += [9]*32+[1]
num=int(''.join(format(x,'x') for x in pattern),16);den=16**len(pattern)
mut=[]
for i,digit in enumerate(pattern):
    t=(i+1)**2
    assert 16*num//den==digit
    mut.append(16*((num*t-den)%(den*t))//(den*t))
    num=16*num%den
x,y=pattern[32:-2],mut[32:-2]
# Match the JS interval precisely: start 32, length total-34.
assert len(x)==8603
errors=[a!=b for a,b in zip(x,y)]
assert sum(errors)==8520 and sum(a and (i==0 or not errors[i-1]) for i,a in enumerate(errors))==8
bits=lambda a:[(v>>k)&1 for v in a for k in (3,2,1,0)]
p,q=winding(bits(x)),winding(bits(y))
diffs=[abs(corr(p,J)-corr(q,J)) for J in Jsets]
assert diffs==[0,16,28,4,38,86,20]
# Direct rational finite difference check of the inverse multiplier sensitivity.
def vp(n):
    n=abs(n);assert n;return (n&-n).bit_length()-1
checks=0
for m in range(1,7):
    for word in product((0,1),repeat=m):
        if not any(word):continue
        ell=word.index(1)
        def phi(a):
            s=0;v=Fraction(0)
            for j,e in enumerate(word):
                if e:s+=1;v-=Fraction(2**j,a**s)
            return v
        for a,b in ((1,3),(3,7),(5,13),(3,19)):
            r=phi(a)-phi(b)
            assert vp(r.numerator)-vp(r.denominator)==ell+vp(a-b)
            checks+=1
print({'certified_bits':B,'bbp_terms':N,'raw_states':len(raw),'raw_differences_from_clock_16':sum(a!=b for a,b in zip(actual[16:],raw[16:])),'hostile_bad':sum(errors),'hostile_diffs':diffs,'parameter_checks':checks})
