import json,sys,re,collections,os
from pathlib import Path
root=Path(sys.argv[1])
r=json.load(open(root/'docs/CLAIM_NAMESPACE_REGISTRY.json'))
ns=r['namespaces']
out={}
names=collections.Counter(n['namespace'] for n in ns)
out['dup_namespace_names']=[k for k,v in names.items() if v>1]
fq=collections.Counter(n['fq_prefix'] for n in ns)
out['dup_fq_prefix']=[k for k,v in fq.items() if v>1]
bare=collections.defaultdict(list)
for n in ns: bare[n['bare_prefix']].append(n['namespace'])
shared={b:v for b,v in bare.items() if len(v)>1}
rc_bare={c['bare_prefix']:set(c['namespaces']) for c in r['resolved_collisions']}
out['shared_bare_prefixes']=shared
out['shared_bare_without_resolved_collision']={b:v for b,v in shared.items() if b not in rc_bare}
out['resolved_collision_mismatch']={b:{'registry':sorted(v),'rc':sorted(rc_bare.get(b,[]))} for b,v in shared.items() if b in rc_bare and set(v)!=rc_bare[b]}
out['resolved_collisions_listed']=[c['bare_prefix'] for c in r['resolved_collisions']]
# fq prefix where bare shared but fq==bare
out['shared_bare_but_fq_equals_bare']=[n['namespace'] for n in ns if n['bare_prefix'] in shared and n['fq_prefix']==n['bare_prefix']]
ROW=re.compile(r"^\|\s*([A-Z][A-Z0-9]*-([0-9]{1,4}[A-Z]?))\s*\|")
idc=[];missing_files=[];missing_code=[];file_multi=collections.defaultdict(list)
for n in ns:
    cnt=0; ids=set()
    for f in n['supplement_files']:
        file_multi[f].append(n['namespace'])
        p=root/f
        if not p.is_file(): missing_files.append((n['namespace'],f)); continue
        for line in p.read_text(encoding='utf-8').splitlines():
            m=ROW.match(line)
            if m and m.group(1).rsplit('-',1)[0]==n['bare_prefix']:
                cnt+=1; ids.add(m.group(1))
    for c in n.get('code',[]):
        if not (root/c).exists(): missing_code.append((n['namespace'],c))
    if cnt!=n['id_count']: idc.append({'namespace':n['namespace'],'bare':n['bare_prefix'],'id_count':n['id_count'],'rows_found':cnt,'distinct_ids':len(ids)})
out['id_count_mismatch']=idc
out['missing_supplement_files']=missing_files
out['missing_code_paths']=missing_code
out['files_in_multiple_namespaces']={f:v for f,v in file_multi.items() if len(v)>1}
# all supplements on disk vs registered
disk=sorted(p.relative_to(root).as_posix() for p in (root/'docs').glob('CLAIM_SUPPLEMENT_*.md'))
out['supplements_on_disk']=len(disk)
out['unregistered_supplements']=[d for d in disk if d not in file_multi]
out['registered_files_not_CLAIM_SUPPLEMENT']=[f for f in file_multi if not re.match(r'docs/CLAIM_SUPPLEMENT_.*\.md$',f)]
json.dump(out,sys.stdout,indent=1)
