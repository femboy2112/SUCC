"""Recompute and check the Main XXXI donor inventory from Git objects.

Run from a full clone that has fetched the donor heads (they are ancestors of
the Main XXXI merge, so a clone of main after the merge suffices):

    python docs/integration/main_xxxi/verify.py            # check DONORS.tsv
    python docs/integration/main_xxxi/verify.py --write    # regenerate it

Checks, for every donor row: the head and comparison objects exist, the
comparison (Main XXX base 4830c1ee) is an ancestor of the head, the head is an
ancestor of the integration result (HEAD by default), the donor's own changed
paths are additions confined to research/2026-12-14/ packet directories, and
each such path still carries the donor's blob at the integration result (no
silent edit). The three donors fork off the same base with zero mutual path
overlap, so each is a maximal head.
"""
import argparse
import csv
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
TABLE = HERE / "DONORS.tsv"
BASE = "4830c1eecf1cbe99955fafebd6b47a60b9930053"  # Main XXX

# PR, head, comparison (the commit the PR's own work starts from), branch.
DONORS = [
    (928, "7a8510882ac040249ce7d2f66dd638e09ebc31ff", BASE, "research/principia-nummi-arithmetic-interferometer-2026-12-14"),
    (929, "49251839c47315893104befffb5d7512a16be336", BASE, "research/principia-pontis-ex-cucc-2026-12-14"),
    (930, "0471cb4d51950b8d5555d2bf1195ee6fe053979d", BASE, "research/principia-renormalizationis-2026-12-14"),
]
FIELDS = ["pr", "branch", "head", "comparison", "commits", "files", "insertions",
          "deletions", "packet_dirs", "contained_in", "maximal"]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def ancestor(a, b):
    return subprocess.run(["git", "merge-base", "--is-ancestor", a, b], cwd=ROOT).returncode == 0


def rows(target):
    out = []
    for pr, head, cmp_, branch in DONORS:
        assert ancestor(cmp_, head), f"#{pr}: comparison is not an ancestor of head"
        status = git("diff", "--name-status", "--no-renames", cmp_, head).splitlines()
        kinds = {line.split("\t")[0] for line in status}
        assert kinds <= {"A"}, f"#{pr}: non-additive change kinds {kinds}"
        paths = [line.split("\t")[1] for line in status]
        dirs = sorted({"/".join(p.split("/")[:3]) for p in paths})
        assert all(p.startswith("research/2026-12-14/") for p in paths), f"#{pr}: path outside research/2026-12-14/"
        stat = git("diff", "--shortstat", cmp_, head)
        ins = int(stat.split(" insertion")[0].split()[-1]) if "insertion" in stat else 0
        dele = int(stat.split(" deletion")[0].split()[-1]) if "deletion" in stat else 0
        for p in paths:
            want = git("rev-parse", f"{head}:{p}")
            have = git("rev-parse", f"{target}:{p}")
            assert want == have, f"#{pr}: {p} changed after donation"
        containers = [str(q) for q, h, _, _ in DONORS if q != pr and ancestor(head, h)]
        out.append({
            "pr": str(pr), "branch": branch, "head": head, "comparison": cmp_,
            "commits": git("rev-list", "--count", f"{cmp_}..{head}"),
            "files": str(len(paths)), "insertions": str(ins), "deletions": str(dele),
            "packet_dirs": " ".join(dirs),
            "contained_in": " ".join(containers) or "-",
            "maximal": "yes" if not containers else "no",
        })
        assert ancestor(head, target), f"#{pr}: head is not in {target}"
    return out


def main():
    cli = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    cli.add_argument("--write", action="store_true")
    cli.add_argument("--target", default="HEAD", help="integration commit to check against")
    a = cli.parse_args()
    target = git("rev-parse", a.target)
    data = rows(target)
    if a.write:
        with TABLE.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, FIELDS, delimiter="\t", lineterminator="\n")
            w.writeheader()
            w.writerows(data)
    with TABLE.open(encoding="utf-8") as f:
        stored = list(csv.DictReader(f, delimiter="\t"))
    if stored != data:
        sys.exit("DONORS.tsv does not match the recomputed inventory")
    maximal = [r["pr"] for r in data if r["maximal"] == "yes"]
    print(f"OK: {len(data)} donors, {sum(int(r['files']) for r in data)} donor files "
          f"(additive, byte-identical at {target[:12]}), maximal heads {', '.join('#' + m for m in maximal)}")


if __name__ == "__main__":
    main()
