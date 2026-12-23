"""Deterministic exact receipt; no decimal truncation in archived evidence."""
from pathlib import Path
import gzip, hashlib, json, sys
from probe import run
from fractions import Fraction as Q
p=Path(__file__).resolve().parent
def encode(v):
    if isinstance(v,Q):
        try:return str(v)
        except ValueError:return {'fraction_hex':[hex(v.numerator),hex(v.denominator)]}
    raise TypeError(type(v))
def raw(v):return json.dumps(v,default=encode,sort_keys=True,separators=(',',':')).encode()
def pack():
    result=run()
    records={}
    for i,c in enumerate(result['native']):
        name=f'chart_{i+1}.json.gz'
        records[name]=gzip.compress(raw(c),mtime=0)
    summary={'scope':result['scope'],'controls':result['controls'],'charts':[]}
    for c,(name,data) in zip(result['native'],records.items()):
        def box(v):return [float(x) for x in v]
        summary['charts'].append(dict(file=name,sha256=hashlib.sha256(data).hexdigest(),parameters=c['parameters'],start=c['start'],lag=c['lag'],m=c['m'],
            energies=[box(r['box']) for r in c['rows']],
            works=[box(e['actual_work']) for e in c['edges']],
            speeds=[box(e['kinetic']['native_speed_interval']) for e in c['edges']],
            primitive_remaining=[box(e['primitive_remaining']) for e in c['edges']],
            memory=[box(e['cumulative_memory']) for e in c['edges']],
            aliases=sum(len(e['alias_intervals']) for e in c['edges']),
            mirror_checks=len(c['mirrors']),integer_phase_nonzero=sum(bool(x['raw_integer_phase']) for x in c['mirrors'])))
    summary['display_note']='Floating display approximations only; exact rational evidence is in the compressed receipts.'
    records['RESULTS.json']=json.dumps(summary,default=encode,indent=2,sort_keys=True).encode()+b'\n'
    for name,data in records.items():
        if '--check' in sys.argv:
            assert (p/name).read_bytes()==data,name
        else:(p/name).write_bytes(data)
        print(name,len(data),hashlib.sha256(data).hexdigest())
if __name__=='__main__':pack()
