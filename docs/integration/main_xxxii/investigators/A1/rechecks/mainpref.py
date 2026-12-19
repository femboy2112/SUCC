import re,os,collections
pat=re.compile(r'\b([A-Z][A-Z0-9]{0,6})-(\d{1,3}[A-Z]?)\b')
root='/home/claude/wt/main/research'
res=collections.defaultdict(list)
for dirpath,dirs,files in os.walk(root):
    c=collections.Counter()
    for f in files:
        if f.endswith('.md'):
            try: t=open(os.path.join(dirpath,f)).read()
            except: continue
            for m in pat.finditer(t): c[m.group(1)]+=1
    if not c: continue
    for p,k in c.most_common(4):
        if k>=6: res[p].append((os.path.relpath(dirpath,root),k))
import json
json.dump(res,open('/home/claude/scratch/A1/main_research_prefixes.json','w'),indent=0)
for p in ['AF','AM','CV','FS','HP','VO','PA','RM','RR','IT','OB','TF','AR','PC','NC','CM','HM','CRST','CT','CVF','HA','TA','TEX','GCF','WBT','HNR','LC','TR','AS','AQ','RS','TD','GRAT','DG','AC','UC','CH','OR','PY','CY','N','BF','NM','HB','CC','UA','L']:
    print(p, res.get(p,[])[:6])
