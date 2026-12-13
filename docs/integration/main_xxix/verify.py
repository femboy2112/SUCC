"""Recompute coverage from frozen inputs, with no remote or write access by default.

Run from a complete checkout of the integration or any descendant. The immutable
anchor is the last research tree before the editorial dossier. The script can
also run against that commit alone when preparing the dossier. Regeneration
requires explicit --write. Git diff and patch records use Git's native format.
"""
import argparse
from collections import Counter, defaultdict
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ZERO = "0" * 40


def git(*args, data=None):
    return subprocess.check_output(["git", *args], cwd=ROOT, input=data)


def require(test, diagnostic):
    if not test:
        raise ValueError(diagnostic)


def table(header, rows):
    stream = io.StringIO()
    w = csv.writer(stream, delimiter="\t", lineterminator="\n")
    w.writerow(header.split())
    w.writerows(rows)
    return stream.getvalue().encode()


def tree(rev):
    records = {}
    for line in git("ls-tree", "-r", "-z", rev).decode().split("\0"):
        if line:
            mode, _, rest = line.split(" ", 2)
            oid, name = rest.split("\t", 1)
            records[name] = (mode, oid)
    return records


def indexed_rows(path):
    with (HERE / path).open(encoding="utf8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def compute():
    spec = json.loads((HERE / 'snapshot.json').read_text(encoding='utf8'))
    base, head = spec["base"], spec["anchor"]
    branches = indexed_rows("BRANCHES.tsv")
    prs = indexed_rows("PR_DISPOSITIONS.tsv")
    refs = {r["branch"]: r["tip"] for r in branches}
    numbers = {int(r["number"]): r["tip"] for r in prs}
    require(len(refs) == len(branches) == spec["branches"] and refs["main"] == base, "branch set")
    require(len(numbers) == len(prs) == spec["pulls"], "PR set")
    for fname in ("BRANCHES.tsv", "PR_DISPOSITIONS.tsv"):
        raw = (HERE / fname).read_bytes()
        require(hashlib.sha256(raw).hexdigest() == spec["sha256"][fname], fname)
    require(git("rev-parse", "--is-shallow-repository").strip() == b"false", "full clone required")
    # Topological order permits exact reachability by bit-set union. Tree and
    # ordered parent IDs give the whole provenance DAG including merge commits.
    rows = git("log", "--topo-order", "--reverse", "--format=%H %T %P", head).decode().splitlines()
    graph = {}
    ancestor = {}
    commits = []
    for row in rows:
        h, t, *parents = row.split()
        mask = 1 << len(commits)
        for a in parents:
            mask |= ancestor[a]
        ancestor[h] = mask
        commits.append(h)
        graph[h] = (t, parents)
    require(head in graph and base in graph, "missing ancestry")
    anchors = set(refs.values()) | set(numbers.values()) | set(spec["unlisted"])
    require(anchors <= graph.keys(), f"missing tip(s) {anchors-graph.keys()}")
    baseline = ancestor[base]

    def contained(h, tip):
        return (ancestor[h] & ancestor[tip]) == ancestor[h]

    def maxima(mask):
        while mask:
            h = commits[mask.bit_length()-1]
            yield h
            mask &= ~ancestor[h]

    def bases(a, b):
        return ",".join(sorted(maxima(ancestor[a] & ancestor[b]))) or "-"

    donors = anchors - {refs[spec["branch"]], numbers[spec["pr"]], head}
    maximal = set(maxima(sum_mask(ancestor[x] & ~baseline for x in donors)))
    require(maximal == set(spec["maximal"]), "independent donor mismatch")
    require(all(contained(x, head) for x in maximal), "uncovered maximal tip")
    require(anchors <= set(git("rev-list", "HEAD").decode().split()), "tip absent from checkout history")
    counts = defaultdict(Counter)
    for name, records, key in (("branch", branches, "branch"), ("pr", prs, "number")):
        for r in records:
            h = r["tip"]
            is_self = (r[key] == str(spec[name]))
            if is_self:
                kind, via = "INTEGRATION", head
            elif contained(h, base):
                kind, via = "BASE_ANCESTRY", base
            else:
                via = ",".join(sorted(x for x in maximal if contained(h, x)))
                kind = "MAXIMAL" if h in maximal else "INHERITED"
            require(via and (kind, via) == (r["disposition"], r["via"]), r)
            require(r["tree"] == graph[h][0], r)
            require(r["merge_bases"] == bases(h, r.get("base_sha", base)), r)
            require(int(r["beyond_main"]) == (ancestor[h] & ~baseline).bit_count(), r)
            if name == 'branch':
                related = ",".join(str(i) for i in sorted(numbers) if numbers[i] == h)
                require(related == r["pr_same_tip"], r)
                also = ",".join(sorted(k for k,v in refs.items() if k != r[key] and v == h)) or "-"
                require(also == r["same_tip_as"], r)
            counts[name][kind] += 1

    # First-parent changes reconstruct each child. Side parents have their own
    # records and remain addressable even for historical conflict resolutions.
    identities = git("log", "--no-merges", "--binary", "--full-index",
                     "--pretty=format:%H", "--no-renames", "-p", head)
    patch = {h: p for p, h in (x.split() for x in git("patch-id", "--stable", data=identities).decode().splitlines())}
    patch_groups = defaultdict(list)
    for h,p in patch.items():
        patch_groups[p].append(h)
    outputs = {}
    outputs["DAG.tsv.gz"] = table("commit tree parents stable_patch",
        ((h, graph[h][0], ",".join(graph[h][1]), patch.get(h,"-")) for h in sorted(graph)))
    outputs["PATCH_GROUPS.tsv"] = table("stable_patch commits",
        ((p, ",".join(sorted(hs))) for p,hs in sorted(patch_groups.items()) if len(hs)>1))
    batched = "".join(" ".join([h]+graph[h][1][:1])+"\n" for h in sorted(graph))
    lines = git("-c","core.quotePath=false","diff-tree","--stdin","--root","-r",
                "--raw","--no-abbrev","-M50%","-l0",data=batched.encode()).decode().splitlines()
    projection = tree(head)
    by_blob = defaultdict(list)
    for path, value in projection.items():
        by_blob[value].append(path)
    changes = []
    unique = Counter()
    for line in lines:
        if not line.startswith(":"):
            h = line
            require(h in graph, h)
            continue
        info, *paths = line.split("\t")
        m0, m1, a, b, action = info[1:].split()
        path = paths[-1]
        if b == ZERO:
            # Exact preimage is in the first parent. The deletion itself is history.
            status, destination = "DELETION", graph[h][1][0] + ":" + paths[0]
        elif projection.get(path) == (m1,b):
            status, destination = "SAME", path
        elif (m1,b) in by_blob:
            status, destination = "OTHER_PATH", ",".join(by_blob[m1,b])
        else:
            status, destination = "HISTORY", h + ":" + path
        changes.append((h,action,m0,a,paths[0],m1,b,path,status,destination))
        counts["events"][status] += 1
        if not contained(h,base) and h not in spec['editorial']:
            unique[status] += 1
    outputs["CHANGES.tsv.gz"] = table("commit delta old_mode old_object old_path mode object path at_anchor destination",changes)
    # Audit the complete net change for each maximal tip. Verify the original
    # donor, the named relocation and the current bytes separately from patch ID.
    original = tree(base)
    policies = {r['path']:r for r in indexed_rows("VARIANTS.tsv")}
    net = []
    used = set()
    for h in sorted(maximal):
        merge_base = bases(h,base)
        require(len(merge_base)==40, "ambiguous base "+h)
        for record in git("diff","--raw","--no-abbrev","--no-renames",merge_base,h).decode().splitlines():
            info,path = record.split("\t")
            m0,m,a,b,flag = info[1:].split()
            target = path
            label = "IDENTICAL"
            if h in spec['unlisted']:
                target = path.replace("/principia_matricum/", "/principia_matricum_et_liminis/")
                label = "RELOCATED"
            require(flag in ("M","A"),record)
            if projection.get(target) != (m,b):
                policy = policies[path]
                used.add(path)
                label = policy["resolution"]
                require(b in policy['sources'].split(","),record)
                require(projection[target] == (m,policy["anchor_blob"]),record)
            require(m == projection[target][0],record)
            net.append((h,merge_base,flag,m0,a,path,m,b,label,target,projection[target][1]))
            counts["net"][label] += 1
    require(used==set(policies),"unexercised policy")
    outputs["DONORS.tsv"] = table("tip merge_base change old_mode old_object path mode source_object resolution destination anchor_object",net)
    # Protect the old archive, the import contract and the new research packets.
    live = tree("HEAD")
    for path,val in projection.items():
        if path.startswith(("research/", "validation/", "observational_succ/", "tests/", "formal/", "provenance/", "scripts/", ".github/")):
            require(live.get(path) == val, "unexpected post-anchor change "+path)
    for path,val in original.items():
        if path.startswith(("research/", "docs/archive/", "validation/", "observational_succ/", "tests/", "formal/", "provenance/", "scripts/", ".github/")):
            require(projection.get(path) == val, "mutated baseline "+path)
    counts["new_events"] = unique
    report = dict(counts, commits=len(commits), base_commits=baseline.bit_count(),
                  distinct_tips=len(set(refs.values())), unique_donors=len(maximal),
                  repeated_patch_groups=sum(len(x)>1 for x in patch_groups.values()),
                  first_parent_events=len(changes), path_changes=len({x[5] for x in net}))
    outputs["coverage.json"] = (json.dumps(report,indent=2,sort_keys=True)+"\n").encode()
    return outputs


def sum_mask(items):
    result = 0
    for m in items:
        result |= m
    return result


def supplement(write):
    """Verify every new tip between the original snapshot and this edition."""
    delta = json.loads((HERE / 'SUPPLEMENT.json').read_text(encoding='utf8'))
    prior = delta["prior"]
    live = tree('HEAD')
    all_history = set(git('rev-list','HEAD').decode().split())
    protected = set(tree(prior))
    spec = json.loads((HERE / "snapshot.json").read_text(encoding="utf8"))
    pins = {int(r["origin"]): r for r in indexed_rows("../../principia/SOURCES.tsv")
            if r["origin"].isdigit()}
    branches = {r["branch"]:r["tip"] for r in indexed_rows("BRANCHES.tsv")}
    pulls = {int(r["number"]):r["tip"] for r in indexed_rows("PR_DISPOSITIONS.tsv")}
    require(spec["anchor"] in git("rev-list",prior).decode().split(),"prior ancestry")
    edits = []
    steps = []
    for row in delta['donors']:
        tip, old = row['tip'], row['from']
        number, branch = row["pr"], row["branch"]
        require(pins[number]["head"] == tip and pins[number]["comparison"] == row["base_sha"], row)
        require(branches.get(branch, old) == old and pulls.get(number,old) == old, row)
        branches[branch] = pulls[number] = tip
        require(tip in all_history and prior in all_history, row)
        comparison = {909: delta["first_merge"], 910: pins[909]["head"], 911: pins[910]["head"]}.get(number, prior)
        require(git('merge-base',tip,comparison).decode().strip() == old, row)
        commits = git('log','--topo-order','--reverse','--format=%H %T %P',old+'..'+tip)
        require(commits, 'empty supplement')
        for line in commits.decode().splitlines():
            h,t,*parents = line.split()
            steps.append((row['branch'],row['pr'],h,t,','.join(parents)))
            changes = git('diff','--raw','--no-abbrev','--no-renames',parents[0],h)
            for event in changes.decode().splitlines():
                info, path = event.split('\t')
                m0,m,a,b,flag = info[1:].split()
                require(path.startswith(row['prefix']) and path not in protected, path)
                require(flag in ('A','M'), event)
                status = 'IDENTICAL' if live.get(path) == (m,b) else 'HISTORY'
                edits.append((h,flag,m0,a,m,b,path,status))
        net = tree(tip)
        for path in {event[6] for event in edits if event[6].startswith(row['prefix'])}:
            require(path in net and live.get(path) == net[path], path)
        require({p for p in net if p.startswith(row['prefix'])} ==
                {p for p in live if p.startswith(row['prefix'])}, row)
    # Check the post-906 / pre-908 observation. This immutable local replay
    # verifies custody. The GitHub links are the evidence of remote PR state.
    for name in ("BRANCH_REFRESH.tsv", "PR_REFRESH.tsv"):
        require(hashlib.sha256((HERE/name).read_bytes()).hexdigest()
                == delta["snapshot_sha256"][name], name)
    first = delta["first_merge"]
    integration = delta["integration_head"]
    require(first in all_history and integration in all_history, "integration ancestry")
    first_parents = git("show", "-s", "--format=%P", first).decode().split()
    require(first_parents == [branches["main"], delta["prior_head"]], first_parents)
    require(tree(first) == tree(delta["prior_head"]), "first merge tree")
    branches["research/principia-actionis-2026-12-12"] = pulls[911]  # alias at this observation
    branches["main"] = first
    branches["integration/main-xxix-magna-cucc"] = integration
    pulls[906] = delta["prior_head"]
    pulls[delta["integration_pr"]] = integration
    refresh = list(indexed_rows("BRANCH_REFRESH.tsv"))
    require(len(refresh) == len(branches)
            and {r["branch"]: r["head"] for r in refresh} == branches, "branch refresh")
    pr_rows = list(indexed_rows("PR_REFRESH.tsv"))
    require(len(pr_rows) == len(pulls)
            and {int(r["number"]): r["head"] for r in pr_rows} == pulls, "PR refresh")
    require(set(branches.values()) | set(pulls.values()) <= all_history, "all refreshed tips")
    require({int(r["number"]) for r in pr_rows if r["state"] == "open"} == {900,908,909,910,911},
            "open at observation")
    dispositions = [r for r in pr_rows if "#issuecomment-" in r["evidence"]]
    first_ancestors = set(git("rev-list", first).decode().split())
    require({int(r["number"]) for r in dispositions} == (set(range(857,906)) | {907}) - {900},
            "first donor set")
    require(all(r["head"] in first_ancestors and r["state"] in ("merged","closed")
                and r["evidence"].startswith("https://github.com/femboy2112/SUCC/pull/"
                                            + r["number"] + "#issuecomment-")
                for r in dispositions), "first donor ancestry and references")
    print("Verified refreshed refs and", len(dispositions), "first-merge dispositions.")
    require(len(branches) == delta["branches"] and len(pulls) == delta["pulls"], "supplement set")
    for path, data in [('SUPPLEMENT_DAG.tsv', table('branch pr commit tree parents',steps)),
                       ('SUPPLEMENT_CHANGES.tsv',table('commit delta old_mode old_object mode object path status',edits))]:
        if write:
            (HERE/path).write_bytes(data)
        require((HERE/path).read_bytes() == data, path)
    # Present the effective open donor set after all observations. Retain the
    # original cutoff tables so historical tips are still verifiable.
    active = {int(r['number']) for r in indexed_rows("PR_DISPOSITIONS.tsv")
              if r["state"] == "open" and r["disposition"] != "INTEGRATION"}
    # Do not credit a child of the first merge with originating those donors.
    active.update(row["pr"] for row in delta["donors"] if row["pr"] not in {909,910,911})
    late, child, last = 909, 910, 911
    require(git("merge-base", pulls[late], first).decode().strip() == first, "post-merge parent")
    require(set(git("merge-base","--independent",*(pulls[n] for n in sorted(active | {late,child,last})))
                .decode().split()) == {pulls[900],pulls[last]}, "effective ancestry")
    tip_to_pr = {pulls[n]:n for n in sorted(active)}
    maximal = git("merge-base","--independent",*tip_to_pr).decode().split()
    ancestors = {tip_to_pr[tip]: set(git('rev-list',tip).decode().split()) for tip in maximal}
    manuscripts = defaultdict(list)
    for line in (HERE / "../../principia/SOURCE_INDEX.jsonl").read_text(encoding="utf8").splitlines():
        r = json.loads(line)
        if r["origin"].isdigit() and int(r["origin"]) in (active | {late,child,last}) and r["path"].endswith("/README.md"):
            require(live[r["path"]][1] == r["blob"], r["path"])
            manuscripts[int(r["origin"])].append(r["path"])
    rows = []
    for n in sorted(active):
        tip = pulls[n]
        require(tip == pins[n]["head"] and tip in all_history and manuscripts[n], n)
        via = sorted(number for number,history in ancestors.items() if tip in history)
        require(via, n)
        rows.append((n,tip,"MAXIMAL" if tip in maximal else "INHERITED",
                     ",".join(map(str,via)),",".join(sorted(manuscripts[n])),
                     "https://github.com/"+spec["repository"]+"/pull/"+str(n)))
    require(pins[late]["head"] == pulls[late] and manuscripts[late], "new packet")
    rows.append((late, pulls[late], "AFTER_FIRST_MERGE", str(late),
                 ",".join(sorted(manuscripts[late])),
                 "https://github.com/"+spec["repository"]+"/pull/"+str(late)))
    require(pins[child]["head"] == pulls[child] and manuscripts[child], "feedback origin")
    rows.append((child, pulls[child], "CHILD_OF_909", str(child),
                 ",".join(sorted(manuscripts[child])),
                 "https://github.com/"+spec["repository"]+"/pull/"+str(child)))
    require(pins[last]["head"] == pulls[last] and manuscripts[last], "hidden record origin")
    rows.append((last, pulls[last], "CHILD_OF_910", str(last),
                 ",".join(sorted(manuscripts[last])),
                 "https://github.com/"+spec["repository"]+"/pull/"+str(last)))
    listing = table("pr head disposition via_pr manuscript_paths evidence",rows)
    dest = HERE / 'CURRENT_DONORS.tsv'
    if write:
        dest.write_bytes(listing)
    require(dest.read_bytes() == listing, dest.name)
    print("Verified",len(rows),"donor PRs. The initial cohort has",len(maximal),
          "maximal PR heads. The later stack begins at the first merge.")
    print('Supplement verified', len(steps), 'commits and', len(edits), 'path events.')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true", help="rebuild derivative tables from immutable inputs")
    args = ap.parse_args()
    for name,raw in compute().items():
        p = HERE/name
        if args.write:
            p.write_bytes(gzip.compress(raw,mtime=0) if name.endswith(".gz") else raw)
        else:
            saved = gzip.decompress(p.read_bytes()) if name.endswith(".gz") else p.read_bytes()
            require(saved == raw,"stale or altered "+name)
        print(name,len(raw),hashlib.sha256(raw).hexdigest())
    supplement(args.write)
    print("All indexed heads reachable. Source, relocation and variant checks passed.")


if __name__ == "__main__":
    main()
