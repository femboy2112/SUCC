"""Recheck the frozen Ascensio intake against Git objects, independent of moving refs."""
import csv
from hashlib import sha256
import json
import posixpath
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
TREE = "82d4c8e5b1e0e5534f825ead083f683da1eb8e7b"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def require(value, message):
    if not value:
        raise ValueError(message)


def verify():
    data = json.loads((HERE / "DAG.json").read_text())
    with (ROOT / "docs/principia/SOURCES.tsv").open(encoding="utf-8") as f:
        pins = {p["origin"]: p for p in csv.DictReader(f, delimiter="\t")}
    nodes, base = data["nodes"], data["base"]
    heads = {row["head"]: int(n) for n, row in nodes.items()}
    require(set(heads.values()) == set(range(1015, 1134)), "incomplete intake")
    git("merge-base", "--is-ancestor", TREE, "HEAD")
    tips = git("merge-base", "--independent", *heads).decode().split()
    require(sorted(heads[t] for t in tips) == data["tips"], "tips")
    for t in tips:
        git("merge-base", "--is-ancestor", t, TREE)
    graph = git("rev-list", "--topo-order", "--reverse", "--parents", *tips, "^" + base)
    ancestors = {base: set()}
    blobs = {}
    for line in graph.decode().splitlines():
        h, *ps = line.split()
        parents = set().union(*(ancestors.get(p, set()) for p in ps))
        if h in heads:
            n = heads[h]
            row, pin = nodes[str(n)], pins[str(n)]
            b = row["base"]
            require((h, b) == (pin["head"], pin["comparison"]), n)
            require(row["comparison_pr"] == (0 if b == base else heads[b]), n)
            require(sorted(parents) == row["parents"], n)
            git("merge-base", "--is-ancestor", b, h)
            changed = git("diff", "--raw", "--no-renames", "--no-abbrev", b, h)
            paths = set()
            for change in changed.decode().splitlines():
                meta, path = change.split("\t")
                *_, blob, status = meta.split()
                require(status in {"A", "M"}, path)
                paths.add(path)
                if path.startswith(("research/", "tests/")):
                    if path in blobs and blobs[path] != blob:
                        require((n, path) == (1018, "tests/test_chronological_debt.py"), path)
                    blobs[path] = blob
            require(len(paths) == row["files"], n)
            require(sorted(p for p in paths if p.startswith("tests/")) == row["tests"], n)
            packets = {"/".join(p.split("/")[:3]) for p in paths if p.startswith("research/")}
            require(sorted(packets) == row["packets"], n)
            parents = {n}
        ancestors[h] = parents
    tree = {line.split("\t")[1]: line.split()[2]
            for line in git("ls-tree", "-r", TREE).decode().splitlines()}
    verified = 0
    for path, blob in blobs.items():
        require(tree[path] == blob, path)
        if path.endswith("/SHA256SUMS"):
            for line in git("cat-file", "blob", blob).decode().splitlines():
                if not line.strip() or line.startswith("#"):
                    continue
                digest, rel = line.split(maxsplit=1)
                rel = rel.removeprefix("*")
                if not rel.startswith(("research/", "tests/")):
                    rel = str(Path(path).parent / rel)
                content = git("cat-file", "blob", tree[posixpath.normpath(rel)])
                require(sha256(content).hexdigest() == digest, rel)
                verified += 1
    # Verify the original test bodies separately from import isolation.
    for packet, start in (
        ("cohaerentiae_cyclotomicae", b"class Coherence("),
        ("pingpong_arithmetici", b"def direct("),
        ("vacui_epistemici", b"class VacuumTests("),
    ):
        path = f"tests/test_principia_{packet}.py"
        original = git("cat-file", "blob", tree[path])
        current = (ROOT / path).read_bytes()
        require(original[original.index(start):] == current[current.index(start):], path)
    print(f"{len(nodes)} origins, {len(blobs)} donor blobs, {verified} checksums")


if __name__ == "__main__":
    verify()
