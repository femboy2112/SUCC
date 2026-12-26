from circulation_probe import *
from math import ceil
q=F(3,4)
total=gamma_entries=aliases=mutations=crosses=0
seeds=[3,7,15,23,27,29,31,53,97,871,6171,837799,2**20-1]
for seed in seeds:
    s,ld,seg=run(seed,cap=2)
    Q=[F(1)]+[r['Q'] for r in ld]
    E=[F(0)]+[r['L']-r['Q'] for r in ld]
    inp=[F(0)]+[u-v for u,v in zip(Q,Q[1:])]
    G=lambda a,v:f._cc.order(F(a),q,v)
    half=G(F(1,2),inp)
    assert G(1,inp)==E
    assert G(F(1,2),half)==E
    assert G(-1,E)==inp
    assert G(F(-1,2),half)==inp
    gamma_entries+=len(inp)*4
    prev=F()
    for r in ld:
        a=r['a']; bound=3*prev+4
        k=1
        while 2**k<bound:k+=1
        assert (a>=k)==(r['z']<=0)
        if prev>0 and r['z']<=0:
            assert a>=3;crosses+=1
        # Mutate the selected letter, retaining exactly the same source marks.
        mutated= a+1 if a==1 else a-1
        x=r['x'];b=a+1;s=r['src3']
        report={2:(x%2**b,b),3:(x%3**s,s)}
        try:f.local_transport((mutated,),report,b,s)
        except ValueError:mutations+=1
        else:raise AssertionError('wrong valuation accepted')
        # Remove all odd p>=5 from the reconstructed target aperture.
        raw={p:v for p,v in r['raw'].items() if p in [2,3]}
        try:
            y=f.fold_interval(*f.fold_report(raw),*r['newI'])
            assert y==r['y']
        except ValueError:aliases+=1
        prev=r['z'];total+=1
print('Gamma rational entries',gamma_entries,'wrong letters rejected',mutations,'odd-bank removal guard rejects',aliases,'positive-to-nonpositive crosses',crosses,'total marks',total)
# Test arbitrary order of 1- and 2-depth words; full negative control.
for n in range(1,11):
    import itertools
    for word in itertools.product((1,2),repeat=n):
        assert f.defect(word)>=0
        assert (f.defect(word)>0)==(1 in word)
print('all 2046 two-letter words checked; positive E iff a=1 present')
# Isolated cohort, predeclared contiguous seeds not in exploratory examples.
count=steps=bank_more=0
for seed in range(101,301,2):
    if seed in seeds: continue
    full,ld,_=run(seed)
    window,ld2,_=run(seed,cap=2)
    assert [r['y'] for r in ld]==[r['y'] for r in ld2]
    assert [r['E'] for r in ld]==[r['E'] for r in ld2]
    count+=1;steps+=full['steps'];bank_more+=window['native_row']>full['native_row']
print('holdout',count,steps,'more admission',bank_more)
