#!/usr/bin/env python3
"""Verify captured local session, optionally replay on a disposable copy."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent
PACKETS = (
    "principia_invariantiae_causalis",
    "principia_modulationis_ellipticae",
    "principia_coercivitatis_transversalis",
    "principia_incidientiae_transversalis",
)
REPLAYS = (
    (PACKETS[0], "probe.py", ("receipt.json",)),
    (PACKETS[1], "probe.py", ("receipt.json",)),
    (PACKETS[2], "validate.py", ()),
    (PACKETS[3], "validate.py", ("renewal_receipt.json",)),
    (PACKETS[3], "calibrate.py", ("calibration_receipt.json",)),
)

def digests(data: bytes):
    return hashlib.sha256(data).hexdigest(), hashlib.sha1(
        b"blob " + str(len(data)).encode() + b"\0" + data
    ).hexdigest()

def verify():
    manifest = json.loads((ROOT / "MANIFEST.json").read_text(encoding="utf-8"))
    listed = set()
    for rec in manifest["files"]:
        rel = Path(rec["path"])
        assert not rel.is_absolute() and ".." not in rel.parts and str(rel) not in listed
        listed.add(str(rel))
        raw = (ROOT / rel).read_bytes()
        assert len(raw) == rec["size"], str(rel)
        assert digests(raw) == (rec["sha256"], rec["git_blob"]), str(rel)
    for name in PACKETS:
        folder = ROOT / name
        for line in (folder / "SHA256SUMS").read_text().splitlines():
            checksum, rel = line.split(maxsplit=1)
            assert hashlib.sha256((folder / rel).read_bytes()).hexdigest() == checksum
        zpath = ROOT / "exports" / (name.upper() + ".zip")
        with zipfile.ZipFile(zpath) as archive:
            assert archive.testzip() is None, zpath
            entries = [n for n in archive.namelist() if not n.endswith("/")]
            for n in entries:
                assert Path(n).parts[0] == name and ".." not in Path(n).parts, n
                assert archive.read(n) == (ROOT / n).read_bytes(), n
            assert set(entries) == {str(p.relative_to(ROOT)) for p in folder.iterdir() if p.is_file()}
    print(f"Verified {len(listed)} exact files, four packet SHA256SUMS and ZIP exports.")

def replay():
    with tempfile.TemporaryDirectory(prefix="succ-intake-replay-") as tmp:
        dest = Path(tmp)
        for name in PACKETS:
            shutil.copytree(ROOT / name, dest / name)
        for name, script, receipts in REPLAYS:
            print(f"Replay {name}/{script}", flush=True)
            subprocess.run([sys.executable, str(dest / name / script)], check=True,
                           cwd=dest / name, stdout=subprocess.DEVNULL)
            for filename in receipts:
                assert (dest / name / filename).read_bytes() == (ROOT / name / filename).read_bytes(), filename
    print("All five local replays passed; four regenerated receipts byte-match.")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--replay", action="store_true")
    args = p.parse_args()
    verify()
    if args.replay:
        replay()
