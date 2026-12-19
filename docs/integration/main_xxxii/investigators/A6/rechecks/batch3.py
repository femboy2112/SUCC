import sys; sys.path.insert(0,'/home/claude/scratch/A6')
from lib import *
FR='docs/PI_NORMALITY_FRONTIER.md'
cl=[]
cl.append(C('transductionis_bbp:TD-04','research/2026-12-12/principia_transductionis_bbp/README.md','theorem',
 "(pi^2 a_E/2) J(mu-m) <= Delta_E(mu) <= min(1, sqrt2 pi sqrt(E J(mu-m))), a_E=min(1/2,sqrt(E/2)), J=sum_{h!=0}|mu^(h)|^2/(2pi^2h^2); hence pi normal <=> J(mu_B-m)->0 <=> Delta_E(mu_B)->0 for one (every) E>0.",
 'PROVED LOCAL (criterion; selected limit OPEN)','ORIGINAL_PROVED',True,'',
 'research/2026-12-12/principia_transductionis_bbp/README.md',pr=919,level='read_statement',
 strongest='Resource-calibrated vacuum criterion (equivalent restatement)',dest=FR))
cl.append(C('transductionis_bbp:E16-ERRATUM','research/2026-12-12/principia_transductionis_bbp/RECEIPT.json','certificate',
 "Shell B=16384 field certified_upper.E16 stored as 194958860407480499/469762048000000000000 is too small by factor 100 (false certificate); committed channel_probe.py rerun emits 194958860407480499/4697620480000000000 ~0.0415016.",
 'Main XXX receipt erratum (donor receipt unedited)','EXACT_FINITE_CERTIFICATE',True,'',
 'research/2026-12-12/principia_transductionis_bbp/RECEIPT.json',pr=919,
 rechecked=True,recheck='A6: grep of RECEIPT.json shows stored E16 194958860407480499/469762048000000000000; errata rerun JSON has /4697620480000000000; exact ratio 100; value 0.04150162.',
 notes='Donor receipt still carries the false value on main (by preservation policy); only frontier text flags it.',dest='docs/integration/main_xxx/errata'))
cl.append(C('holographiae_bbp:HB-06','research/2026-12-12/principia_holographiae_bbp/README.md','theorem',
 "Conditional coherent energy D_d with |mean|^2<=D_d<=1; if min_p D_{d_p}->0 for every fixed h!=0 over all integer shells then pi is normal (sufficient, never weaker than Weyl target).",
 'criterion; decay OPEN','CONDITIONAL',True,'','research/2026-12-12/principia_holographiae_bbp/README.md',pr=918,level='read_statement',
 controls=['wrong-anchor control keeps every rail label and entropy, drives D_d near 1'],
 notes='ID COLLISION: "HB-06" also denotes #743 BRANCH_EXCESS HB-06 (sparse bank -> primitive branch port), which PROOF_SPINE step 7 and sec 4 cite. Not listed in Main XXX identifier-collision audit.',dest=FR))
cl.append(C('discriminis:DI-04','research/2026-12-14/principia_discriminis/THEOREMS.md','theorem',
 "D_{N,L}>=floor(L/k)D_{N,k} for cyclic N-records; normality <=> exists L_N->inf with D_{N,L_N}/L_N->0; a uniform constant bound limsup_N D_{N,L}<=C for every fixed L suffices; affinity a Haar+(1-a)delta_0 shows bounded reverse KL/affinity insufficient.",
 'PROVED LOCAL','CLASSICAL',True,'','research/2026-12-14/principia_discriminis/THEOREMS.md',line=30,pr=929,
 rechecked=True,recheck='A6: subadditivity derivation rechecked by hand.',notes='Classical entropy characterization of normality (block-entropy); repo is honest that it is a criterion.',dest=FR))
cl.append(C('discriminis:DI-05','research/2026-12-14/principia_discriminis/THEOREMS.md','lemma',
 "f(n)=4/(8n+1)-2/(8n+4)-1/(8n+5)-1/(8n+6), 0<f<=15/(8n+1)^2; y_n={sum_{k<=n}16^{n-k}f(k)} is within 1/(8n+9)^2 of {16^n pi}; fixed-frequency Weyl averages differ by O_l(1/N).",
 'PROVED LOCAL (decay OPEN)','CLASSICAL',True,'','research/2026-12-14/principia_discriminis/THEOREMS.md',line=39,pr=929,
 rechecked=True,recheck='A6: pole split bound 15/a^2 and tail sum 1/(8n+9)^2 rechecked; same as BBP-SOURCE with index shift.',
 notes='DUPLICATE of the source passport (proof_spine:BBP-SOURCE) and classical Bailey-Crandall reduction; Main XXXI frontier presents it as a new derivation.',dest='docs/principia/SOURCE_PASSPORT.md'))
