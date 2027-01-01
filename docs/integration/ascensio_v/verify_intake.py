#!/usr/bin/env python3
"""Check the Ascensio V intake through #1246, optionally against local Git.

This historical snapshot says nothing about later pushes, proof status, or
the final integration tree. Run from the project root with --git and all
donor objects present. No refs are fetched or updated.
"""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys


# Canonical JSON fingerprint for this fixed intake, independent of indentation.
SNAPSHOT = "cf535bee79875c17567a2867896f52960efcfdf16cc1f36d1452ea8f52d306f7"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def verify(data):
    main = data["main"]
    old = {r["pr"]: r for r in data["prior_heads"]}
    prs = {r["pr"]: r for r in data["incoming"]}
    check(set(old) == set(range(1015, 1134)) and all(r["archived"] for r in old.values()),
          "prior archive coverage")
    check(set(prs) == set(range(1138, 1247)), "incoming PR coverage")
    paths = defaultdict(list)
    primary = []
    leaves = set(prs)
    for i, r in sorted(prs.items()):
        parent = r["comparison_pr"]
        check(parent == 0 or parent in prs and parent < i, f"#{i} comparison PR")
        check(r["base"] == (prs[parent]["head"] if parent else main), f"#{i} base")
        leaves.discard(parent)
        check(r["files"] == len(r["paths"]) == len(set(r["paths"])), f"#{i} paths")
        check(set(r["primary_files"]) <= set(r["paths"]), f"#{i} primary records")
        primary.extend(p.rsplit("/", 1)[0] for p in r["primary_files"])
        for path in r["paths"]:
            paths[path].append(i)

    for tip in data["tips"]:
        i = tip["tip"]
        check(i in leaves and tip["sha"] == prs[i]["head"], f"#{i} tip")
        leaves.remove(i)
        chain = []
        while i:
            chain.append(i)
            i = prs[i]["comparison_pr"]
        check(chain[::-1] == tip["chain_from_main"], f"#{chain[0]} chain")
        check(tip["ahead_of_main"] == sum(prs[j]["commits"] for j in chain)
              and tip["behind_main"] == 0, f"#{chain[0]} counts")
    check(not leaves, f"missing tips {sorted(leaves)}")
    check(len(set(primary)) == len(primary) and
          set(primary) == {p.rsplit("/", 1)[0] for p in paths if p.startswith("research/")},
          "packet coverage")
    shared = {p: ids for p, ids in paths.items() if len(ids) > 1}
    for p, ids in data["shared_documents"].items():
        check(shared.pop(p) == ids, f"shared document {p}")
    for row in data["identical_transplants"]:
        p = row["path"]
        check(shared.pop(p) == [row["origin_pr"], row["copied_by"]], f"transplant {p}")
    check(not shared, f"unclassified overlaps {sorted(shared)}")
    archived_open = sum(r["open"] for r in old.values())
    counts = dict(open=archived_open + len(prs), open_matches=archived_open,
                  incoming_prs=len(prs), pr_relative_commit_sum=sum(r["commits"] for r in prs.values()),
                  distinct_changed_paths=len(paths), unique_packet_directories=len(primary),
                  paths_by_top_level=Counter(p.split("/")[0] for p in paths),
                  manifest_paths=sum(p.endswith("/SHA256SUMS") for p in paths),
                  split_parts=sum(".part-" in p for p in paths))
    check(counts == data["counts"], f"inventory counts differ from {counts}")
    raw = json.dumps(data, sort_keys=True, separators=(",", ":")).encode()
    check(sha256(raw).hexdigest() == SNAPSHOT, "snapshot fingerprint mismatch")


def git(*args, binary=False):
    env = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="",
               GIT_NO_REPLACE_OBJECTS="1", GIT_OPTIONAL_LOCKS="0")
    return subprocess.check_output(["git", *args], env=env, text=not binary)


def verify_sources(data, sources):
    """Check the exact scope of the earlier sparse replay, before any Git reads."""
    pins = {r["pr"]: r["head"] for r in data["incoming"]}
    pins[0] = data["main"]
    expected = {p for r in data["incoming"] for p in r["paths"] if p.startswith("tests/")}
    expected.add("tests/test_ascensio_observers.py")
    check(len(sources) == 363 and {p for p in sources if p.startswith("tests/")} == expected,
          "sparse replay coverage")
    for path, row in sources.items():
        check(row["source_commit"] == pins[row["pr"]], f"replay origin {path}")
        check(row["bytes"] > 0 and len(bytes.fromhex(row["sha256"])) == 32, f"digest {path}")


def compare(base, head, behind, ahead):
    counts = git("rev-list", "--left-right", "--count", f"{base}...{head}")
    check(list(map(int, counts.split())) == [behind, ahead], f"ancestry {base}...{head}")


def verify_git(data, sources):
    check(git("rev-parse", "--is-shallow-repository").strip() == "false", "need full history")
    main = data["main"]
    dag = json.loads(git("cat-file", "blob", f"{main}:{data['prior_audit']}"))
    check({int(k): v["head"] for k, v in dag["nodes"].items()} ==
          {r["pr"]: r["head"] for r in data["prior_heads"]}, "archived DAG pins")
    check(sorted(dag["tips"]) == sorted(r["pr"] for r in data["prior_tip_comparisons"]),
          "archived tips")
    for r in data["prior_tip_comparisons"]:
        compare(main, r["head"], r["behind_main"], 0)
    for r in data["tips"]:
        compare(main, r["sha"], 0, r["ahead_of_main"])

    copied = {}
    for r in data["identical_transplants"]:
        for i in (r["origin_pr"], r["copied_by"]):
            copied[i, r["path"]] = r["blob"]
    for r in data["incoming"]:
        i, base, head = r["pr"], r["base"], r["head"]
        compare(base, head, 0, r["commits"])
        raw = git("diff-tree", "-r", "--no-renames", "--no-commit-id",
                  "--no-abbrev", "--raw", "-z", base, head, "--")
        fields = raw.rstrip("\0").split("\0")
        check(len(fields) == 2 * r["files"] and set(fields[1::2]) == set(r["paths"]),
              f"#{i} changed paths")
        for info, path in zip(fields[::2], fields[1::2]):
            if (i, path) in copied:
                blob = copied[i, path]
                check(info.split()[3] == blob and git("cat-file", "-t", blob).strip() == "blob",
                      f"#{i} donor blob {path}")
    for path, row in sources.items():
        blob = git("cat-file", "blob", f"{row['source_commit']}:{path}", binary=True)
        check(len(blob) == row["bytes"] and sha256(blob).hexdigest() == row["sha256"],
              f"replay source {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--git", action="store_true", help="also check pinned local Git objects")
    parser.add_argument("--manifest", type=Path, default=Path(__file__).with_name("intake.json"))
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
        verify(data)
        sources = json.loads(Path(__file__).with_name("source_map.json").read_text(encoding="utf-8"))
        verify_sources(data, sources)
        print("Intake OK: 119 archived heads, 109 incoming PRs, 12 tips, 1,308 paths, 124 packets.")
        if args.git:
            verify_git(data, sources)
            print("Local Git OK: pinned comparisons, changed paths, 30 copied blobs and 363 replay files.")
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        print(f"Intake verification failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
