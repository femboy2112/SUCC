# LEXICOGRAPHIAE validation receipt

Executed exact standalone V8 BigInt function before committing the same function source as probe.js. Actual result:
~~~
{"counts":{"decoder":65536,"return":247788,"inverse":38919,"affine":65536,"density":9892,"controls":21845},"total":449516}
~~~
Re-fetched probe.js at 61057734042ac6ca647022a0707928c1037b086d; exact source-string equality verified, Git blob 061ec0bd41496c9e8a3494a47962d33e22c1484c. The Node wrapper is supplied for replay; this run was in the connected V8 execution runtime, not a separate Node CLI run.

Coverage: all k=0..32767, exact radix-four decoder, literal return and transport formula, affine progression step, nonpositive-debt descent control; every z=0..4095 with all candidate loan lengths and first three permitted a values per candidate; exact reference mixture on every residue modulo 3^q for q=1..8, including central unresolved tail and exact depth-law masses. All BigInt arithmetic is exact. Counts include grouped checks, not independent witnesses or proof by sampling.

Independent local Python implementation executed:
~~~python
from collections import Counter
from fractions import Fraction

def step(x):
    y=3*x+1;a=0
    while y%2==0: y//=2;a+=1
    return y,a

def ret(k):
    y,a=step(4*k+1);z=y;m=0
    while z%4==3:
        z,b=step(z);assert b==1;m+=1
    return (z-1)//4,a,m

def val3(w):
    h=0
    while w%3==0:w//=3;h+=1
    return h,w
N=2**16
hist=Counter()
for k in range(N):
    z,a,m=ret(k)
    h,u=val3(2*z+1)
    assert m<h or (m==h and u%3==(-1)**h%3)
    assert (m==h)==(a%2==0)
    hist[h]+=1
for a in range(2,8):
    for m in range(5):
        D=2**(a+m)
        ks=[k for k in range(D) if ret(k)[1:]==(a,m)]
        assert len(ks)==1
        k=ks[0];z=ret(k)[0]
        assert ret(k+D)==(z+3**(m+1),a,m)
print('PASS independent Python:',N,'literal return blocks and 30 exhaustive branch cylinders')
print('depth empirical vs exact limiting law (reference seed ensemble):')
for h in range(6):
    print(h, round(hist[h]/N,8), str(Fraction(1,2**h)-Fraction(2,3**(h+1))))
~~~
Actual output:
~~~
PASS independent Python: 65536 literal return blocks and 30 exhaustive branch cylinders
depth empirical vs exact limiting law (reference seed ensemble):
0 0.33334351 1/3
1 0.27774048 5/18
2 0.17599487 19/108
3 0.1002655 65/648
4 0.05432129 211/3888
5 0.02844238 665/23328
~~~
Rounded empirical values are diagnostics; exact branch and inverse assertions use integer arithmetic. This is a reference seed ensemble, not a single selected long orbit, and the limiting distribution is proved analytically in LX-04. Independent implementation is not independent theorem review.

A local git ls-remote attempt then failed DNS (github.com could not resolve; exit 128). Connector reads/writes succeeded. Full repository checkout, AGENTS.md required repository-wide suite, provenance, observer/ordinal probes, Lean and hosted CI remain unverified. No manual CI dispatch. Parent #901 pinned 9466d1aa70f846a7516a40ed924a78825615f122. Additive child, no core/archive/main/ledger edits or merge. Universal Collatz remains open.
