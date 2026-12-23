"""Deterministic lossless chart receipts + human-readable summary."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent

def raw(value):
    return (json.dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()

def packed(data):
    return gzip.compress(data,compresslevel=9,mtime=0)

def compact(receipt):
    charts=[];files={}
    for idx,c in enumerate(receipt["native"]):
        name=f"CHART_{idx}.json.gz"
        b=raw(c);blob=packed(b)
        files[name]=blob
        assert json.loads(gzip.decompress(blob))==c
        row_summary=[]
        for r in c["rows"]:
            # Exact scalar results for human inspection; all vectors and
            # source rows remain in the full compressed chart.
            x={k:v for k,v in r.items() if k not in ("marks","stress_lo","stress_hi","declared_local_dynamics")}
            if r.get("declared_local_dynamics"):
                a=r["declared_local_dynamics"]
                x["declared_local_dynamics"]={k:v for k,v in a.items() if k not in ("centered_velocities","accelerations")}
            row_summary.append(x)
        charts.append(dict(parameters=c["parameters"],start=c["start"],
                           endpoint_count=len(c["endpoints"]),source_tick_count=len(c["source_journal"]),
                           receipt=name,uncompressed_bytes=len(b),
                           raw_sha256=hashlib.sha256(b).hexdigest(),compressed_sha256=hashlib.sha256(blob).hexdigest(),
                           rows=row_summary))
    files["RESULTS.json"]=(json.dumps(dict(scope=receipt["scope"],controls=receipt["controls"],native=charts),
                                     sort_keys=True,indent=2)+"\n").encode()
    return files

def main():
    p=argparse.ArgumentParser();p.add_argument("receipt",type=Path);p.add_argument("--check",action="store_true")
    a=p.parse_args()
    files=compact(json.loads(a.receipt.read_text()))
    for name,b in files.items():
        dest=HERE/name
        if a.check:
            assert dest.read_bytes()==b, name
        else:
            dest.write_bytes(b)
        print(name,len(b),hashlib.sha256(b).hexdigest())

if __name__=="__main__":
    main()
