"""Rebuild or search Principia's frozen source index using Python and Git."""
import argparse
import csv
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
REPO = "https://github.com/femboy2112/SUCC"
INDEX = HERE / "SOURCE_INDEX.jsonl"
NAV = HERE / "PACKETS.md"
NAMESPACES = HERE.parent / "CLAIM_NAMESPACE_REGISTRY.json"

# Locators describe text in a source. They do not assign a theorem status.
IDENT = r"[A-Z][A-Za-z]*(?:-[A-Z]+)*-?[0-9]+[a-zA-Z]?"
LABELED = re.compile(r"^(?:\*\*|`|[-*] +\*\*)(?:(?:Theorem|Proposition|Lemma|Claim) +)?" + IDENT + r"\b")
LEDGER = re.compile(r"^\|\s*\[?(?:\*\*|`)?(" + IDENT + r")\b")
HEADING = re.compile(r"^#{1,6}\s+(.+)")
DECL = re.compile(r"^\s*(?:(?:private|protected|noncomputable)\s+)*(?:theorem|lemma|axiom)\s+([\w.']+)")
MENTION = re.compile(r"(?:https://github\.com/femboy2112/SUCC/pull/|(?<![\w/])#)([1-9]\d*)\b")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def packets():
    pins = {}
    with (HERE / "SOURCES.tsv").open(encoding="utf-8") as f:
        for p in csv.DictReader(f, delimiter="\t"):
            n = p["origin"]
            if not n or n in pins:
                raise ValueError(f"Missing or duplicate origin {n!r}")
            if not all(re.fullmatch("[0-9a-f]{40}", p[k]) for k in ("head", "comparison")):
                raise ValueError(f"Non-immutable pin for {n}")
            pins[n] = p
    return pins


def changed_files(pin):
    raw = git("diff", "--raw", "--no-abbrev", "--no-renames", "-z",
              "--diff-filter=AMT", pin["comparison"], pin["head"]).split(b"\0")
    for header, path in zip(raw[0:-1:2], raw[1::2]):
        yield path.decode(), header.decode().split()[3]


def role(path):
    p = Path(path)
    name = p.name.lower()
    if p.suffix == ".lean":
        return "formal-source"
    if (p.suffix in {".log", ".txt", ".json"} and
            ("receipt" in path.lower() or "validation/" in path.lower() or
             name.endswith(".log") or "output" in name)):
        return "record"
    if p.suffix in {".py", ".js", ".mjs", ".sh", ".cpp"}:
        if p.parts[0] == "tests" or name.startswith("test_"):
            return "test"
        if p.parts[0] in {"scripts", "research"}:
            return "probe-or-script"
        return "implementation"
    if p.suffix == ".md":
        if "validation" in name or "receipt" in name:
            return "validation-note"
        if "protocol" in name or "preregistration" in name:
            return "protocol"
        if "claim" in name or "ledger" in name:
            return "ledger"
        return "manuscript"
    return "artifact"


def index_sections(name, blob, kind, pins, mentions):
    if kind == "formal-source":
        lines = git("cat-file", "blob", blob).decode().splitlines()
        return [[n, s.strip()] for n, s in enumerate(lines, 1) if DECL.match(s)]
    if not name.endswith(".md"):
        return []
    # Shared project-wide ledgers changed by some packets have their own catalog.
    if not name.startswith(("research/", "docs/ascensio/", "docs/principia", "docs/PRINCIPIA",
                            "docs/CLAIM_SUPPLEMENT_")):
        return []
    sections = []
    fence = ""
    for n, line in enumerate(git("cat-file", "blob", blob).decode().splitlines(), 1):
        s = line.strip()
        if fence:
            if re.fullmatch(fence[0] + "{" + str(len(fence)) + ",}", s):
                fence = ""
            continue
        mark = re.match(r"^(`{3,}|~{3,})", s)
        if mark:
            fence = mark[1]
            continue
        # Literal references only. Citations and proof dependencies are different.
        for origin in MENTION.findall(s):
            if origin in pins:
                mentions.setdefault(origin, n)
        h = HEADING.match(s)
        if h:
            sections.append([n, h[1]])
        elif LEDGER.match(s) or LABELED.match(s):
            sections.append([n, s.strip("| ").strip()])
    return sections


def entries(pins):
    for n, pin in pins.items():
        if git("merge-base", pin["comparison"], pin["head"]).decode().strip() != pin["comparison"]:
            raise ValueError(f"PR {n} comparison is not ancestral")
        for path, blob in changed_files(pin):
            kind = role(path)
            row = {"origin": n, "path": path, "blob": blob, "role": kind}
            mentions = {}
            sections = index_sections(path, blob, kind, pins, mentions)
            if sections:
                row["locators"] = sections
            if mentions:
                row["mentions"] = mentions
            yield row


def url(sha, path, line=None):
    return f"{REPO}/blob/{sha}/{quote(path, safe='/')}" + (f"#L{line}" if line else "")


