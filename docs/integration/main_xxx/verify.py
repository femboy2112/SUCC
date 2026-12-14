"""Recompute and check the Main XXX donor inventory from Git objects.

Run from a full clone that has fetched the donor heads (they are ancestors of
the Main XXX merge, so a clone of main after the merge suffices):

    python docs/integration/main_xxx/verify.py            # check DONORS.tsv
    python docs/integration/main_xxx/verify.py --write    # regenerate it

Checks, for every donor row: the head and comparison objects exist, the
comparison is an ancestor of the head, the head is an ancestor of the
integration result (HEAD by default), the donor's own changed paths are
additions confined to research/ packet directories (plus, for #926, one new
file under handoffs/), and each such path
still has the donor's blob at the integration result (no silent edit).
"""
import argparse
import csv
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
TABLE = HERE / "DONORS.tsv"
BASE = "4f36fefefd779962d8dd1f76a36e103bd8972408"  # Main XXIX

# PR, head, comparison (the commit the PR's own work starts from), branch.
DONORS = [
    (912, "2b4c3c8f533449f3816327ef8654efa971f0da4f", "c93b1ae97bf5c2b9ce8ee585e2401bd8435935fa", "research/principia-actionis-2026-12-12"),
    (914, "bef045fda892a0ee01c443cf7ab093942cd71867", "2b4c3c8f533449f3816327ef8654efa971f0da4f", "research/principia-curvaturae-2026-12-12"),
    (915, "903a9425eebd82c6adbd8cab4df8c757f9949598", "c856e376f5df297aa961849280fb90b530fd8ecf", "research/principia-quadraturae-cucc-2026-12-12"),
    (916, "65e66262f6e496cab727d37e60b60adb78efdd51", BASE, "research/principia-fibonacci-recursiva-2026-12-12"),
    (917, "84d729ca72460899bccf0680da9e198f5a826c5b", "65e66262f6e496cab727d37e60b60adb78efdd51", "research/principia-vacui-2026-12-12"),
    (918, "309df323dabecf00ed4643fda62546359dd4a704", "84d729ca72460899bccf0680da9e198f5a826c5b", "research/principia-holographiae-bbp-2026-12-12"),
    (919, "855162e4abd69ce94cb12f7254c7fe6dd643e243", "309df323dabecf00ed4643fda62546359dd4a704", "research/principia-transductionis-bbp-2026-12-12"),
    (920, "eafa75be03a352ba46570e948f130fc0d3fc2f5c", "855162e4abd69ce94cb12f7254c7fe6dd643e243", "research/principia-bifurcationis-bbp-2026-12-12"),
    (921, "4045a42531935e2a241469dacc722cfac2da7f68", BASE, "research/2026-12-13-gandalf-circle-line-aperture"),
    (922, "b2399a22413275bf34ce52d4c78df7d7f55ba4f1", BASE, "research/principia-negativorum-2026-12-13"),
    (923, "ec8a50cd03ac6363c2a5f7f6d405eed163b000bd", BASE, "research/principia-rotationis-collatz-2026-12-13"),
    (924, "75666b5b387e74ad40cff807497a024f7afaae4b", BASE, "research/principia-modulationis-cucc-2026-12-13"),
    (925, "ae37afec6973b83a1ea911f36b86667e0f7a262e", BASE, "research/2026-12-13-pontis-dynamica"),
    (926, "3ee66a92004376afe1f8f34f164a6632ba316140", BASE, "research/principia-unitatis-cucc-ehhs-2026-12-14"),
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
        assert all(p.startswith(("research/", "handoffs/")) for p in paths), f"#{pr}: path outside research/ and handoffs/"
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
