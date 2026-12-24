"""A conservative view over existing SUCC ledgers, audit records and source pins."""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

DOSSIER = "docs/integration/main_xxxii"
REGISTRY = f"{DOSSIER}/MASTER_THEOREM_REGISTRY.json"
GRAPH = f"{DOSSIER}/MATHEMATICAL_DEPENDENCY_GRAPH.json"
OVERLAY = f"{DOSSIER}/CLAIM_AUDIT.md"
CONFIG = "docs/status/FRONTIERS.json"
# These corrections carry authorial force. Main XXXII's status overlay
# explicitly reserves the operative decision for maintainer review.
OPERATIVE = "docs/integration/main_xxx/CLAIM_AUDIT.md"
# Each selected row is bound to a donor file and IDs. A repeated prefix in
# another packet cannot inherit a correction by changing the routing manifest.
READING_TARGETS = {
    "GANDALF GA-19–22": {f"research/2026-12-13/principia_gandalf/CUCC_RESONANCE.md GA-{n}"
                         for n in range(19, 23)},
    "PONTIS PD-02 ledger row": {"research/2026-12-13/principia_pontis_dynamica/README.md PD-02"},
}
FLAGSHIP_ANCHORS = {
    "PI_BASE_16_NORMALITY": ("OPEN", "**OPEN**"),
    "COLLATZ": ("OPEN", "termination OPEN"),
    "RH_PROVED_BY_SUCC": ("NO", "No SUCC result proves RH"),
    "RH_EXTERNAL": ("EXTERNAL_LEAN_PROOF_NOT_REPLAYED", "did not replay"),
    "CUCC_OBJECTIVE": ("OPEN_FOR_PHYSICAL_REALIZATION", "remain open"),
    "ER_EPR_PHYSICAL": ("NOT_CLAIMED", "not claimed"),
}
IDENT = re.compile(r"[A-Z][A-Za-z0-9]*(?:-[A-Z][A-Z0-9]*)*-?\d+[a-zA-Z]?")
VERDICT = re.compile(r"\b(status|verdict|state|authority|classification|label)\b", re.I)


def resolve(rows, reference):
    if reference in rows:
        return reference
    hits = [k for k in rows if k.rsplit(" ", 1)[1] == reference]
    if len(hits) != 1:
        raise ValueError(f"{reference}: {len(hits)} matches. Use a full path and local ID. {hits[:8]}")
    return hits[0]


def cells(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip()[1:-1])]


def table_claims(lines):
    """Only complete single-ID rows under one explicit verdict header."""
    header = None
    fence = None
    for i, text in enumerate(lines, 1):
        line = text.strip()
        if fence:
            if line.startswith(fence):
                fence = None
            continue
        if line.startswith(("```", "~~~")):
            fence = line[:3]
            header = None
        if not line.startswith("|") or not line.endswith("|"):
            header = None
            continue
        parts = cells(line)
        if re.fullmatch(r":?-{2,}:?", parts[0]):
            continue
        local = parts[0].strip("*`")
        if not IDENT.fullmatch(local):
            if i < len(lines) and re.match(r"^\s*\|\s*:?-{2,}", lines[i]):
                fields = [k for k, name in enumerate(parts) if k and VERDICT.search(name)]
                header = (len(parts), fields[0]) if len(fields) == 1 else None
            continue
        if header and header[0] == len(parts) and parts[header[1]]:
            yield i, local, parts[header[1]]


def apply_readings(rows, readings, root):
    for reading in readings:
        fqid, source, key = (reading[k] for k in ("claim", "source", "key"))
        if fqid not in rows or source != OPERATIVE or fqid not in READING_TARGETS.get(key, ()):
            raise ValueError(f"unsupported operative source or unqualified claim: {reading}")
        lines = (root/source).read_text(encoding="utf-8").splitlines()
        matches = [(n, cells(line)) for n, line in enumerate(lines, 1)
                   if line.startswith(f"| {key} |")]
        if len(matches) != 1 or len(matches[0][1]) != 3:
            raise ValueError(f"missing or ambiguous operative row: {key}")
        line, (_, _, verdict) = matches[0]
        ref = f"{source}#L{line}"
        row = rows[fqid]
        previous = row["operative_source"]
        if (not verdict or reading.get("supersedes") != previous or ref == previous
                or ref in row.get("superseded_readings", [])):
            raise ValueError(f"conflicting or unchained operative readings for {fqid}")
        if previous:
            row.setdefault("superseded_readings", []).append(previous)
        row.update(operative_status=verdict, operative_source=ref, correction_ref=ref)


