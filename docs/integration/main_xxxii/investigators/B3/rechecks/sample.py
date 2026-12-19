#!/usr/bin/env python3
"""Resolve wiki and canonical line numbers for B3's sampled statements (read-only)."""
import json, re, sys
W = '/home/claude/succ-wiki/'
M = '/home/claude/wt/main/'
S = [
 # id, wiki page, wiki regex, canonical path, canonical regex
 ('SX-01', 'What-SUCC-Has-and-Has-Not-Proved.md', r'SX-01', 'docs/integration/main_xxxi/CLAIM_AUDIT.md', r'SX-01 \(PROVED LOCAL\)'),
 ('SX-02', 'What-SUCC-Has-and-Has-Not-Proved.md', r'2\.21%', 'docs/integration/main_xxxi/CLAIM_AUDIT.md', r'SX-02 \(OBSERVED'),
 ('SX-04', 'What-SUCC-Has-and-Has-Not-Proved.md', r'SX-04 refutes', 'docs/integration/main_xxxi/CLAIM_AUDIT.md', r'SX-03 / SX-04'),
 ('RN-01-74', 'What-SUCC-Has-and-Has-Not-Proved.md', r'RN-01.74', 'docs/integration/main_xxxi/CLAIM_AUDIT.md', r'RN-01.07 \(block'),
 ('RN-06', 'Theorem-Status-and-Open-Problems.md', r'RN-06 universal', 'docs/integration/main_xxxi/CLAIM_AUDIT.md', r'RN-06 \*\*REFUTES'),
 ('OR-01', 'What-SUCC-Has-and-Has-Not-Proved.md', r'OR-01: central', 'docs/integration/main_xxxi/CLAIM_AUDIT.md', r'OR-01 proves the \*\*universal'),
 ('OR-04/05', 'What-SUCC-Has-and-Has-Not-Proved.md', r'OR-04/05', 'docs/CLAIM_LEDGER.md', r'`principia_orbitarum` OR-01, OR-04'),
 ('OR-07', 'What-SUCC-Has-and-Has-Not-Proved.md', r'OR-07 is OPEN', 'docs/integration/main_xxxi/CLAIM_AUDIT.md', r'OR-07 leaves'),
 ('DI-05', 'What-SUCC-Has-and-Has-Not-Proved.md', r'DI-05: BBP', 'docs/CLAIM_LEDGER.md', r'DI-04, DI-05'),
 ('PA-04', 'What-SUCC-Has-and-Has-Not-Proved.md', r'PA-04: completed', 'docs/integration/main_xxxi/CLAIM_AUDIT.md', r'PROVED LOCAL / CONDITIONAL; independent RH'),
 ('PX-01/09/10', 'What-SUCC-Has-and-Has-Not-Proved.md', r'PX-01/09/10', 'docs/integration/main_xxxi/CLAIM_AUDIT.md', r'PX-09 is a hard negative'),
 ('XC-01/02', 'What-SUCC-Has-and-Has-Not-Proved.md', r'XC-01, XC-02', 'docs/CLAIM_LEDGER.md', r'`principia_reditus` XC-01, XC-02'),
 ('XC-03', 'What-SUCC-Has-and-Has-Not-Proved.md', r'XC-03: ', 'docs/CLAIM_LEDGER.md', r'`principia_reditus` XC-03 \|'),
 ('XC-04', 'What-SUCC-Has-and-Has-Not-Proved.md', r'XC-04: for one', 'docs/CLAIM_LEDGER.md', r'`principia_reditus` XC-04'),
 ('XC-14', 'What-SUCC-Has-and-Has-Not-Proved.md', r'XC-14: the radix', 'docs/CLAIM_LEDGER.md', r'`principia_reditus` XC-14'),
 ('XC-C1/XC-08', 'What-SUCC-Has-and-Has-Not-Proved.md', r'XC-C1', 'docs/CLAIM_LEDGER.md', r'`principia_reditus` XC-C1'),
 ('RO-24 cert/UC-J4', 'What-SUCC-Has-and-Has-Not-Proved.md', r'RO-24 certificate; UNITATIS', 'docs/CLAIM_LEDGER.md', r'UC-J1.4 \| UC-J1.3'),
 ('XP flywheel', 'What-SUCC-Has-and-Has-Not-Proved.md', r'XP flywheel verdict', 'docs/CLAIM_LEDGER.md', r'flywheel hypothesis \| Ledger retention'),
 ('NS-03/XP-C1', 'What-SUCC-Has-and-Has-Not-Proved.md', r'NS-03: Wigner', 'docs/CLAIM_LEDGER.md', r'`principia_reditus` XP-C1'),
 ('XB-01', 'What-SUCC-Has-and-Has-Not-Proved.md', r'XB-01: forcing', 'docs/CLAIM_LEDGER.md', r'`principia_reditus` XB-01'),
 ('XB-02', 'What-SUCC-Has-and-Has-Not-Proved.md', r'XB-02: fixed', 'docs/CLAIM_LEDGER.md', r'`principia_reditus` XB-02'),
 ('XB-03', 'What-SUCC-Has-and-Has-Not-Proved.md', r'XB-03: lock', 'docs/CLAIM_LEDGER.md', r'`principia_reditus` XB-03'),
 ('XB-05', 'What-SUCC-Has-and-Has-Not-Proved.md', r'XB-05: the wall', 'docs/CLAIM_LEDGER.md', r'`principia_reditus` XB-05'),
 ('UC/UA', 'What-SUCC-Has-and-Has-Not-Proved.md', r'UNITATIS UC/UA', 'docs/CLAIM_LEDGER.md', r'UC-01.05, UA-01.06'),
 ('GA-19-22', 'What-SUCC-Has-and-Has-Not-Proved.md', r'GA-19.22 are PROVED', 'docs/CLAIM_LEDGER.md', r'GA-19.22, GA-07'),
 ('GA-58 Hurwitz', 'What-SUCC-Has-and-Has-Not-Proved.md', r'Hurwitz detector', 'docs/CLAIM_LEDGER.md', r'GA-57, GA-59, GA-61'),
 ('ND-04', 'What-SUCC-Has-and-Has-Not-Proved.md', r'ND-04 is an RH', 'docs/CLAIM_LEDGER.md', r'ND-04, RF-07'),
 ('NEGATIVORUM', 'What-SUCC-Has-and-Has-Not-Proved.md', r"NEGATIVORUM's", 'docs/CLAIM_LEDGER.md', r'`principia_negativorum` README verdict'),
 ('E16 receipt', 'What-SUCC-Has-and-Has-Not-Proved.md', r'factor of 100', 'docs/CLAIM_LEDGER.md', r'RECEIPT E16'),
 ('W_E vacuous', 'Theorem-Status-and-Open-Problems.md', r'Nonzero PD/PV/RP', 'docs/CLAIM_LEDGER.md', r'PD-03/04/06, PV-03'),
 ('Mult-of-3 reduction', 'Theorem-Status-and-Open-Problems.md', r'Multiples of three suffice', 'docs/COLLATZ_FRONTIER.md', r'PROVED LOCAL · reduction'),
 ('CP-05 coverage (donor row)', 'Theorem-Status-and-Open-Problems.md', r'Multiples of three suffice', 'research/2026-12-12/principia_completionis/README.md', r'CP-05 actual BBP'),
 ('TARGET PS def', 'Glossary-and-Notation.md', r'\| \*\*TARGET PS\*\*', 'docs/principia/PROOF_SPINE.md', r'TARGET PS \(OPEN\)'),
 ('TARGET PS <=> normality', 'The-Frontier-Ladder-R0-R1-and-TARGET-PS.md', r'nec\.\+suff\. inequality', 'docs/principia/PROOF_SPINE.md', r'Conditional paper theorem'),
 ('TARGET PS <=> normality (status page)', 'Theorem-Status-and-Open-Problems.md', r'TARGET PS \$`\\iff`\$ normality', 'docs/principia/PROOF_SPINE.md', r'Conditional paper theorem'),
 ('SP3 deficit 12-16log2', 'The-Frontier-Ladder-R0-R1-and-TARGET-PS.md', r'SP3 deficit', 'docs/principia/SELECTED_PAIR_ESTIMATE.md', r'12-16\\log 2>0'),
 ('R1 sufficient condition', 'The-Frontier-Ladder-R0-R1-and-TARGET-PS.md', r'R0 / R1 \| OPEN', 'docs/principia/PROOF_SPINE.md', r'For the weaker rung R1'),
 ('CH ladder strictness', 'Theorem-Status-and-Open-Problems.md', r'every implication strict', 'docs/PI_NORMALITY_FRONTIER.md', r'strict'),
 ('Four-pole source contract', 'Theorem-Status-and-Open-Problems.md', r'Four-pole zero-seeded BBP source contract', 'README.md', r'U_0=0,\\qquad U_n=16U_'),
 ('BBP completed identity', 'Theorem-Status-and-Open-Problems.md', r'Four-pole BBP evaluation', 'README.md', r'U_n\+T_n=16\^n'),
 ('DM-08 Demonis', 'The-Frontier-Ladder-R0-R1-and-TARGET-PS.md', r'Demonis focusing', 'docs/CLAIM_LEDGER.md', r'Demonis DM-08 is'),
 ('IC-07 grav contrast', 'The-Frontier-Ladder-R0-R1-and-TARGET-PS.md', r'raw gravitational contrast', 'docs/CLAIM_LEDGER.md', r'GR IC-07 is a criterion'),
 ('RH status (old pages)', 'Glossary-and-Notation.md', r'RH is OPEN \(RH PROVED: NO\)', 'docs/RH_HANDOFF.md', r'External status\.\*\*'),
 ('RH status (Home)', 'Home.md', r'external Lean proof', 'docs/RH_HANDOFF.md', r'External status\.\*\*'),
 ('mu(pi) bound', 'The-Pi-Normality-Program.md', r'7\.103205334137', 'docs/CLAIM_LEDGER.md', r'mu\(\\pi\)\\le 7\.103205334137'),
 ('mu(pi)<15/2 used', 'The-Pi-Normality-Program.md', r'mu\(\\pi\)\\lt 15/2', 'docs/CLAIM_LEDGER.md', r'15/2'),
 ('Objective observer def', 'Home.md', r'objective observer distinguishes', 'docs/CUCC.md', r'The objective observer is the formally completed'),
 ('OR-01 supersedes height-80', 'Bookset-Vol-VI-Collatz-and-Coverage.md', r'OR-01 proves that at every central', 'docs/integration/main_xxxi/CLAIM_AUDIT.md', r'superseding the earlier'),
]
out = []
def find(path, rx):
    try:
        lines = open(path, encoding='utf-8').read().split('\n')
    except FileNotFoundError:
        return None, 'FILE MISSING'
    for i, l in enumerate(lines, 1):
        if re.search(rx, l):
            return i, l.strip()[:400]
    return None, 'NO MATCH'
for sid, wp, wr, cp, cr in S:
    wl, wt = find(W + wp, wr)
    cl, ct = find(M + cp, cr)
    out.append(dict(id=sid, wiki=f'{wp}:{wl}', wiki_text=wt, canonical=f'{cp}:{cl}', canonical_text=ct))
    print(f'{sid:28} wiki={wp[:30]}:{wl}  canon={cp[-40:]}:{cl}')
json.dump(out, open('/home/claude/scratch/B3/sample_resolved.json', 'w'), indent=1, ensure_ascii=False)
print(len(out))