def nav(pins, rows):
    out = ["# Principia packet register", "",
           "Each link opens the source at the frozen head. The columns give entry points. "
           "The full file inventory, individual section and ledger locators are in the "
           "[search index](SOURCE_INDEX.jsonl). [Lookup instructions](REGISTRY.md)", "",
           "| Origin | Packet | Starting text | Evidence or scope |",
           "|---|---|---|---|"]
    seen = set()
    for n, p in pins.items():
        group = [r for r in rows if r["origin"] == n]
        # One donor can contain several independent manuscripts. Keep each
        # manuscript's validation links inside its own source directory.
        if n == "888":
            books = [r for r in group if r["path"].endswith("/README.md")]
            books.sort(key=lambda r: "principia_societatis/" not in r["path"])
            for book in books:
                folder = Path(book["path"]).parent
                title = book["locators"][0][1].replace("|", r"\|")
                links = {Path(r["path"]).name: url(p["head"], r["path"]) for r in group
                         if Path(r["path"]).parent == folder}
                out.append(f"| [#{n}]({REPO}/pull/{n}) | {title} | [README.md]({links['README.md']}) "
                           f"| [Claims]({links['CLAIMS.md']}) · [Validation]({links['VALIDATION.md']}) |")
            seen.update((r["path"], r["blob"]) for r in group)
            continue
        notes = [r for r in group if r["path"].startswith("research/") and r["path"].endswith(".md")]
        new_notes = [r for r in notes if (r["path"], r["blob"]) not in seen]
        directory_size = {}
        for r in new_notes:
            folder = str(Path(r["path"]).parent)
            directory_size[folder] = directory_size.get(folder, 0) + 1
        notes.sort(key=lambda r: -directory_size.get(str(Path(r["path"]).parent), 0))
        seen.update((r["path"], r["blob"]) for r in group)
        primary = next((r for r in notes if Path(r["path"]).name == "README.md"), None)
        if n == "ASCENSIO":
            primary = next(r for r in group if r["path"] == "docs/ascensio/README.md")
        if n == "619":
            primary = next(r for r in group if r["path"] == "docs/principia_observatoris/README.md")
        if n == "FQR":
            primary = next(r for r in notes if "RECIPROCITY_SELF_DUALITY" in r["path"])
        if n == "622":
            primary = next(r for r in group if r["path"].endswith("tenacious_d/PRINCIPIA_INTEGRATION.md"))
        validation = next((r for r in notes if Path(r["path"]).name == "VALIDATION.md"), None)
        entry = primary or (notes[0] if notes else None)
        evidence = validation or next((r for r in group if r["role"] in {"record", "test", "validation-note", "protocol"}), None)
        def link(r):
            if r is None:
                return "See packet text"
            filename = Path(r["path"]).name
            return f"[{filename}]({url(p['head'], r['path'])})"
        title = p["title"].replace("|", r"\|")
        origin = f"[#{n}]({REPO}/pull/{n})" if n.isdigit() else f"[{n}]({REPO}/commit/{p['head']})"
        out.append(f"| {origin} | {title} | {link(entry)} | {link(evidence)} |")
    return "\n".join(out) + "\n"


def rebuild(pins, check):
    rows = list(entries(pins))
    schema = json.loads(NAMESPACES.read_text(encoding="utf-8"))["principia"]
    if (ROOT / schema["origins"] != HERE / "SOURCES.tsv" or
            ROOT / schema["locators"] != INDEX):
        raise ValueError("Principia registry is pointing at the wrong files")
    by_file = {(row["origin"], row["path"]): row for row in rows}
    if len(by_file) != len(rows) or set(pins) != {n for n, _ in by_file}:
        raise ValueError("Duplicate path within origin or empty source delta")
    for example in schema["examples"]:
        row = by_file[example["origin"], example["path"]]
        label = re.compile(re.escape(example["label"]) + r"\b")
        if not any(label.match(s) for _, s in row.get("locators", [])):
            raise ValueError(f"Unresolved claim namespace example {example}")
    serialized = "".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in rows)
    for output, content in [(INDEX, serialized), (NAV, nav(pins, rows))]:
        if check:
            if output.read_text(encoding="utf-8") != content:
                raise SystemExit(f"Stale source index: {output.name}")
        else:
            output.write_text(content, encoding="utf-8")
    print(f"{len(pins)} packets; {len(rows)} file appearances; "
          f"{len({(r['path'], r['blob']) for r in rows})} distinct path/blob pairs; "
          f"{sum(len(r.get('locators', [])) for r in rows)} locators")


def search(pins, args):
    query = args.query.casefold()
    with INDEX.open(encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            n, role_name, path = r["origin"], r["role"], r["path"]
            if (args.pr is not None and args.pr != n) or (args.role and args.role != role_name):
                continue
            if args.mentions is not None:
                i = r.get("mentions", {}).get(args.mentions)
                if i is None:
                    continue
                if not query:
                    print(f"{n} {role_name} {path}:{i} mentions #{args.mentions}\n  {url(pins[n]['head'], path, i)}")
                    continue
            matches = []
            if args.text and path.endswith((".md", ".lean", ".txt", ".py", ".js", ".mjs", ".json", ".tsv", ".csv", ".log", ".cpp")):
                lines = git("cat-file", "blob", r["blob"]).decode(errors="replace").splitlines()
                matches = [(i, s.strip()) for i, s in enumerate(lines, 1) if query in s.casefold()]
            elif query:
                matches = [(i, s) for i, s in r.get("locators", []) if query in s.casefold()]
            for i, s in matches:
                print(f"{n} {role_name} {path}:{i}  {s}\n  {url(pins[n]['head'], path, i)}")
            if not matches and query in path.casefold():
                print(f"{n} {role_name} {path}\n  {url(pins[n]['head'], path)}")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    group = cli.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true", help="verify the index against the pinned Git objects")
    group.add_argument("--rebuild", action="store_true", help="regenerate both checked-in index files")
    cli.add_argument("--text", action="store_true", help="also search the full pinned texts")
    cli.add_argument("--pr", "--origin", help="PR number or named research origin (FQR, DIS, ML)")
    cli.add_argument("--mentions", help="filter files by literal reference to another registered PR number")
    cli.add_argument("--role", help="file role, e.g. record, formal-source or probe-or-script")
    cli.add_argument("query", nargs="?", default="", help="case-insensitive literal substring")
    args = cli.parse_args()
    pins = packets()
    if args.check or args.rebuild:
        rebuild(pins, args.check)
    else:
        search(pins, args)
