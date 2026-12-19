#!/usr/bin/env python3
"""Generate AUDIT_COVERAGE_MANIFEST.json and CLAIM_AUDIT.md for the Bibliotheca packet (deterministic).
Usage: python3 -I build_packet_docs.py <bibliotheca_dir> <out_dir>"""
import json, sys, os, glob, collections, csv
B, OUT = sys.argv[1], sys.argv[2]
R = os.path.join(B, 'raw'); W = os.path.join(B, 'work')
prs = json.load(open(os.path.join(R, 'prs.json')))
acct = json.load(open(os.path.join(W, 'B1', 'pr_accounting.json')))
stack = list(csv.DictReader(open(os.path.join(R, 'open_pr_stack.tsv')), delimiter='\t'))
absent = list(csv.DictReader(open(os.path.join(R, 'absent_paths.tsv')), delimiter='\t'))
issues = [l.rstrip('\n').split('\t') for l in open(os.path.join(R, 'issues.tsv')) if l.strip()]
reg = json.load(open(os.path.join(OUT, 'MASTER_THEOREM_REGISTRY.json')))
cov = {a: json.load(open(p)) for a, p in ((p.split(os.sep)[-2], p) for p in sorted(glob.glob(os.path.join(W, '*', 'coverage.json'))))}
math_readers = {'933': 'A2 (statement-level for most OB proofs; 15 UNCHECKED)', '934': 'A1', '944': 'A1'}
for r in stack:
    n = int(r['pr'])
    if 935 <= n <= 945 and n != 944: math_readers[str(n)] = 'A1'
    elif 946 <= n <= 958: math_readers[str(n)] = 'A2'
    elif 959 <= n <= 973: math_readers[str(n)] = 'A3' + (' + B2 (independent)' if n >= 970 else '')
acct_by = {int(k): v for k, v in acct['prs'].items()}
objs = []
for p in sorted(prs, key=lambda p: p['n']):
    a = acct_by.get(p['n'], {})
    objs.append({'type': 'pull_request', 'id': f"PR#{p['n']}", 'state': 'merged' if p['merged'] else p['state'], 'head': p['sha'],
        'base': p['base'], 'title': p['title'], 'reachable_from_main': a.get('reachable_from_main', p['state'] != 'open'),
        'disposition_source': a.get('disposition_source') or a.get('disposition_sources'),
        'examined': 'math+provenance' if p['state'] == 'open' else 'provenance (reachability + disposition)',
        'math_examiner': math_readers.get(str(p['n'])),
        'integration_status': ('to integrate (Bibliotheca batches B2-B5)' if p['state'] == 'open' else 'already in main history'),
        'canonical_location': None if p['state'] == 'open' else 'main history'})
for row in absent:
    objs.append({'type': 'path_absent_from_main', 'id': row['path'], 'last_commit': row['last_commit'], 'where': row['where'],
        'content_status': row['content_status'], 'main_location': row['main_location'] or None,
        'integration_status': ('arrives with PR merges' if row['where'] == 'outside_main_only' else
            ('none needed (byte-exact archive copy)' if row['content_status'] == 'exact_latest_in_main' else
             ('drop (accidental worktree gitlink)' if row['path'].startswith('.claude/') else 'restore under historical/tree (batch B1.3)')))})
for i in issues:
    objs.append({'type': 'issue', 'id': f"issue#{i[0]}", 'state': i[1], 'created': i[2], 'title': i[3], 'examined': 'statement-level (title and opening paragraph)',
        'integration_status': 'triage proposal in UNRESOLVED_QUESTIONS.md (no action without maintainer)'})
side = {'5a1751c9': 'parked-work note: merge (B1.1)', '343f95e5': 'swarm FULL_RECONCILIATION: merge (B1.2); README link dangles without it',
        'fa498a61': 'parked atlas WIP: keep branch, metadata only, no import', '35a7ce61': 'PF3 lane ABC: superseded (byte-identical to integrated a104ae90/5e02e555, later corrected); keep branch',
        'cae35ef9': 'PF3 lane operator: superseded; keep branch', '4862a913': 'PF3 lane Goldbach: superseded (P=2 bug fixed on main); keep branch',
        'c8fc7ad9': 'PF3 lane Lean bridge: superseded; keep branch'}
for s, d in side.items():
    objs.append({'type': 'side_commit', 'id': s, 'examined': 'A7 (math) + B1 (provenance)', 'integration_status': d})
for a, c in cov.items():
    for f in c.get('files_examined', []):
        objs.append({'type': 'file_examined', 'id': f.get('path') if isinstance(f, dict) else f, 'commit': f.get('commit') if isinstance(f, dict) else None,
                     'level': f.get('level') if isinstance(f, dict) else None, 'examiner': a})
    for f in c.get('not_examined', []):
        objs.append({'type': 'not_examined', 'id': f.get('path') if isinstance(f, dict) else str(f), 'reason': f.get('reason') if isinstance(f, dict) else None, 'examiner_scope': a})
