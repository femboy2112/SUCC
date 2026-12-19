import json
exec(open('/home/claude/scratch/A4/gen/claims1.py').read().split('# ---------------- Founding')[0])
claims.clear()
OY='research/2026-10-11/OPERATIONAL_YONEDA_POLICY_DESCENT.md'
C('claim_ledger:O212',L,'theorem','Restricting representable presheaves of the finite legal-history category to a context family J is faithful on hom(a,b) iff every distinct pair f,g:a->b admits j in J and h:j->a with f o h != g o h.','CLASSICAL / PROVED LOCAL / TESTED','CLASSICAL',True,O('68b33157',L,749,22),'read_statement',
  domain='finite free path categories of lawful observer histories',proof='Componentwise equality of natural transformations.',tests=['tests for operational_yoneda_descent.py'],
  dest='docs/ARCHITECTURE.md "Yoneda becomes load-bearing" (lines 426-444)',notes='Oct 11 (PR #22) restricted-Yoneda arrow-faithfulness criterion; dual (precomposition by contexts) of UC-01 arrow faithfulness (postcomposition by continuations + tests, Dec 14). UC-01 does not cite O210-O222.')
C('claim_ledger:O215_O216',L,'theorem','A verified concrete->abstract source/claim/action morphism maps beliefs onto their images and yields a target-labeled observation bisimulation; bisimilar finite observer beliefs have identical least fixed-point winning stages and optimal proof rank (including loss).','PROVED LOCAL / TESTED; CLASSICAL / PROVED LOCAL / TESTED','CLASSICAL',True,O('68b33157',L,752,22),'read_statement',
  controls=['O218 noninjective 8->4 hidden-tag quotient preserves rank','O220 delayed merger: 0/1-step agreement, depth-2 separation'],dest='docs/ARCHITECTURE.md',notes='Coalgebra-morphism/bisimulation layer (Oct 11) that UC-01\'s "terminal among quotients carrying descended action" restates; O220 is the same delayed-separation countermodel later used for "a newly admitted action can split a class".')
with open(OUT,'a') as f:
    for c in claims: f.write(json.dumps(c,ensure_ascii=False)+'\n')
E=[dict(src='claim_ledger:O212',dst='principia_unitatis_cucc:UC-01',type='equivalent_to',evidence='Dual faithfulness criteria: O212 (docs/CLAIM_LEDGER.md:749, Oct 11) vs UC-01 arrow-faithfulness (CUCC_FOUNDATIONS.md:15, Dec 14)',proved=True),
   dict(src='claim_ledger:O215_O216',dst='principia_unitatis_cucc:UC-01',type='suggests_connection',evidence='coalgebra morphism/bisimulation precursor of terminal descended-action quotient',proved=False),
   dict(src='claim_ledger:O44',dst='claim_ledger:O212',type='suggests_connection',evidence='Oct 10 obligation "Yoneda full faithfulness" discharged next day for arrows in PR #22',proved=False)]
with open('/mnt/project-files/bibliotheca/work/A4/edges.jsonl','a') as f:
    for x in E: f.write(json.dumps(x)+'\n')
print(len(claims),len(E))
