"""Reconcile catalog warnings against actual donor cells without assigning IDs.

Run after scripts/build_math_memory.py --check. This does not change either
the discovery catalog or the namespace registry.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re


def candidate_pattern(prefix, cell):
    """One observed syntactic feature per candidate. Precedence is explicit."""
    tail = cell[len(prefix):]
    if ":" in tail:
        return "colon_title"
    if tail[0].isdigit():
        return "no_hyphen"
    if re.search("[a-z]", tail):
        return "lowercase"
    if tail.count("-") > 1:
        return "nested_prefix"
    if len(tail.lstrip("-")) > 6:
        return "long_suffix"
    return "other"


def audit(root, catalog):
    registry = json.loads((root/"docs/CLAIM_NAMESPACE_REGISTRY.json").read_text(encoding="utf-8"))
    families = defaultdict(list)
    for ns in registry["namespaces"]:
        for path in ns["supplement_files"]:
            families[path].append(ns)
    documents = {}
    for source in catalog["claim_files"]:
        path = source["path"]
        raw = (root/path).read_bytes()
        if sha256(raw).hexdigest() != source["sha256"]:
            raise ValueError(f"stale supplement bytes {path}")
        documents[path] = raw.decode("utf-8").splitlines()

    expected = []
    files, missing, shortfalls = [], [], []
    indexed = set()
    registered = Counter()
    for claim in catalog["claims"]:
        path, bare, line = claim["path"], claim["bare_id"], claim["line"]
        text = documents[path]
        if not 1 <= line <= len(text) or text[line-1].strip() != claim["raw_table_row"]:
            raise ValueError(f"stale row {path}:{line}")
        indexed.add((path, line))
        matches = [n for n in families.get(path, ()) if n["bare_prefix"] == bare.rsplit("-", 1)[0]]
        namespace = matches[0]["namespace"] if len(matches) == 1 else None
        if claim["namespace"] != namespace or claim["registered"] != bool(namespace):
            raise ValueError(f"namespace mismatch {path}:{line}")
        if namespace:
            registered[namespace] += 1
        else:
            expected.append(f"NO EXACT NAMESPACE for {bare} at {path}:{line}")
            missing.append({"path": path, "line": line, "id": bare,
                            "matching_namespaces": len(matches)})

    by_file = Counter(row["path"] for row in missing)
    for path, lines in sorted(documents.items()):
        if path not in families:
            expected.append(f"UNREGISTERED CLAIM SUPPLEMENT: {path}")
            files.append({"path": path, "missing_rows": by_file[path],
                          "has_pipe_line": any(line.startswith("|") for line in lines)})

    patterns = Counter()
    for ns in registry["namespaces"]:
        name, prefix = ns["namespace"], ns["bare_prefix"]
        count, found = ns.get("id_count") or 0, registered[name]
        if count <= found:
            continue
        expected.append(f"REGISTERED NAMESPACE UNDER-CATALOGUED: {name} id_count={count} catalogued={found}")
        candidates = []
        for path in ns["supplement_files"]:
            for i, text in enumerate(documents[path], 1):
                if not text.startswith("|") or (path, i) in indexed:
                    continue
                cell = text.split("|", 2)[1].strip()
                if not re.match(re.escape(prefix) + r"(?:-|[0-9])", cell):
                    continue
                pattern = candidate_pattern(prefix, cell)
                patterns[pattern] += 1
                candidates.append({"path": path, "line": i, "cell": cell, "pattern": pattern})
        shortfalls.append({"namespace": name, "declared": count, "indexed": found,
                           "candidates": candidates})

    if sorted(expected) != sorted(catalog["warnings"]):
        raise ValueError("incomplete or unclassified warning set")
    return {
        "warning_count": len(expected), "unregistered_files": files,
        "rows_without_exact_namespace": missing, "under_catalogued": shortfalls,
        "candidate_patterns": dict(patterns), "assigns_namespace_or_status": False,
    }


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    catalog = json.loads((root/"docs/math_memory/CLAIM_CATALOG.json").read_text(encoding="utf-8"))
    print(json.dumps(audit(root, catalog), indent=2, sort_keys=True, ensure_ascii=False))
