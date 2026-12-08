"""Check the frozen Main XXVII donor census using the local Git database."""

import argparse
import gzip
import hashlib
import json
import subprocess
from collections import Counter, defaultdict
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def git(*args, data=None):
    return subprocess.check_output(["git", "-C", str(ROOT), *args], input=data)


def lines(*args):
    return git(*args).decode().splitlines()


def check(condition, description):
    if not condition:
        raise ValueError(description)


def check_git_patches(source_heads, commits):
    command = [
        "git", "-C", str(ROOT), "-c", "diff.algorithm=myers", "log",
        "--stdin", "--no-merges", "--format=medium", "--no-ext-diff",
        "--no-textconv", "--no-renames", "--full-index", "--binary", "-p", "--root",
    ]
    with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE) as log:
        log.stdin.write(("\n".join(source_heads) + "\n").encode())
        log.stdin.close()
        pairs = subprocess.check_output(
            ["git", "patch-id", "--stable"], stdin=log.stdout, cwd=ROOT
        )
        log.stdout.close()
        check(log.wait() == 0, "git log failed during patch comparison")
    actual = {}
    for line in pairs.decode().splitlines():
        patch, oid = line.split()
        actual[oid] = patch
    expected = {oid: row["patch_id"] for oid, row in commits.items() if row["patch_id"]}
    check(expected == actual, "commit patch IDs differ")


