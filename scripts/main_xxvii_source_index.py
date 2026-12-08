#!/usr/bin/env python3
"""Replay Main XXVII's immutable donor inventory and check published checkout destinations."""
import argparse
from collections import defaultdict
import csv
import gzip
import json
from pathlib import Path
import subprocess
import sys

BASE = "81be6b897ae980b801a3b9de9e22ef81e8360bfb"
HISTORY = "e707fe514eb8247dcd3ec8cf5d46df613bd7ab9b"
IMPORT = "71b30ddb020a69ad5e517cb015a93937d373e07d"
ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "docs/integration/main_xxvii/source_index.json.gz"
# These paths have living editorial or generated versions. Their source versions
# remain at the donor commit and, for the four entrypoints, in verbatim archives.
LIVING = {
    "README.md", "docs/PI_NORMALITY_FRONTIER.md", "docs/CLAIM_LEDGER.md", "docs/ROADMAP.md",
    "docs/math_memory/CLAIM_CATALOG.json",
}


COLLISION = "research/2026-12-07/interferentia_global_observer"
LIVING.update(f"{COLLISION}/{name}.md" for name in ("README", "VALIDATION", "PROTOCOL"))


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def tree(ref):
    rows = git("ls-tree", "-rz", ref).decode().split("\0")
    result = {}
    for row in filter(None, rows):
        meta, path = row.split("\t", 1)
        mode, _, oid = meta.split()
        result[path] = (mode, oid)
    return result


def delta(parent, head):
    raw = git("diff-tree", "-r", "-z", "--no-commit-id", "--no-abbrev", "--no-renames", parent, head)
    fields = raw.decode().split("\0")
    changes = []
    for meta, path in zip(fields[::2], fields[1::2]):
        before_mode, after_mode, before, after, status = meta[1:].split()
        changes.append([path, status, before_mode, before, after_mode, after])
    return changes


def role(path):
    name = Path(path).name.lower()
    if any(w in name for w in ("validation", "receipt", "evidence", "results")):
        return "recorded validation"
    if any(w in name for w in ("hostile", "falsif", "counterexample", "failure")):
        return "adversarial material"
    if path.endswith((".py", ".lean", ".js", ".sh", ".mjs")):
        return "executable or formal source"
    return "source document or data"


def inventory():
    source_tree = tree(IMPORT)
    by_entry = defaultdict(list)
    for path, entry in source_tree.items():
        if path not in LIVING:
            by_entry[entry].append(path)
    records = {}
    variants = {}
    introductions = defaultdict(list)
    heads = []
    for merge in (HISTORY, IMPORT):
        parents = git("show", "-s", "--format=%P", merge).decode().split()
        heads.extend(parents[1:])
    if sorted(heads) != sorted(git("merge-base", "--independent", *heads).decode().split()):
        raise ValueError("donor cover contains comparable tips")
    log = git("log", "--format=%H %T %P", *heads, "--not", BASE).decode()
    for row in sorted(log.splitlines()):
        sha, tree_id, *parents = row.split()
        changes = delta(parents[0], sha)
        records[sha] = {"tree": tree_id, "parents": parents, "first_parent_changes": changes}
        for path, _, old_mode, old_blob, new_mode, new_blob in changes:
            if new_mode != "000000":
                for other in parents[1:]:
                    entry = git("ls-tree", other, "--", path).decode().split("\t", 1)[0].split()
                    if entry and (entry[0], entry[2]) == (new_mode, new_blob):
                        break
                else:
                    introductions[(path, new_mode, new_blob)].append(sha)
            for source, mode, blob in ((sha, new_mode, new_blob), (parents[0], old_mode, old_blob)):
                if mode == "000000":
                    continue
                key = (path, mode, blob)
                if key in variants:
                    continue
                destinations = by_entry.get((mode, blob), [])
                # Avoid equating the meaning of unrelated files with identical bytes.
                faithful = [p for p in destinations if p == path or p.endswith("/" + path)]
                if "/interferentia_global_observer/" in path:
                    for pr in (737, 738):
                        p = path.replace("/interferentia_global_observer/", f"/interferentia_global_observer_pr{pr}/")
                        if p in destinations:
                            faithful.append(p)
                kind = "source-commit" if not faithful else "checkout"
                variants[key] = [path, mode, blob, source, kind, sorted(set(faithful)), role(path)]
    return {
        "schema": 1, "baseline": BASE, "historical_merge": HISTORY, "research_merge": IMPORT,
        "maximal_donors": sorted(heads),
        "change_columns": ["path", "status", "before_mode", "before_oid", "after_mode", "after_oid"],
        "variant_columns": ["source_path", "mode", "oid", "witness_commit", "access", "checkout_paths", "artifact_kind", "nonbaseline_introductions"],
        "source_locator": "git show <witness_commit>:<source_path>. Each commit tree and all parents are retained.",
        "commits": records, "variants": [variants[key] + [introductions[key]] for key in sorted(variants)],
    }