universe = {
  'snapshot_utc': '2026-12-19', 'main': '58fc90ef24ef75d0dd070b023979db06a1524b5d', 'stack_tip': 'c5085e61ec250089f642516a840d388ec24e04dc',
  'git': {'commits_total': 6674, 'commits_in_main': 6599, 'commits_outside_main': 75, 'branches': 980, 'pr_head_refs': 954, 'tags': 0, 'releases': 0,
          'outside_main_breakdown': {'stack main..c5085e61': 52, '#934 tail 320a0b24..40399ba0': 8, '#933': 7, '#944': 1, 'side commits': 7}},
  'pull_requests': {'total': len(prs), 'open': sum(p['state'] == 'open' for p in prs), 'merged': sum(p['merged'] for p in prs),
                    'closed_unmerged': sum(p['state'] == 'closed' and not p['merged'] for p in prs), 'closed_heads_reachable_from_main': 914},
  'issues': {'total_non_pr': len(issues), 'open': sum(i[1] == 'open' for i in issues)}, 'discussions': 'disabled on repository',
  'paths': {'main_tree_files': 17270, 'ever_existed_not_in_main': 863, 'dropped_from_main_history': 459, 'dropped_but_byte_exact_in_main': 452,
            'truly_absent': 7, 'only_on_outside_commits': 404},
  'wiki': {'pages': 57, 'commits': 25, 'head': 'a88e32c'},
  'principia_packets': {'main_registered_origins': 284, 'offmain_packets': 59},
  'claim_records': reg['summary']}
statement = ('The audited universe is every object above. Every pull request, ref and commit is accounted for by machine. Mathematical reading depth is '
             'recorded per claim (MASTER_THEOREM_REGISTRY.json examined_level) and per file (file_examined / not_examined objects). '
             'Machine-only coverage is NOT a mathematical examination. No object was silently omitted; inaccessible items: none found '
             '(PR #465 head ref is missing from refs/pull but its head 70f4146d is in main; BRANCH_ARCHIVE_MANIFEST tip 183f262a5ee4 is unrecoverable).')
c = collections.Counter(o['type'] for o in objs)
json.dump({'schema_version': 'bibliotheca-1', 'universe': universe, 'completeness_statement': statement, 'object_counts': dict(c), 'objects': objs},
          open(os.path.join(OUT, 'AUDIT_COVERAGE_MANIFEST.json'), 'w'), indent=1, ensure_ascii=False, sort_keys=True)
# CLAIM_AUDIT.md
col = json.load(open(os.path.join(W, 'B1', 'collisions.json')))
L = ['# Main XXXII claim audit (Bibliotheca Alexandrina)', '',
     'Generated by `tools/build_packet_docs.py` from the audit registry and B1 collision scan. Donor packets are never edited; this file is the overlay.', '',
     '## Identifier collisions', '', 'Resolve by packet path; no renumbering (Main XXX/XXXI convention). Cite as `<packet path> <ID>`.', '',
     '| Packet | Primary prefix | Collides with (registry) | Collides with (main packets) |', '|---|---|---|---|']
for p in col['packets']:
    if p.get('collides'):
        L.append(f"| `{p['packet']}` | {p['primary_prefix']} | {', '.join(p.get('registry_bare_prefix_collision') or []) or '—'} | {', '.join('`'+x+'`' for x in (p.get('main_packets_using_prefix') or [])[:4]) or '—'} |")
L += ['', '**Inside the integrated stack:** ' + '; '.join(f"`{x['prefix']}` is minted by " + ', '.join('`'+q+'`' for q in x['packets']) for x in col['offmain_internal_collisions']) + '.',
      '', '**Duplicate packet title:** `research/2026-12-17/principia_triadis_adjoint` (TF-01–07, #934 tail) and `research/2026-12-17/principia_triadis_adjunctae` (TA-01–07, #935) are independent forks of the same three-involutions packet. Both are kept; the maintainer chooses which is canonical (UNRESOLVED_QUESTIONS.md Q2).', '',
      '## Status overlay', '', 'Rows where an investigator\'s audited status differs from the donor label, or two investigators differed. The donor label stays in the donor file; operative status is decided by the maintainer at review. `CLASSICAL` means a correct proof of known mathematics, not an error.', '',
      '| Claim | Donor label | Audited | Investigators | Reason |', '|---|---|---|---|---|']
for e in reg['claims']:
    if e.get('status_disagrees_with_repo') or e.get('examiner_disagreement'):
        reasons = '; '.join(sorted({(x.get('status_disagreement') or '').replace('|', '/').replace('\n', ' ')[:220] for x in e['examinations'] if x.get('status_disagreement')}))
        inv = ', '.join(f"{x['investigator']}:{x.get('audited_status')}" for x in e['examinations'])
        donor = (e.get('repo_status') or '').replace('|', '/').replace('\n', ' ')[:80]
        L.append(f"| `{e['id']}` | {donor} | {e['audited_status']} | {inv} | {reasons} |")
open(os.path.join(OUT, 'CLAIM_AUDIT.md'), 'w').write('\n'.join(L) + '\n')
print(dict(c)); print('overlay rows', sum(1 for l in L if l.startswith('| `') and '|---' not in l))
