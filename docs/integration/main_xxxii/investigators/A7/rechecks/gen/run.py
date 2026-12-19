import sys, json; sys.path.insert(0,'/home/claude/scratch/A7/gen')
import base, collatz, ehhs, side
out='/mnt/project-files/bibliotheca/work/A7/'
ids=[c['id'] for c in base.CLAIMS]; assert len(ids)==len(set(ids)), [i for i in ids if ids.count(i)>1]
with open(out+'claims.jsonl','w') as f:
    for c in base.CLAIMS: f.write(json.dumps(c,ensure_ascii=False)+'\n')
with open(out+'edges.jsonl','w') as f:
    for e in base.EDGES: f.write(json.dumps(e,ensure_ascii=False)+'\n')
bad=[e for e in base.EDGES if e['src'] not in ids or e['dst'] not in ids]
print(len(base.CLAIMS),'claims',len(base.EDGES),'edges','dangling',[(e['src'],e['dst']) for e in bad])
from collections import Counter
print(Counter(c['audited_status'] for c in base.CLAIMS)); print('disagree',sum(not c['status_agrees_with_repo'] for c in base.CLAIMS))
print(Counter(c['examined_level'] for c in base.CLAIMS)); print('rechecked',sum(c['verification']['independently_rechecked'] for c in base.CLAIMS))
