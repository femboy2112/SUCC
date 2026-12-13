# FOLIORUM validation receipt

Actual standalone V8 BigInt run of probe() before committing its identical function source:
~~~
{"counts":{"sibling":16384,"leaf":16384,"normalization":1407,"lift":26260,"compiler":47372,"grammar":862,"controls":69},"total":108738}
~~~
Re-fetched probe.js at 78b8dccac7295d8fa16f31758078b518b8f4f510, exact source-string equality, Git blob 04f114f0a2fd29176949b64ec477535b760a5476. Supplied Node wrapper for replay; this was a V8 execution, not separate Node CLI execution. Coverage: all positive odd seeds below 8192, sibling/leaf normalizations and single lane compilation; full residues mod3^q q=1..7 at four seeds; all words of length 1..4 on valuations 1..4, five seeds and three ternary precision settings; finite inverse grammar with certificate replay; illegal inverse control. Counts are grouped assertions, not independent witnesses. No stochastic estimate or inference of universal coverage.

Independent local Python executed a literal forward-step implementation and direct modular search (not the JS lift):
~~~
from itertools import product
def C(x):
    x=3*x+1
    while x%2==0:x//=2
    return x
count=0
for n in range(1,8192,2):
    y=n
    for r in range(9):
        if y%9==5:break
        y=4*y+1
    else:raise AssertionError
    z=(2*y-1)//3
    assert z%12==3
    assert C(z)==y and C(y)==C(n)
    count+=1
print('PASS independent Python direct nine-step search:',count,'seeds')
count=0
for length in range(1,4):
    for word in product((1,2,3), repeat=length):
        for seed in (1,7,27):
            for target in range(3):
                y=seed
                for r in range(3**(length+1)):
                    z=y
                    for a in reversed(word):
                        z=(1<<a)*z-1
                        if z%3:break
                        z//=3
                    else:
                        if z%3==target:break
                    y=4*y+1
                else:raise AssertionError
                assert z>0 and z%2 and z%3==target
                for a in word:
                    v=3*z+1
                    assert v%(1<<a)==0 and v%(1<<(a+1))!=0
                    z=v>>a
                assert z==y and C(y)==C(seed)
                count+=1
print('PASS independent Python backward compiler:',count,'word-target-seed cases')
~~~
Actual output:
~~~
PASS independent Python direct nine-step search: 4096 seeds
PASS independent Python backward compiler: 351 word-target-seed cases
~~~
Distinct implementations corroborate finite identities only, not an independent referee of the proofs. Infinite quantifiers follow from the analytic proofs, not testing.

Attempted local git ls-remote https://github.com/femboy2112/SUCC.git refs/heads/main with five-second timeout and terminal prompts disabled; actual output:
~~~
fatal: unable to access 'https://github.com/femboy2112/SUCC.git/': Could not resolve host: github.com
git_exit=128
~~~
No full checkout; repository-wide unittest/provenance/observer/ordinal/Lean/hosted CI remain unverified. No manual workflow dispatch. Parent #902 pinned c9373234bcbed980f3d80acade034da0d74b614a. No existing-file, canonical ledger, archive or main modification. Collatz remains open.
