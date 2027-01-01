"""Restore canonical raw exact JSON and verify both immutable receipt hashes."""
from pathlib import Path
import base64, gzip, hashlib, json, sys
p=Path(__file__).resolve().parent
r=json.loads((p/"RECEIPT.json").read_text())
parts=sorted(p.glob("carry.b64.part-*"))
assert [x.name for x in parts]==[f"carry.b64.part-{i:03}" for i in range(r["parts"])]
gz=base64.b64decode("".join(x.read_text().strip() for x in parts),validate=True)
sha=lambda x:hashlib.sha256(x).hexdigest()
assert len(gz)==r["gzip_bytes"] and sha(gz)==r["gzip_sha256"]
raw=gzip.decompress(gz)
assert len(raw)==r["raw_bytes"] and sha(raw)==r["raw_sha256"]
obj=json.loads(raw);assert obj["counts"]==r["counts"]
if len(sys.argv)==2:Path(sys.argv[1]).write_bytes(raw)
print("verified",len(raw),sha(raw))
