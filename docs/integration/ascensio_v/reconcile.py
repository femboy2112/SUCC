#!/usr/bin/env python3
"""Capture the live Ascensio V cut and verify it from full local Git objects."""

import argparse
import ast
from collections import Counter
import csv
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess

from verify_intake import check, git


HERE = Path(__file__).resolve().parent
SNAPSHOT = HERE / "LIVE_INTAKE.json"
PLAN = 1247
REPOSITORY = "femboy2112/SUCC"
NAVIGATION = {"README.md"}
PI_ROUTE = "| What would prove normality of π? | "
TALISMAN_ROUTE = "[OPERATION TALISMAN](docs/ascensio/OPERATION_TALISMAN.md) · "
HARNESS = {
    "test_adelic_fibration", "test_affine_signal", "test_bipolar_gradation",
    "test_bipolar_navigation", "test_bipolar_regeneration", "test_causal_exhaustion",
    "test_causal_navigation", "test_causal_path_integral", "test_chronological_closure",
    "test_continuum_measurement", "test_fibonacci_solenoid", "test_ground_clocks",
    "test_pascal_extremal", "test_spectral_exhaustion", "test_spectral_rigidity",
    "test_staircase_shield", "test_ternary_odometer", "test_universal_activation",
    "test_valence_yonedanae",
}
HARNESS_ALIASES = {
    "test_continuum_measurement": ("continuum", "extremal_pascal", "om_core"),
    "test_fibonacci_solenoid": ("extremal_pascal", "fibonacci_solenoid"),
    "test_pascal_extremal": ("extremal_pascal",),
    "test_spectral_exhaustion": ("continuum", "extremal_pascal", "om_core", "spectral_exhaustion"),
}
PARKED = {
    "35a7ce61660dabdd5c0687fd2161507a3642af6f",
    "4862a913c703457064965dafe32c62c6265e98cb",
    "c8fc7ad900e8b9d3b519a8fb8e40668d695b4c41",
    "cae35ef9a05cb3b2948ab5e2c3f798c6eec792f2",
    "fa498a61ecf7bcfba8c61ac2aa0cb08b3cf995ba",
}
# A citation does not supply ancestry or verify the cited claim.
CROSS_READS = {
    1193: [1192],
    1194: [1193],
    1197: [1193],
    1199: [1193, 1196],
    1211: [1204, 1206, 1208],
    1228: [1221, 1223, 1226],
    1232: [1223, 1226],
}


def delta(base, head):
    fields = git("diff", "--raw", "--no-abbrev", "--no-renames", "-z", base, head).split("\0")
    check(fields[-1] == "", f"unterminated diff {base} {head}")
    for record, path in zip(fields[:-1:2], fields[1:-1:2]):
        old_mode, new_mode, old_blob, new_blob, status = record.removeprefix(":").split()
        yield [path, status, old_mode, new_mode, old_blob, new_blob]


def graph(data):
    incoming = data["incoming"]
    by_head = {row["head"]: row["pr"] for row in incoming}
    tips = git("merge-base", "--independent", *by_head).splitlines()
    check(set(tips) == {row["sha"] for row in data["tips"]}, "maximal Git heads differ")
    walk = git("rev-list", "--topo-order", "--reverse", "--parents", *tips,
               "^" + data["main"]).splitlines()
    frontier = {}
    nearest = {}
    commits = {}
    for line in walk:
        commit, *parents = line.split()
        commits[commit] = parents
        origins = set().union(*(frontier.get(parent, set()) for parent in parents))
        if commit in by_head:
            number = by_head[commit]
            # Remove heads reached by another candidate parent.
            reduced = [] if not origins else git(
                "merge-base", "--independent", *(row["head"] for row in incoming
                                                if row["pr"] in origins)).splitlines()
            nearest[number] = sorted(by_head[head] for head in reduced)
            frontier[commit] = {number}
        else:
            frontier[commit] = origins
    return sorted(by_head[head] for head in tips), commits, nearest


