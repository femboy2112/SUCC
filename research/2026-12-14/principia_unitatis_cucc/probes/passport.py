"""Emit Git blob and byte hashes from the donor objects in a full clone."""
import gzip
import hashlib
import subprocess
from pathlib import Path

here = Path(__file__).resolve().parents[1]
def git(*args):
    return subprocess.check_output(["git", *args], cwd=here)
base = '4f36fefefd779962d8dd1f76a36e103bd8972408'
heads = {branch: sha for sha, branch in (x.split() for x in gzip.decompress(
    (here/'receipts/initial_heads.txt.gz').read_bytes()).decode().splitlines())}
assert heads['main'] == base
rows = [("base", base, "main")]
for line in (here/'receipts/donors.tsv').read_text().splitlines()[1:]:
    n, sha, name, _ = line.split()
    assert heads[name] == sha
    rows.append((n, sha, name))
print("source\tblob\tsha256\tpath")
for n, sha, name in rows:
    if n == "base":
        paths = ["AGENTS.md"] + ["docs/" + f + ".md" for f in
            ("METHOD","FOUNDATIONS","CUCC","GEOMETRY_FRONTIER","COLLATZ_FRONTIER",
             "PI_NORMALITY_FRONTIER","RH_HANDOFF","integration/main_xxix/README",
             "integration/main_xxix/CLAIM_AUDIT","integration/main_xxix/NEXT")]
        paths += ["research/2026-12-09/principia_coniunctionis/GEOMETRY.md",
                  "research/2026-12-09/principia_pontis/NATIVE_BRIDGE.md",
                  "research/2026-12-11/principia_nexuum/README.md"]
    else:
        paths = git("diff","--name-only","--diff-filter=AM",base+"..."+sha,"--",":(top)research").decode().splitlines()
    for path in paths:
        if path.endswith(".md"):
            blob = git("rev-parse",sha+":"+path).decode().strip()
            data = git("cat-file","blob",blob)
            print(n,blob,hashlib.sha256(data).hexdigest(),path,sep="\t")
