import json,hashlib,sys,re
from pathlib import Path
root=Path(sys.argv[1])
d=json.load(open(root/'provenance/IMPORT_MANIFEST.json'))
def sha(b): return hashlib.sha1(b"blob %d\0"%len(b)+b).hexdigest()
res={'ok':0,'fail':[],'size_mismatch':[],'modes':{}}
for e in d['entries']:
    m=e['transformation']; res['modes'][m]=res['modes'].get(m,0)+1
    b=(root/e['destination_path']).read_bytes()
    if m=='verbatim':
        cand=b
    else:
        mm=re.match(r'literal textual namespace translation: (\S+) -> (\S+)',m)
        src,dst=mm.group(1),mm.group(2)
        cand=b.replace(dst.encode(),src.encode())
    s=sha(cand)
    if s==e['original_git_blob_sha']: res['ok']+=1
    else: res['fail'].append(e['destination_path'])
    if 'size_bytes_original' in e and e['size_bytes_original']!=len(cand): res['size_mismatch'].append((e['destination_path'],e['size_bytes_original'],len(cand)))
print(json.dumps(res,indent=1))