def pinned_inventory(data):
    tips, commits, nearest = graph(data)
    result = []
    for row in data["incoming"]:
        number, base, head = row["pr"], row["base"], row["head"]
        changes = sorted(delta(base, head))
        check({entry[0] for entry in changes} == set(row["paths"]), f"#{number} paths")
        result.append({
            "pr": number, "base": base, "head": head,
            "git_parents": commits[head],
            "nearest_donor_ancestors": nearest[number],
            "comparison_pr": row["comparison_pr"],
            "fork": git("merge-base", base, head).strip(),
            "packets": [str(Path(path).parent) for path in row["primary_files"]],
            "test_paths": [entry[0] for entry in changes if entry[0].startswith("tests/")],
            "receipt_paths": [entry[0] for entry in changes
                              if "receipt" in Path(entry[0]).name.lower()],
            "manifests": [entry[0] for entry in changes if entry[0].endswith("/SHA256SUMS")],
            "cross_reads": CROSS_READS.get(number, []),
            "review": row["review"],
            "changes": changes,
        })
    return {"tips": tips, "commits": commits, "incoming": result}


def capture(data, live_prs, refs, main, plan_head):
    live = {row["number"]: row for row in json.loads(live_prs.read_text())}
    plan = live[PLAN]
    check(plan["merged_at"] and plan["merge_commit_sha"] == main, "pin main at the plan merge")
    parents = git("show", "-s", "--format=%P", main).split()
    check(len(parents) == 2 and parents[1] == plan["head"]["sha"] == plan_head,
          "the tested planning head is not the second merge parent")
    expected = set(range(1015, PLAN + 1))
    check(set(live) == expected, f"unreviewed live PR number delta {set(live) ^ expected}")
    prior = []
    observed = []
    for frozen in data["prior_heads"] + data["incoming"]:
        number = frozen["pr"]
        row = live[number]
        check(row["head"]["sha"] == frozen["head"], f"review moved head #{number}")
        check(row["head"]["repo"] == row["base"]["repo"] == REPOSITORY, f"review fork #{number}")
        if "base" in frozen:
            check(row["base"]["ref"] == frozen["base_ref"], f"review retargeted comparison #{number}")
            if frozen["base_ref"] != "main":
                check(row["base"]["sha"] == frozen["base"], f"review moved comparison #{number}")
        entry = {"pr": number, "ref": row["head"]["ref"], "head": row["head"]["sha"],
                 "live_base": row["base"]["sha"], "state": row["state"], "draft": row["draft"]}
        if number < 1134:
            entry["disposition"] = "already reachable"
            prior.append(entry)
        else:
            entry["disposition"] = ("unchanged and pending" if row["state"] == "open"
                                    else "closed with retained source")
            observed.append(entry)
    ref_map = {ref: commit for commit, ref in
               (line.split(maxsplit=1) for line in refs.read_text().splitlines())}
    return {"schema": 1, "captured_at": datetime.now(timezone.utc).isoformat(),
            "main": main, "previous_main": parents[0], "plan_head": plan_head,
            "remote_refs": ref_map, "prior": prior, "observed_incoming": observed,
            "parked": sorted(PARKED), **pinned_inventory(data)}


def verify_snapshot(frozen, data):
    check(frozen["schema"] == 1, "snapshot version")
    recovered = pinned_inventory(data)
    for key, value in recovered.items():
        check(frozen[key] == value, f"Git inventory differs: {key}")
    prior = {row["pr"]: row["head"] for row in frozen["prior"]}
    check(prior == {row["pr"]: row["head"] for row in data["prior_heads"]}, "earlier donor pins")
    observed = {row["pr"]: row["head"] for row in frozen["observed_incoming"]}
    check(observed == {row["pr"]: row["head"] for row in data["incoming"]}, "live donor pins")
    refs, main = frozen["remote_refs"], frozen["main"]
    check(refs["refs/remotes/origin/main"] == main, "remote main receipt")
    check(git("show", "-s", "--format=%P", main).split() ==
          [frozen["previous_main"], frozen["plan_head"]], "planning merge parents")
    for row in frozen["prior"] + frozen["observed_incoming"]:
        ref = "refs/remotes/origin/" + row["ref"]
        check(refs.get(ref) == row["head"], f"inaccessible or moved ref #{row['pr']}")
    for head in (frozen["plan_head"], *prior.values()):
        git("merge-base", "--is-ancestor", head, main)
    exterior = set(git("rev-list", *sorted(set(refs.values())), "^" + main).splitlines())
    park = set(frozen["parked"])
    check(park == PARKED and exterior == set(recovered["commits"]) | park,
          "unaccounted remote-only history")