def check_pr_range(pr, delta):
    n = pr["number"]
    head, base = pr["head"]["sha"], pr["base"]["sha"]
    bases = lines("merge-base", "--all", base, head)
    check(bases == [pr["merge_base"]] == [delta["merge_base"]], f"PR {n}: merge base")
    commits = sorted(lines("rev-list", head, "^" + base))
    check(commits == delta["commits"], f"PR {n}: commit range")
    raw = git("diff", "--raw", "--no-abbrev", "--no-renames", "-z", bases[0], head)
    entries = raw.split(b"\0")
    check(entries[-1] == b"" and len(entries) % 2 == 1, f"PR {n}: raw diff")
    paths = []
    for meta, path in zip(entries[:-1:2], entries[1::2]):
        paths.append([path.decode(), *meta.decode()[1:].split()])
    check(paths == delta["paths"], f"PR {n}: paths, file modes or objects")
    patch = git(
        "diff", "--no-ext-diff", "--no-textconv", "--no-renames",
        "--full-index", "--binary", "--diff-algorithm=myers", bases[0], head,
    )
    digest = git("patch-id", "--stable", data=patch).decode().split()
    check((digest[0] if digest else None) == pr["net_stable_patch_id"], f"PR {n}: patch ID")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", default="HEAD", help="commit to test for complete coverage")
    parser.add_argument("--deep", action="store_true", help="recompute every PR diff and commit patch ID")
    args = parser.parse_args()

    prs = json.loads((HERE / "pr_dispositions.json").read_text())
    refs = json.loads((HERE / "ref_dispositions.json").read_text())
    blob = (HERE / prs["delta_index"]["path"]).read_bytes()
    check(hashlib.sha256(blob).hexdigest() == prs["delta_index"]["sha256"], "PR delta index digest")
    index = json.loads(gzip.decompress(blob))
    main_sha, anchor = refs["baseline"], refs["coverage_commit"]
    check((main_sha, anchor) == (prs["baseline"], prs["coverage_commit"]), "census anchors differ")
    check(refs["remote_refs"]["HEAD"] == refs["remote_refs"]["refs/heads/main"] == main_sha, "baseline ref")
    donors = refs["source_heads"]
    coverage = set(lines("rev-list", args.candidate))
    source_coverage = set(lines("rev-list", anchor))
    check(donors.keys() <= source_coverage, "source assembly lacks a donor")
    result_anchor = refs["merge_result_coverage_commit"]
    actual_results = refs["actual_github_merge_results"]
    check(result_anchor in coverage, "candidate lacks the original merge result recovery")
    check(actual_results.keys() <= set(lines("rev-list", result_anchor)), "incomplete actual merge-result history")
    baseline = set(lines("rev-list", main_sha))
    check(anchor in coverage and donors.keys() <= coverage, "candidate lacks a recorded donor")
    commits = index["commits"]
    log = git(
        "log", "--format=%H%x09%T%x09%P", "--stdin", data=("\n".join(donors) + "\n").encode()
    )
    history = {}
    for row in log.decode().splitlines():
        oid, tree, parents = row.split("\t")
        history[oid] = tree
        check(commits[oid]["tree"] == tree and commits[oid]["parents"] == parents.split(), f"{oid}: commit")
    check(history.keys() == commits.keys(), "source history OIDs differ")
    maxima = set(lines("merge-base", "--independent", *(donors.keys() - baseline)))
    check(maxima == refs["maximal_donors"].keys(), "maximal cover differs")
    covers = {oid: set() for oid in donors if oid not in baseline}
    for tip in maxima:
        for oid in set(lines("rev-list", tip, "^" + main_sha)) & covers.keys():
            covers[oid].add(tip)
    for oid, record in donors.items():
        check(record["tree"] == history[oid], f"{oid}: donor tree")
        if oid in covers:
            check(covers[oid] == set(record["maximal_cover"]), f"{oid}: donor cover")
    baseline_trees = defaultdict(list)
    baseline_patches = defaultdict(list)
    for oid in sorted(baseline):
        baseline_trees[history[oid]].append(oid)
        patch = commits[oid]["patch_id"]
        if patch:
            baseline_patches[patch].append(oid)
    for oid in donors.keys() - baseline:
        record = donors[oid]
        check(record["baseline_identical_tree_commits"] == baseline_trees[history[oid]], f"{oid}: tree matches")
        patch = commits[oid]["patch_id"]
        check(record["head_patch_baseline_matches"] == baseline_patches[patch], f"{oid}: patch matches")
    local = refs["local_refs"]
    for name, oid in refs["remote_refs"].items():
        if name.startswith("refs/heads/"):
            check(local["refs/remotes/origin/" + name[11:]]["oid"] == oid, name)
        if name.startswith("refs/pull/") and name.endswith("/head"):
            check(local["refs/audit-pull/" + name.split("/")[2]]["oid"] == oid, name)
    rows = prs["pull_requests"]
    numbers = {pr["number"] for pr in rows}
    check(len(numbers) == len(rows) == sum(prs["rest_page_sizes"]), "PR pagination or duplicate PR")
    check(numbers == set(map(int, index["pulls"])), "PR index membership")
    lo, hi = prs["number_range"]
    check(set(range(lo, hi + 1)) - numbers == set(prs["ordinary_issue_numbers_within_range"]),
          "issue-number gaps")
    check(Counter(pr["status"] for pr in rows) == prs["graphql_total_counts"], "GitHub status counts")
    missing = []
    for pr in rows:
        n, head, base = pr["number"], pr["head"]["sha"], pr["base"]["sha"]
        check(head in donors and base in history and pr["head_tree"] == history[head], f"PR {n}: endpoints")
        advertised = refs["remote_refs"].get(f"refs/pull/{n}/head")
        if advertised is None:
            missing.append(n)
        else:
            check(advertised == head, f"PR {n}: advertised/API head mismatch")
        if pr["status"] == "open":
            merge = refs["remote_refs"][f"refs/pull/{n}/merge"]
            check(refs["github_generated_merges"][merge]["parents"] == [base, head], f"PR {n}: preview parents")
        if pr["status"] == "closed without merge":
            preview = refs["closed_without_merge_previews"][pr["merge_commit_sha"]]
            check(preview["parents"][1] == head and set(preview["parents"]) <= history.keys(),
                  f"PR {n}: historical preview parents")
        if pr["status"] == "merged":
            result_oid = pr["merge_commit_sha"]
            result = refs["actual_github_merge_results"][result_oid]
            check(n in result["prs"], f"PR {n}: actual merge result")
            check(result["source_head_reachable"] == (result_oid in history), f"PR {n}: merge result provenance")
            check(set(result["parents"]) <= history.keys(), f"PR {n}: merge result parents")
            actual = lines("show", "-s", "--format=%T%x09%P", result_oid)[0].split("\t")
            check(actual == [result["tree"], " ".join(result["parents"])], f"PR {n}: historical result object")
        delta = index["pulls"][str(n)]
        github = pr["github_comparison"]
        check(pr["base_range_commits"] == github["commits"], f"PR {n}: GitHub commit count")
        check(pr["delta_paths_no_renames"] == github["changedFiles"], f"PR {n}: GitHub file count")
        check(pr["net_patch_matches_baseline_commits"] == baseline_patches[pr["net_stable_patch_id"]],
              f"PR {n}: matching net patches")
        if head not in baseline:
            check(pr["baseline_identical_tree_commits"] == baseline_trees[history[head]], f"PR {n}: tree matches")
            check(set(pr["maximal_cover"]) == covers[head], f"PR {n}: exact maximal cover")
        check(len(delta["commits"]) == pr["base_range_commits"], f"PR {n}: commit count")
        check(len(delta["paths"]) == pr["delta_paths_no_renames"], f"PR {n}: path count")
        if args.deep:
            check_pr_range(pr, delta)
    check(missing == prs["missing_advertised_pr_heads"], "API-only head list")
    for path, oid in refs["historical_receipt_blobs_at_baseline"].items():
        check(lines("rev-parse", f"{main_sha}:{path}") == [oid], path)
    if args.deep:
        check_git_patches(donors, commits)
    print(f"{len(rows)} PRs, {len(donors)} distinct source heads, {len(history)} commits, "
          f"{len(maxima)} maximal non-baseline tips and {len(actual_results)} original merge results. Coverage at {lines('rev-parse', args.candidate)[0]}.")
    if args.deep:
        print("Recomputed all PR deltas, net patch IDs and non-merge commit patch IDs.")


if __name__ == "__main__":
    main()
