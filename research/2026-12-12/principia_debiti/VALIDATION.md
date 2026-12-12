# DEBITI validation receipt

Executed the exact standalone JavaScript BigInt function run() in the connected execution runtime before committing the script. Output:
~~~
{"counts":{"loans":6141,"neutral":4763,"future":4094,"ledger":40940,"rescue":602,"frequency":12,"delay":117,"controls":2144},"total":58813,"rescue":[{"m":0,"a":2,"seedBits":1,"seed":"1"},{"m":1,"a":4,"seedBits":2,"seed":"3"},{"m":2,"a":10,"seedBits":8,"seed":"151"},{"m":3,"a":28,"seedBits":25,"seed":"26512143"},{"m":4,"a":82,"seedBits":79,"seed":null},{"m":5,"a":244,"seedBits":240,"seed":null},{"m":6,"a":730,"seedBits":725,"seed":null}]}
~~~
The same function source was committed as probe.js, with a Node console wrapper. Re-fetched content from commit 75fe3f1b2665b552a5f5cef514872ecc90f5a448 was exactly equal to the committed string; blob c1c291c0f6b6f3e50462ba1d26bb30d01e3971fc. Run with node probe.js. This is an executed V8/BigInt check, not a separately executed Node CLI test.

Coverage: every odd seed 3 through 4095, actual maximal a=1 and a=2 runs, 12-step authenticated future tag and 20-step weighted affine ledger; direct repayment to all odd ternary-unit endpoints <=49 for m=0..6 using exhaustive finite unit-group search; exact residue count for full one-step clearance m=1..12; terminating loan-plus-neutral delayed examples for m=1..3,r=0..5; Mersenne next-step formulas m=1..64. Counts are grouped assertions, not independent witnesses or proof by extrapolation.

Independent local Python stdlib replay actually executed (different implementation, direct ordinary odd/even iteration and brute seed search):
~~~python
def accelerated(n):
    n = 3*n+1; a=0
    while n%2==0: n//=2; a+=1
    return n,a
mins={}
for x in range(3,20000,2):
    n=x; m=0
    while True:
        y,a=accelerated(n)
        if a!=1: break
        n=y;m+=1
    if m and y==1 and m not in mins: mins[m]=(x,a)
assert mins[1]==(3,4) and mins[2]==(151,10) and 3 not in mins
for m in range(1,7):
    e=3**m
    assert (2**e+1)%3**(m+1)==0
    x=2**(m+1)*((2**e+1)//3**(m+1))-1
    for _ in range(m):
        assert x%2==1
        t=3*x+1
        assert t%4==2
        x=t//2
    assert 3*x+1==2**(e+1)
print('PASS independent Python: brute minimum direct rescue through 19,999; ordinary-step witnesses m=1..6')
print(mins)
~~~
Actual output:
~~~
PASS independent Python: brute minimum direct rescue through 19,999; ordinary-step witnesses m=1..6
{1: (3, 4), 2: (151, 10)}
~~~
The absence of m=3 in that finite range is a calibration, not its proof of minimality; the primitive-root argument in DE-03 provides the exact general proof. Independent implementation is not an independent proof referee.

Current local git ls-remote https://github.com/femboy2112/SUCC.git refs/heads/main failed DNS ("Could not resolve host: github.com"). Connector verified main 129234acb83f00ba3f25647b67b89bcedcc143a2 and read AGENTS.md; no local full checkout. Required repository-wide tests, provenance, observer/ordinal probes, Lean and hosted CI unverified. No manual CI dispatch. Read-only donors pinned in README.md; no imported theorem files or core paths changed. No claim of universal Collatz or physical energy transfer.