def verify_archive(frozen, data, archive, registry_head="HEAD"):
    lines = git("show", f"{registry_head}:docs/principia/SOURCES.tsv").splitlines()
    sources = {row["origin"]: row for row in csv.DictReader(lines, delimiter="\t")}
    joins = {}
    history = git("rev-list", "--first-parent", "--parents", "--reverse",
                  archive, "^" + frozen["main"]).splitlines()
    check(len(history) == len(data["tips"]), "unexpected first-parent archive history")
    previous = frozen["main"]
    for line, tip in zip(history, data["tips"]):
        commit, *parents = line.split()
        check(parents == [previous, tip["sha"]], f"invalid ancestry-preserving join #{tip['tip']}")
        joins[tip["tip"]] = commit
        previous = commit
    paths = {}
    public_docs = set(data["shared_documents"]) | NAVIGATION
    documents = {path: git("show", f"{archive}:{path}") for path in public_docs}
    live_docs = {path: content.splitlines() for path, content in documents.items()}
    transplant_docs = {1204: 17, 1206: 20, 1208: 23, 1211: 60}
    for row in frozen["incoming"]:
        number, base, head = row["pr"], row["base"], row["head"]
        git("merge-base", "--is-ancestor", head, archive)
        source = sources[str(number)]
        check((source["comparison"], source["head"]) == (base, head), f"source registry #{number}")
        for path, status, _, mode, _, blob in row["changes"]:
            check(status in {"A", "M"}, f"unexpected donor operation: #{number} {status} {path}")
            if path not in public_docs:
                expected = (mode, blob)
                check(paths.setdefault(path, expected) == expected,
                      f"conflicting original blobs: #{number} {path}")
            else:
                patch = git("diff", "--unified=0", base, head, "--", path)
                if path == "docs/ascensio/LEDGER.md" and number in transplant_docs:
                    added_lines = [line[1:] for line in patch.splitlines()
                                   if line.startswith("+") and not line.startswith("+++")]
                    check(len(added_lines) == transplant_docs[number], f"ledger splice size #{number}")
                    block = "\n".join(added_lines) + "\n"
                    check(documents[path].count(block) == 1, f"missing or repeated ledger splice #{number}")
                for hunk in patch.split("\n@@ ")[1:]:
                    added = [line[1:] for line in hunk.splitlines()
                             if line.startswith("+") and line[1:].strip()]
                    retained = iter(live_docs[path])
                    check(all(line in retained for line in added),
                          f"ledger block missing or reordered: #{number} {path}")
    tree = {}
    for record in git("ls-tree", "-r", "-z", archive).rstrip("\0").split("\0"):
        meta, path = record.split("\t", 1)
        mode, _, blob = meta.split()
        tree[path] = (mode, blob)
    for path, expected in paths.items():
        check(tree.get(path) == expected, f"live archive differs from original blob: {path}")
    for path in public_docs:
        # A newly created document has no old edition on the plan merge.
        exists = git("ls-tree", frozen["main"], "--", path)
        if exists:
            before = Counter(line for line in git("show", f"{frozen['main']}:{path}").splitlines()
                             if line.strip())
            after = Counter(live_docs[path])
            if path in NAVIGATION:
                old_route, = (line for line in before if line.startswith(PI_ROUTE))
                before[old_route] -= 1
                before[old_route.replace(PI_ROUTE, PI_ROUTE + TALISMAN_ROUTE, 1)] += 1
            check(not before - after, f"old ledger text omitted: {path}")
    print(f"{len(joins)} ancestry-preserving joins; {len(paths)} source paths retain exact mode and blob.")
    for number, sha in sorted(joins.items()):
        print(f"#{number}: {sha}")