cl.append(C('pi_frontier:PE-07-CORRECTION','docs/PI_NORMALITY_FRONTIER.md','refutation',
 "For fixed h!=0, any choice of good primes on the three shells B,3B/2,9B/4 (4|B) has some D(B,p)=sum|e(hC_p(N+1))-e(hC_p(N))|>=cB: the PE-07 antecedent D=o(B^eps) on every late shell is refuted.",
 'Proved locally (Main XXIX)','ORIGINAL_PROVED',True,'',FR,line=138,
 proof='Overlap of adjacent shells, distinct primes, difference 16^N a/(pq), digit-word entropy counting of interior visits.',
 strongest='Bounded-variation complement route dead; cancellation against oscillating complement left open',dest=FR))
cl.append(C('pi_frontier:FOURIER-BUDGET','docs/PI_NORMALITY_FRONTIER.md','no_go',
 "Approximating every late complementary weight w_p(N)=e(hC_p(N)) with mean abs error <=1e-8 by sums with coefficient budget M forces M^2 log(2M) >> log B; any budget o(B^delta/log B) with o(1) error would suffice (gap open).",
 'Main XXIX, proved locally','ORIGINAL_PROVED',True,'',FR,line=168,level='read_full',dest=FR))
cl.append(C('nibble:R1-RETURNS','docs/principia/PROOF_SPINE.md','theorem',
 "With p_B the fraction of raw returns (U_{n+2}-U_n)/16 in the middle half mod 1 and delta_B=2/[(8B+1)(8B+2)(8B+3)]: 1-|W|^2>=p_B(1-2pi delta_B)/2-4/B; liminf p_B>0 gives R1 then R0.",
 '#745 paper; premise OPEN','CONDITIONAL',True,'','docs/principia/PROOF_SPINE.md',line=117,pr=745,level='read_statement',
 controls=['period-three 1/7 return satisfies density condition'],dest=SP if False else 'docs/principia/PROOF_SPINE.md'))
cl.append(C('pi_frontier:ZERO-SEED-RECOVERY','docs/PI_NORMALITY_FRONTIER.md','identity',
 "For seeds s=a+bx in Q+Qx (x=pi/16): U_n(s)=16^n(s+P_n), Z_n=16^{-n}U_n(s)-P_n=s; coherent seed -x has recovered seed (0,-1); rational shift 1/16 has seed (1/16,0).",
 'Exact algebraic identity (imported pi irrationality for uniqueness)','CLASSICAL',True,'',FR,line=379,
 rechecked=True,recheck='A6: U_n(s)=16^n s+U_n(0) by linearity of the recurrence; trivially exact.',dest='docs/principia/SOURCE_PASSPORT.md'))
add(cl,[('transductionis_bbp:TD-04','pi_frontier:LOCALIZED-OBSTRUCTION','equivalent_to','both equivalent to selected equidistribution',False),
 ('discriminis:DI-05','proof_spine:BBP-SOURCE','equivalent_to','same BBP tail identity, index shifted',True),
 ('pi_frontier:PE-07-CORRECTION','pi_frontier:FOURIER-BUDGET','suggests_connection','same overlap-piece argument',True),
 ('nibble:R1-RETURNS','pi_frontier:R0','supplies_bound_for','R1 implies R0',True)])
# fix origins
import subprocess,json
db=load(DB)
cache={}
def orig(path):
    if path in cache: return cache[path]
    out=subprocess.run(['git','-C','/home/claude/succ','log','--diff-filter=A','--format=%H','58fc90ef','--',path],capture_output=True,text=True).stdout.split()
    cache[path]=out[-1][:12] if out else None
    return cache[path]
for c in db:
    o=c['origin']
    if o['commit'] in ('','(see coverage)') and o['branch']=='main':
        o['commit']=orig(o['path']) or 'UNRESOLVED'
json.dump(db,open(DB,'w'))
add([],[])
print([ (c['id'],c['origin']['commit']) for c in db if c['origin']['commit'] in ('UNRESOLVED',None)])