def verify_integration(candidate):
    dossier = ROOT / "docs/integration/main_xxvii"
    manifest = json.loads((ROOT / "docs/SUCC_MAIN_XXVII_INTEGRATION_MANIFEST_2026-12-07.json").read_text())
    original = tree(BASE)
    allowed = LIVING | {"docs/principia_observatoris/README.md", "tests/test_triangle_genesis_repair.py"}
    for path, entry in original.items():
        if path not in allowed and candidate.get(path) != entry:
            sys.exit(f"unexpected baseline change at {path}")
    for path, record in manifest["archives"].items():
        if candidate.get(record["path"]) != original[path] or record["blob"] != original[path][1]:
            sys.exit(f"archived entrypoint differs: {path}")
    for packet in manifest["collision_policy"]["intact_observer_packets"].values():
        src = tree(packet["tree"])
        prefix = packet["destination"] + "/"
        actual = {p[len(prefix):]: v for p, v in candidate.items() if p.startswith(prefix)}
        if src != actual:
            sys.exit(f"original observer packet differs: {prefix}")
    by_head = defaultdict(dict)
    with (dossier / "path_dispositions.tsv").open() as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            path = row["original_path"]
            head = row["source_head"]
            if path in by_head[head]:
                sys.exit(f"duplicate endpoint row: {head}:{path}")
            by_head[head][path] = (row["status_against_merge_base"], row["git_object"])
            for dest in row["checkout_destinations"].split(" | "):
                if dest not in candidate or candidate[dest][1] != row["git_object"]:
                    sys.exit(f"endpoint bytes differ: {path} -> {dest}")
    heads = {sha for step in manifest["integration_commits"] for sha in step["donor_parents"]}
    if set(by_head) != heads:
        sys.exit("maximal donor endpoints differ")
    for head, declared in by_head.items():
        common = git("merge-base", BASE, head).decode().strip()
        expected = {row[0]: (row[1], row[5]) for row in delta(common, head)}
        if declared != expected:
            sys.exit(f"incomplete endpoint diff at {head}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--revision", default="HEAD")
    parser.add_argument("--audit-candidate", action="store_true", help="also replay every projected endpoint and protected baseline entry")
    args = parser.parse_args()
    data = inventory()
    encoded = json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
    if args.write:
        with INDEX.open("wb") as output, gzip.GzipFile(filename="", mode="wb", fileobj=output, mtime=0) as stream:
            stream.write(encoded)
    if gzip.decompress(INDEX.read_bytes()) != encoded:
        sys.exit("inventory differs from the source Git graph")
    candidate = tree(args.revision)
    if subprocess.run(["git", "merge-base", "--is-ancestor", IMPORT, args.revision], cwd=ROOT).returncode:
        sys.exit("revision does not carry the donor histories")
    for path, mode, blob, _, _, destinations, _, _ in data["variants"]:
        for dest in destinations:
            if candidate.get(dest) != (mode, blob):
                sys.exit(f"source mismatch at {dest} from {path} ({blob})")
    if args.audit_candidate:
        verify_integration(candidate)
    print(f"{len(data['maximal_donors'])} maximal tips, {len(data['commits'])} nonbaseline commits, "
          f"{len(data['variants'])} distinct path/mode/object versions verified at {args.revision}")


if __name__ == "__main__":
    main()