def wrapper_payload(source, migrated, aliases=()):
    module = ast.parse(source)
    packet, = (node for node in module.body if isinstance(node, ast.Assign)
               and any(isinstance(target, ast.Name) and target.id == "PACKET"
                       for target in node.targets))
    test_class, = (node for node in module.body if isinstance(node, ast.ClassDef))
    method, = (node for node in test_class.body
               if isinstance(node, ast.FunctionDef) and node.name.startswith("test_"))
    if migrated:
        context, = method.body
        check(isinstance(context, ast.With), "expected the test-local import context")
        arguments = ", ".join(("PACKET", *(repr(name) for name in aliases)))
        expected = ast.parse(f"with packet_imports({arguments}): pass").body[0].items[0]
        check(len(context.items) == 1 and ast.dump(context.items[0]) == ast.dump(expected),
              "unexpected import context")
    else:
        _, context = method.body
        check(isinstance(context, ast.Try), "expected the archived packet import guard")
    method.body = context.body
    return ast.dump(packet), ast.dump(test_class)


def verify_live(data, archive, head):
    git("merge-base", "--is-ancestor", archive, head)
    outside = set(git("rev-list", *sorted(PARKED), "^" + git("rev-parse", head).strip()).splitlines())
    check(PARKED <= outside, "historical parked work entered the integration")
    allowed_docs = set(data["shared_documents"]) | NAVIGATION
    donor_paths = {path for row in data["incoming"] for path in row["paths"]}
    changed = {row[0] for row in delta(archive, head)} & donor_paths
    harness_paths = {f"tests/{name}.py" for name in HARNESS}
    check(changed - allowed_docs == harness_paths,
          f"unexpected live differences: {(changed - allowed_docs) ^ harness_paths}")
    for path in sorted(harness_paths):
        original = wrapper_payload(git("show", f"{archive}:{path}"), False)
        aliases = HARNESS_ALIASES.get(Path(path).stem, ())
        current = wrapper_payload(git("show", f"{head}:{path}"), True, aliases)
        check(original == current, f"live fixture, identity or test body differs: {path}")
    print(f"{len(harness_paths)} scoped import adapters retain the exact fixture and test trees.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capture", metavar=("PRS", "REMOTE_REFS"), nargs=2, type=Path)
    parser.add_argument("--main", help="Main at the plan merge, required with --capture.")
    parser.add_argument("--plan-head", help="The tested planning PR head, required with --capture.")
    parser.add_argument("--archive", help="Verify the pinned archive assembly commit.")
    parser.add_argument("--live", help="Also compare the settled tree with the archive assembly.")
    args = parser.parse_args()
    data = json.loads((HERE / "intake.json").read_text())
    if args.capture:
        if not args.main or not args.plan_head:
            parser.error("--capture requires --main and --plan-head")
        frozen = capture(data, *args.capture, args.main, args.plan_head)
    else:
        frozen = json.loads(SNAPSHOT.read_text())
    verify_snapshot(frozen, data)
    if args.capture:
        SNAPSHOT.write_text(json.dumps(frozen, indent=2, ensure_ascii=False) + "\n")
    if args.archive:
        verify_archive(frozen, data, args.archive, args.live or "HEAD")
    if args.live:
        if not args.archive:
            parser.error("--live requires --archive")
        verify_live(data, args.archive, args.live)
    print(f"{len(frozen['prior'])} earlier origins, {len(frozen['incoming'])} incoming origins, "
          f"{len(frozen['commits'])} donor commits, {len(frozen['parked'])} parked commits.")


if __name__ == "__main__":
    main()
