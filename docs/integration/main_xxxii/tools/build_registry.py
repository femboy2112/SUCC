#!/usr/bin/env python3
"""Build MASTER_THEOREM_REGISTRY.json and MATHEMATICAL_DEPENDENCY_GRAPH.json for Bibliotheca Alexandrina.
Inputs: investigator outputs (work/*/claims.jsonl, edges.jsonl), main's docs/math_memory/CLAIM_CATALOG.json and
RELATION_GRAPH.json, docs/principia/SOURCES.tsv. Deterministic: sorted keys, no timestamps.
Usage: python3 -I build_registry.py <bibliotheca_dir> <main_worktree> <out_dir>"""
import json, sys, os, re, glob, collections
B, MAIN, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
def slug(p):
    p = (p or '').rstrip('/')
    p = re.sub(r'^(research/\d{4}-\d{2}-\d{2}[^/]*/)', '', p)
    p = p.split('/')[-1] if p.startswith(('research/', 'docs/')) or '/' in p else p
    p = re.sub(r'\.(md|json|py|lean)$', '', p)
    p = re.sub(r'^(frob934|grammatica944|tip973|obj933|main)/', '', p)
    p = re.sub(r'^principia_', '', p)
    return p.lower().replace('-', '_')
def canon(rec):
    lid = rec.get('local_id') or rec['id'].split(':')[-1]
    pk = rec.get('packet') or rec['id'].rsplit(':', 1)[0]
    return f"{slug(pk)}:{lid}", lid, pk
LEVEL = {'read_full': 3, 'read_statement': 2, 'machine_only': 1}
reg = {}; idmap = {}
for f in sorted(glob.glob(os.path.join(B, 'work', '*', 'claims.jsonl'))):
    agent = f.split(os.sep)[-2]
    for line in open(f):
        if not line.strip(): continue
        r = json.loads(line); key, lid, pk = canon(r); idmap[(agent, r['id'])] = key
        exam = {k: r.get(k) for k in ('audited_status', 'repo_status', 'status_agrees_with_repo', 'status_disagreement', 'examined_level', 'audit_notes')}
        exam['investigator'] = agent; exam['independently_rechecked'] = (r.get('verification') or {}).get('independently_rechecked')
        exam['recheck_notes'] = (r.get('verification') or {}).get('recheck_notes')
        e = reg.get(key)
        if e is None or LEVEL.get(r.get('examined_level'), 0) > LEVEL.get(e['examined_level'], 0):
            base = {k: r.get(k) for k in ('kind', 'statement', 'domain', 'definitions', 'hypotheses', 'quantifiers', 'proof_summary',
                    'strongest_conclusion', 'repo_status', 'origin', 'depends_on', 'verification', 'controls', 'limitations',
                    'applications', 'canonical_destination', 'examined_level')}
            base.update(id=key, local_id=lid, packet=pk, examinations=(e or {}).get('examinations', []))
            e = reg[key] = base
        e['examinations'].append(exam)
# main catalog rows (machine level) not already examined
cat = json.load(open(os.path.join(MAIN, 'docs/math_memory/CLAIM_CATALOG.json')))
for c in cat['claims']:
    key = f"{slug(c['path'])}:{c['bare_id']}"
    if key in reg:
        reg[key].setdefault('catalog_locator', f"{c['path']}:{c['line']}"); continue
    reg[key] = dict(id=key, local_id=c['bare_id'], packet=c['path'], kind='unclassified', statement=c.get('raw_table_row'),
        repo_status=None, origin={'commit': '58fc90ef24ef75d0dd070b023979db06a1524b5d', 'path': c['path'], 'line': c['line']},
        namespace=c.get('namespace'), examined_level='machine_only',
        examinations=[{'investigator': 'catalog', 'audited_status': 'UNCHECKED', 'examined_level': 'machine_only'}])
# reconciler settlements (DUET_RECONCILIATION.md); applied as an extra examination, never silently
ov_path = os.path.join(B, 'reconcile', 'overrides.json')
overrides = json.load(open(ov_path)) if os.path.exists(ov_path) else {}
for k, o in overrides.items():
    if k in reg:
        reg[k]['examinations'].append({'investigator': 'reconciler', 'audited_status': o['audited_status'], 'audit_notes': o['note'],
                                       'examined_level': 'read_full', 'independently_rechecked': True})
# derive consolidated status
order = ['REFUTED', 'INVALID_PROOF', 'CONDITIONAL', 'CONJECTURE', 'PROPOSED_ROUTE', 'UNCHECKED']
for e in reg.values():
    rec = [x for x in e['examinations'] if x['investigator'] == 'reconciler']
    sts = sorted({x['audited_status'] for x in e['examinations'] if x.get('audited_status')})
    if rec:
        e['audited_status'] = rec[-1]['audited_status']; e['examiner_disagreement'] = len(sts) > 1; e['settled_by_reconciler'] = True
        e['n_independent_examinations'] = len({x['investigator'] for x in e['examinations']}); e['status_disagrees_with_repo'] = any(x.get('status_agrees_with_repo') is False for x in e['examinations'])
        continue
    e['audited_status'] = sts[0] if len(sts) == 1 else next((s for s in order if s in sts), sts[0] if sts else 'UNCHECKED')
    e['examiner_disagreement'] = len(sts) > 1
    e['n_independent_examinations'] = len({x['investigator'] for x in e['examinations']})
    e['status_disagrees_with_repo'] = any(x.get('status_agrees_with_repo') is False for x in e['examinations'])