def build_status(root: Path, catalog):
    def read(path):
        return json.loads((root/path).read_text(encoding="utf-8"))

    config = read(CONFIG)
    entries = read(REGISTRY)["claims"]
    edges = read(GRAPH)["edges"]
    rows, aliases, unresolved, conflicts = {}, {}, [], []
    sources, origin_prs = {}, defaultdict(set)
    for line in (root/"docs/principia/SOURCE_INDEX.jsonl").read_text(encoding="utf-8").splitlines():
        item = json.loads(line)
        origin_prs[item["path"], item["blob"]].add(item["origin"])

    def register(path, local, line):
        fqid = f"{path} {local}"
        if fqid in rows:
            return rows[fqid]
        if path not in sources:
            raw = (root/path).read_bytes()
            blob = hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest()
            sources[path] = {
                "sha256": hashlib.sha256(raw).hexdigest(),
                "matching_origins": sorted(origin_prs[path, blob]),
                "lines": raw.decode("utf-8").splitlines(),
            }
        source = sources[path]
        if line is not None and not 1 <= line <= len(source["lines"]):
            raise ValueError(f"out-of-bounds locator {fqid}:{line}")
        rows[fqid] = {
            "fqid": fqid, "path": path, "line": line, "sha256": source["sha256"],
            "donor_status": None, "operative_status": "UNREVIEWED",
            "operative_source": None, "correction_ref": None, "statement_excerpt": "",
            "registry_ids": [], "frontiers": [], "supersedes": [],
        }
        return rows[fqid]

    for r in entries:
        origin, name = r["origin"], r["id"]
        path, local = origin["path"], r["local_id"]
        if not (root/path).is_file():
            unresolved.append({"id": name, "origin": origin})
            continue
        row = register(path, local, origin["line"])
        if name in aliases:
            raise ValueError(f"duplicate registry id {name}")
        aliases[name] = row["fqid"]
        row["registry_ids"].append(name)
        if not row["statement_excerpt"]:
            row["statement_excerpt"] = r["statement"][:260]
        # Registry summaries can paraphrase donors. Preserve each without
        # guessing a donor label or reinterpreting a combined theorem/goal.
        row.setdefault("audit", []).append({
            "id": name, "verdict": r["audited_status"], "origin_line": origin["line"],
            "reported_status": r.get("repo_status"), "level": r["examined_level"],
        })

    # Import the existing namespace parser's hits, even if a status cell
    # cannot be isolated safely. Non-table prose does not assign a verdict.
    for claim in catalog["claims"]:
        row = register(claim["path"], claim["bare_id"], claim["line"])
        row["catalog_key"] = claim["key"]
        row["line"] = claim["line"]
        row["statement_excerpt"] = claim["raw_table_row"][:260]

    paths = {c["path"] for c in catalog["claim_files"]}
    paths.update(s["path"] for s in catalog["source_documents"]
                 if s["path"].startswith("research/") and s["path"].lower().endswith(".md"))
    paths.update(["docs/CLAIM_LEDGER.md", "docs/principia/CHRONOLOGICAL_DEBT.md"])
    for path in sorted(paths):
        lines = (root/path).read_text(encoding="utf-8").splitlines()
        for line, local, status in table_claims(lines):
            # The shared project ledger can reuse one identifier across packets.
            # Never attach its bare ID to a donor in another file.
            row = register(path, local, line)
            row.setdefault("table_lines", []).append(line)
            if len(row["table_lines"]) == 1:
                row["donor_status"] = status
                row["line"] = line
                row["statement_excerpt"] = lines[line-1][:260]
            else:
                row["donor_status"] = None
                conflicts.append(row["fqid"])

    # Audit disagreements are discoverable as recommendations, separate from corrections.
    overlay = (root/OVERLAY).read_text(encoding="utf-8").splitlines()
    start = overlay.index("## Status overlay") + 1
    for i, text in enumerate(overlay[start:], start+1):
        if not text.startswith("| `"):
            continue
        name = text.split("`")[1]
        if name not in aliases:
            raise ValueError(f"unresolved audit recommendation {name}")
        row = rows[aliases[name]]
        audit = next(r for r in row["audit"] if r["id"] == name)
        if audit["verdict"] != cells(text)[2]:
            raise ValueError(f"audit mismatch {name}")
        audit["recommendation"] = f"{OVERLAY}#L{i}"

    # Preserve relation type, scope and provenance. A relation reported by an
    # audit is neither transitive proof nor authority to override a label.
    unresolved_edges = []
    for index, edge in enumerate(edges):
        src, dst = aliases.get(edge["src"]), aliases.get(edge["dst"])
        if not src or not dst:
            unresolved_edges.append(index)
            continue
        rows[src].setdefault("relations", []).append({
            "type": edge["type"], "target": dst, "graph_index": index,
            "reported_proved": edge["proved"],
        })
        if edge["type"] == "supersedes" and edge["proved"]:
            rows[src]["supersedes"].append(dst)

    apply_readings(rows, config["readings"], root)
    if set(config["flagships"]) != set(FLAGSHIP_ANCHORS):
        raise ValueError("missing or unexpected flagship")
    for name, profile in config["flagships"].items():
        status, token = FLAGSHIP_ANCHORS[name]
        if profile["status"] != status or token not in profile["anchor"]:
            raise ValueError(f"unreviewed flagship change {name}")
        lines = (root/profile["source"]).read_text(encoding="utf-8").splitlines()
        anchors = [n for n, line in enumerate(lines, 1) if profile["anchor"] in line]
        if len(anchors) != 1 or not all((root/p).is_file() for p in profile["references"]):
            raise ValueError(f"stale or ambiguous flagship reference {name}")
        profile["line"] = anchors[0]
        for key in profile["claims"]:
            if key not in rows:
                raise ValueError(f"unresolved or bare frontier reference {key}")
            rows[key]["frontiers"].append(name)

    headings = defaultdict(list)
    for path, source in sources.items():
        if path.endswith(".md"):
            for number, text in enumerate(source["lines"], 1):
                match = re.match(r"^#{1,6} +(?:\*\*|`)?([A-Z][A-Za-z0-9-]*\d[a-zA-Z]?)\b", text)
                if match:
                    headings[f"{path} {match[1]}"].append(number)
    for row in rows.values():
        line = row["line"]
        # Retain every registry locator, even when two investigators cite
        # different lines for the same claim (e.g. MR-04 and its formula).
        matches = headings.get(row["fqid"], [])
        if len(matches) == 1:
            row["heading_line"] = matches[0]
        if not line:
            row["locator"] = "file_only"
        elif len(row.get("table_lines", ())) > 1:
            row["locator"] = "repeated_table_id"
        elif row.get("table_lines"):
            row["locator"] = "table"
        else:
            label = row["fqid"].rsplit(" ", 1)[-1]
            text = sources[row["path"]]["lines"][line-1]
            token = r"(?<![A-Za-z0-9_-])" + re.escape(label) + r"(?![A-Za-z0-9_-])"
            row["locator"] = "label_on_line" if re.search(token, text) else "indirect"
    for source in sources.values():
        del source["lines"]
    counts = Counter(k.rsplit(" ", 1)[1] for k in rows)
    return {
        "schema_version": "0.2", "generated_by": "python scripts/build_math_memory.py --status --write",
        "not_a_proof_checker": True, "registry": REGISTRY, "graph": GRAPH,
        "coverage": {"rows": len(rows), "registry_entries": len(entries),
                     "supplements": len(catalog["claims"]), "source_files": len(sources),
                     "unresolved_registry": len(unresolved), "ambiguous_bare_ids": sum(v > 1 for v in counts.values()),
                     "table_labels": sum(r["donor_status"] is not None for r in rows.values()),
                     "operative_readings": sum(bool(r["operative_source"]) for r in rows.values()),
                     "resolved_edges": len(edges)-len(unresolved_edges)},
        "unresolved_registry": unresolved, "unresolved_graph_indices": unresolved_edges,
        "repeated_table_ids": sorted(set(conflicts)), "sources": sources,
        "flagships": config["flagships"], "rows": [rows[k] for k in sorted(rows)],
    }


