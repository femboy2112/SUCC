#!/usr/bin/env python3
"""Inbound-reference counts for docs/ files across all markdown/json/py text in a checkout (read-only)."""
import os, re, sys, json, collections
ROOT = sys.argv[1]; OUT = sys.argv[2]
docs_top = sorted(f for f in os.listdir(os.path.join(ROOT, 'docs')) if os.path.isfile(os.path.join(ROOT, 'docs', f)))
names = {f: re.compile(re.escape(f)) for f in docs_top}
inbound = collections.defaultdict(set)
entry = {}
ENTRY = ['README.md', 'AGENTS.md', 'CONTRIBUTING.md', 'docs/ARCHITECTURE.md', 'docs/ROADMAP.md',
         'docs/math_memory/INDEX.md', 'docs/math_memory/START_HERE.md', 'docs/principia/README.md', 'docs/wiki/Home.md']
texts = {}
for dp, dn, fn in os.walk(ROOT):
    if '/.git' in dp: continue
    for f in fn:
        if not f.endswith(('.md', '.json', '.py', '.tsv', '.yml')): continue
        p = os.path.join(dp, f); rel = os.path.relpath(p, ROOT)
        if rel.startswith('docs/math_memory/CLAIM_CATALOG.json'): continue
        try:
            t = open(p, encoding='utf-8', errors='ignore').read()
        except Exception:
            continue
        texts[rel] = t
for rel, t in texts.items():
    for f in docs_top:
        if f in t and rel != 'docs/' + f:
            inbound[f].add(rel)
# one-hop reachability from entrypoints (direct mention)
reach1 = set()
for e in ENTRY:
    t = texts.get(e, '')
    for f in docs_top:
        if f in t: reach1.add(f)
# two hops
reach2 = set(reach1)
for f in list(reach1):
    t = texts.get('docs/' + f, '')
    for g in docs_top:
        if g in t: reach2.add(g)
rows = []
for f in docs_top:
    rows.append(dict(file=f, inbound=len(inbound[f]), from_docs=sum(1 for r in inbound[f] if r.startswith('docs/')),
                     entry_1hop=f in reach1, entry_2hop=f in reach2,
                     size=os.path.getsize(os.path.join(ROOT, 'docs', f))))
json.dump(rows, open(OUT, 'w'), indent=1)
print('top-level docs files', len(rows))
print('reachable 1 hop from entrypoints', len(reach1), '; 2 hops', len(reach2))
print('zero inbound', [r['file'] for r in rows if r['inbound'] == 0])
cs = [r for r in rows if r['file'].startswith('CLAIM_SUPPLEMENT_')]
print('supplements', len(cs), 'reach1', sum(r['entry_1hop'] for r in cs), 'reach2', sum(r['entry_2hop'] for r in cs),
      'inbound<=2', sum(r['inbound'] <= 2 for r in cs))
print('total bytes top-level docs', sum(r['size'] for r in rows))