# packets on main (principia origins) as packet records
packets = []
src = os.path.join(MAIN, 'docs/principia/SOURCES.tsv')
for row in open(src).read().splitlines()[1:]:
    if row.strip(): packets.append(row.split('\t'))
summary = dict(
    total_entries=len(reg),
    by_examined_level=dict(collections.Counter(e['examined_level'] for e in reg.values())),
    by_audited_status=dict(sorted(collections.Counter(e['audited_status'] for e in reg.values()).items())),
    multi_examiner=sum(e['n_independent_examinations'] > 1 for e in reg.values()),
    examiner_disagreements=sum(e['examiner_disagreement'] for e in reg.values()),
    settled_by_reconciler=sum(bool(e.get('settled_by_reconciler')) for e in reg.values()),
    status_disagrees_with_repo=sum(e['status_disagrees_with_repo'] for e in reg.values()),
    main_principia_origins=len(packets))
out = dict(schema_version='bibliotheca-1', main_baseline='58fc90ef24ef75d0dd070b023979db06a1524b5d', stack_tip='c5085e61ecf9',
    authority='Audit registry. Not a proof checker. Proof authority stays with the cited source text; examined_level says how deeply this audit read it.',
    id_scheme='<packet slug>:<local ID>. Packet slug = packet directory name without date folder and without the principia_ prefix, or supplement file stem. Repo IDs are never renamed; this key is additive.',
    summary=summary, claims=[reg[k] for k in sorted(reg)])
json.dump(out, open(os.path.join(OUT, 'MASTER_THEOREM_REGISTRY.json'), 'w'), indent=1, sort_keys=True, ensure_ascii=False)
# graph
nodes = {k: {'id': k, 'kind': v.get('kind'), 'audited_status': v['audited_status'], 'examined_level': v['examined_level']} for k, v in reg.items()}
edges = []
for f in sorted(glob.glob(os.path.join(B, 'work', '*', 'edges.jsonl'))):
    agent = f.split(os.sep)[-2]
    for line in open(f):
        if not line.strip(): continue
        r = json.loads(line)
        def m(x):
            if (agent, x) in idmap: return idmap[(agent, x)]
            for (a, i), k in idmap.items():
                if i == x: return k
            k = f"{slug(x.rsplit(':',1)[0])}:{x.rsplit(':',1)[-1]}" if ':' in x else x
            return k
        s, d = m(r['src']), m(r['dst'])
        for n in (s, d):
            nodes.setdefault(n, {'id': n, 'kind': 'external_or_unregistered', 'audited_status': None, 'examined_level': None})
        edges.append({'src': s, 'dst': d, 'type': r['type'], 'proved': r.get('proved'), 'evidence': r.get('evidence'), 'investigator': agent})
rg = json.load(open(os.path.join(MAIN, 'docs/math_memory/RELATION_GRAPH.json')))
for n in rg['nodes']:
    k = 'math_memory:' + str(n.get('id')); nodes.setdefault(k, {'id': k, 'kind': 'math_memory_concept', 'label': n.get('label') or n.get('name')})
for e in rg['edges']:
    edges.append({'src': 'math_memory:' + str(e.get('source') or e.get('from') or e.get('src')), 'dst': 'math_memory:' + str(e.get('target') or e.get('to') or e.get('dst')),
                  'type': 'main_relation:' + str(e.get('relation') or e.get('type')), 'proved': None, 'evidence': 'docs/math_memory/RELATION_GRAPH.json', 'investigator': 'main'})
# cycle detection on requires
adj = collections.defaultdict(list)
for e in edges:
    if e['type'] == 'requires': adj[e['src']].append(e['dst'])
cycles = []; color = {}
def dfs(u, stack):
    color[u] = 1; stack.append(u)
    for v in adj[u]:
        if color.get(v) == 1: cycles.append(stack[stack.index(v):] + [v])
        elif not color.get(v): dfs(v, stack)
    stack.pop(); color[u] = 2
sys.setrecursionlimit(100000)
for u in list(adj):
    if not color.get(u): dfs(u, [])
contra = [e for e in edges if e['type'] == 'contradicts']
g = dict(schema_version='bibliotheca-1', node_count=len(nodes), edge_count=len(edges),
    edge_types=dict(collections.Counter(e['type'] for e in edges)), requires_cycles=cycles,
    unregistered_endpoints=sorted(k for k, v in nodes.items() if v['kind'] == 'external_or_unregistered'),
    contradicts_edges=len(contra), nodes=[nodes[k] for k in sorted(nodes)], edges=sorted(edges, key=lambda e: (e['src'], e['dst'], e['type'])))
json.dump(g, open(os.path.join(OUT, 'MATHEMATICAL_DEPENDENCY_GRAPH.json'), 'w'), indent=1, sort_keys=True, ensure_ascii=False)
print(json.dumps(summary, indent=1)); print('graph', len(nodes), 'nodes', len(edges), 'edges', len(cycles), 'requires-cycles', len(g['unregistered_endpoints']), 'unregistered endpoints')
