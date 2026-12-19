import re,sys,os,collections
roots={'frob934':'/home/claude/wt/frob934','tip973':'/home/claude/wt/tip973','gram944':'/home/claude/wt/gram944'}
pk=[('frob934','2026-12-16',x) for x in 'activationis_multiclock assimilatio_frobenii causalis_variationalis frobenii_scaling_site hodge_paritatis observatoris_volumetrici pisot_adelici renormalisationis_multiclock routing_rigidity stress_transport'.split()]
pk+=[('frob934','2026-12-17',x) for x in 'triadis_adjoint periodi_causalis numerorum_causalium metricae_causalis memoriae_causalis filorum_causalium campi_virtualis automatorum_causalium rigiditatis_adjunctae'.split()]
pk+=[('tip973','2026-12-17',x) for x in 'triadis_adjunctae texturae_arithmeticae campi_gaussiani transportus_weil_bbp fibri_nullius rigiditatis_transversae actionis_stressus quanti_causalis rigiditatis_reciprocae tenacitatis'.split()]
pk+=[('gram944','2026-12-17','grammatica')]
pat=re.compile(r'\b([A-Z][A-Z0-9]{0,6})-(\d{1,3}[A-Z]?)\b')
main=set(open('/home/claude/scratch/A1/main_bare_prefixes.txt').read().split())
allp=collections.defaultdict(set)
for r,dt,n in pk:
    d=f"{roots[r]}/research/{dt}/principia_{n}"
    c=collections.Counter()
    for f in os.listdir(d):
        if f.endswith(('.md',)):
            for m in pat.finditer(open(os.path.join(d,f)).read()): c[m.group(1)]+=1
    top=[p for p,k in c.most_common() if k>=3][:8]
    for p in top: allp[p].add(n)
    print(n, top, 'MAINCOLL:',[p for p in top if p in main])
print()
for p,s in sorted(allp.items()):
    if len(s)>1: print('SHARED',p,sorted(s))