def render_status(status):
    """Keep each sorted record on one line so regenerated diffs stay reviewable."""
    metadata = {key: value for key, value in status.items() if key != "rows"}
    head = json.dumps(metadata, sort_keys=True, indent=2, ensure_ascii=False)
    records = [json.dumps(row, sort_keys=True, ensure_ascii=False) for row in status["rows"]]
    return head[:-2] + ',\n  "rows": [\n    ' + ',\n    '.join(records) + '\n  ]\n}\n'


def lookup(root, data, reference):
    rows = {r["fqid"]: r for r in data["rows"]}
    key = resolve(rows, reference)
    row = rows[key]
    incoming = [dict(edge, source=r["fqid"]) for r in rows.values()
                for edge in r.get("relations", []) if edge["target"] == key]
    registry = json.loads((root/REGISTRY).read_text(encoding="utf-8"))
    records = [r for r in registry["claims"] if r["id"] in row["registry_ids"]]
    return {"claim": row, "incoming": incoming, "source": data["sources"][row["path"]],
            "registry_records": records}


def frontier_pages(status):
    pages = defaultdict(list)
    rows = {r["fqid"]: r for r in status["rows"]}
    for name, item in status["flagships"].items():
        lines = pages[item["page"]]
        if not lines:
            lines.extend([f"# {item['title']}", "",
                          "Generated from [STATUS.json](../status/STATUS.json). "
                          "Read the linked source for the precise hypotheses.", ""])
        lines.extend([f"## {name} · {item['status']}", "",
                      f"[Source](../../{item['source']}?plain=1#L{item['line']})", "",
                      item["obligation"], ""])
        for path in item["references"]:
            lines.append(f"- [{path}](../../{path})")
        for key in item["claims"]:
            r = rows[key]
            target = r.get("heading_line", r["line"])
            locator = f"?plain=1#L{target}" if target else ""
            text = f"- [`{key}`](../../{r['path']}{locator})"
            if r["operative_source"]:
                link = r["operative_source"].replace("#L", "?plain=1#L")
                text += f" · [Operative reading](../../{link})"
            lines.append(text)
        lines.append("")
    return {f"docs/frontiers/{name}.md": "\n".join(lines).rstrip()+"\n" for name, lines in pages.items()}
