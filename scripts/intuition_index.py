#!/usr/bin/env python3
"""Search Leah's research index or rebuild its GitHub and offline views."""
import argparse
from collections import Counter, defaultdict
from datetime import date
import hashlib
import html
import json
from pathlib import Path
import re
import sys
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
HOME = ROOT / "docs" / "intuition_index"
TOPICS = {
    "observer": "Observers, memory and evidence",
    "arithmetic": "Integers, prime clocks and Gamma",
    "collatz": "Collatz, rails and carry",
    "dynamics": "Dynamics, folds and transfer",
    "geometry": "Geometry and changes of frame",
    "pi": "π, BBP and the selected orbit",
    "rh": "Zeta, reflection and positivity",
}
FIELDS = ("title", "intuition", "realization", "limit", "probe")
BASIS = {"document", "correction ledger", "November matrix", "recovered lead", "editorial route"}
# Protect the five historical transcriptions, but allow additional routes and new families.
FROZEN = {"first", "paint", "chrono", "compare", "register"}
SOURCES = "f759f1d07a4f6bc838c1d22aaaf9ea9ac2dce260d5e4fc9bfde9ed887c216cbc"
ROWS = "06c49a76315afd09c26c6d7deb8d15260ea5e8b807d41ffd8824295faacfa85e"
PIN = r"https://github\.com/[\w.-]+/[\w.-]+/blob/[0-9a-f]{40}/[\w./%+~-]+"
MATRIX = {f"{prefix}-{n:02}" for prefix, count in
          (("obs", 9), ("alg", 8), ("ana", 13), ("har", 8), ("rh", 4), ("phy", 5))
          for n in range(1, count + 1)}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(obj):
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def string(x):
    return isinstance(x, str) and x.strip() and "\n" not in x


def read_data(folder=HOME):
    def load(name):
        return json.loads((folder / (name + ".json")).read_text(encoding="utf-8"))
    db = load("routes")
    db["events"] = load("chronology")
    db["cards"] = []
    for topic in TOPICS:
        batch = load(topic)
        require(all(c["topic"] == topic for c in batch), f"misfiled card in {topic}")
        db["cards"].extend(batch)
    return db


def validate(db):
    require(db["schema"] == 1, "unsupported schema")
    ids, pins = set(), {}

    def pin(s, fragment):
        url = s["url"]
        require(re.fullmatch(PIN + (r"#L([1-9]\d*)(?:-L([1-9]\d*))?" if fragment else ""), url)
                and "/../" not in url, f"invalid source {url}")
        if fragment:
            lines = list(map(int, re.findall(r"L(\d+)", url.split("#")[1])))
            require(lines[0] <= lines[-1], f"reversed range {url}")
        require(string(s["label"]) and re.fullmatch("[0-9a-f]{40}", s["blob"]), "bad source receipt")
        require(pins.setdefault(url.split("#")[0], s["blob"]) == s["blob"], f"conflicting pin {url}")

    for c in db["cards"]:
        i = c["id"]
        require(re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", i) and i not in ids, f"bad or duplicate id {i}")
        ids.add(i)
        require(c["topic"] in TOPICS and c["basis"] in BASIS, f"bad classification {i}")
        require(date.fromisoformat(c["date"]).isoformat() == c["date"], f"bad date {i}")
        require(all(string(c[f]) for f in FIELDS), f"missing content {i}")
        require(isinstance(c["aliases"], list) and all(map(string, c["aliases"])), f"bad aliases {i}")
        require(c["sources"] and len({s["url"] for s in c["sources"]}) == len(c["sources"]),
                f"empty or duplicate citations {i}")
        for s in c["sources"]:
            pin(s, True)
    require({c["id"] for c in db["cards"] if c["basis"] == "November matrix"} == MATRIX,
            "lost a matrix route")
    families = db["families"]
    for s in families.values():
        pin(s, False)
    require(digest({k: v for k, v in families.items() if k in FROZEN}) == SOURCES,
            "historical source changed")
    events, seen = db["events"], set()
    for e in events:
        k, f = e["id"], e["family"]
        require(re.fullmatch("[a-zA-Z0-9-]+", k) and k not in seen, f"bad or duplicate occurrence {k}")
        seen.add(k)
        require(date.fromisoformat(e["day"]).isoformat() == e["day"] and string(e["when"]), k)
        require(string(e["text"]) and e["cards"] and set(e["cards"]) <= ids
                and len(e["cards"]) == len(set(e["cards"])), f"missing or broken route {k}")
        if f == "lead":
            require(e["kind"] == "retrieval" and "line" not in e and e["when"].startswith(e["day"]),
                    f"retrieval cannot become quotation {k}")
        else:
            require(f in families and isinstance(e["line"], int) and e["line"] > 0, f"bad row {k}")
            require(e["kind"] in {"R/Q", "V/Q", "P", "adjacent", "paraphrase", "saved date"}, k)
    rows = [{k: v for k, v in e.items() if k != "cards"}
            for e in sorted(events, key=lambda e: e["id"]) if e["family"] in FROZEN]
    require(digest(rows) == ROWS, "frozen transcription changed or incomplete")
    for trail in db["trails"]:
        chain = trail["cards"]
        require(string(trail["name"]) and string(trail["why"]) and len(set(chain)) == len(chain) >= 2
                and set(chain) <= ids, f"broken trail {trail['name']}")
    return len(pins)


def normalize(text):
    s = unicodedata.normalize("NFKC", text).casefold()
    for x, y in (("π", "pi"), ("γ", "gamma"), ("ζ", "zeta"), ("→", "->"),
                 ("↔", "<->"), ("–", "-"), ("−", "-"), ("⋆", "*"), ("×", "x")):
        s = s.replace(x, y)
    return s


def card_map(db):
    return {c["id"]: c for c in db["cards"]}


def select(db, query="", topic=None, month=None, family=None):
    """Restrict occurrences first so date, provenance and text can be read together."""
    by_card = defaultdict(list)
    for e in db["events"]:
        if (month and not e["day"].startswith(month)) or (family and family != e["family"]):
            continue
        for i in e["cards"]:
            by_card[i].append(e)
    results = []
    for c in db["cards"]:
        i = c["id"]
        if topic and c["topic"] != topic:
            continue
        linked = by_card[i]
        if (family or month) and not linked:
            continue
        title = normalize(" ".join([i, c["title"], *c["aliases"]]))
        text = normalize(" ".join(c[f] for f in FIELDS))
        refs = normalize(" ".join(s["url"] + " " + s["label"] for s in c["sources"]))
        records = normalize(" ".join(e["id"] + " " + e["text"] for e in linked))
        terms = normalize(query).split()
        if all(any(t in part for part in (title, text, refs, records)) for t in terms):
            score = (100 if query.lower() == i else 0) + sum(
                5 if t in title else 3 if t in records else 2 if t in text else 1 for t in terms)
            results.append((-score, i, dict(c, events=linked)))
    return [c for _, _, c in sorted(results)]


def md(s):
    return re.sub(r"([\\*`_\[\]|])", r"\\\1", html.escape(s, quote=False))


def source(e, db):
    if e["family"] == "lead":
        return None
    return db["families"][e["family"]]["url"] + "#L" + str(e["line"])


def pages(db):
    cards = card_map(db)
    events = sorted(db["events"], key=lambda e: (e["day"], e["id"]))
    mentions, related = defaultdict(list), defaultdict(list)

    def link(i, title=True):
        c = cards[i]
        return f"[{md(c['title']) if title else i}]({c['topic']}.md#{i})"

    def route(ids):
        return " → ".join(link(i) for i in ids)

    def connect(a, b):
        for x, y in ((a, b), (b, a)):
            if y not in related[x]:
                related[x].append(y)

    top = ["# Find the picture", "", "[Guide](README.md) · [Dated references](timeline.md)", "",
           "These are reading paths. An arrow suggests a comparison. Each stop has its own evidence.", ""]
    for trail in db["trails"]:
        chain = trail["cards"]
        top.extend(["## " + trail["name"], "", trail["why"], "", route(chain), ""])
        for a, b in zip(chain, chain[1:]):
            connect(a, b)
    timeline = ["# Dated references", "", "[Guide and evidence key](README.md) · [Reading paths](index.md)", "",
                "Grouped by reported day. Within a day the order is by reference ID. "
                "Overlapping sources may describe one conversation.", ""]
    prev = ""
    for e in events:
        month = e["day"][:7]
        if month != prev:
            timeline.extend(["## " + month, ""])
            prev = month
        k = e["id"]
        cited = f"[{k}]({source(e, db)})" if source(e, db) else k
        timeline.extend([f"### {k}", "", f"{md(e['when'])} · {cited} · {e['kind']}", "",
                         md(e["text"]), "", " · ".join(map(link, e["cards"])), ""])
        for i in e["cards"]:
            mentions[i].append(f"[{e['day']} · {k}](timeline.md#{k.lower()})")
            for j in e["cards"]:
                if j != i:
                    connect(i, j)
    yield "timeline.md", "\n".join(timeline)
    for topic, name in TOPICS.items():
        group = sorted((i for i in cards if cards[i]["topic"] == topic), key=lambda i: cards[i]["title"])
        top.extend([f"## [{name}]({topic}.md) · {len(group)}", ""])
        page = ["# " + name, "", "[Guide](README.md) · [All pictures](index.md) · [Timeline](timeline.md)", ""]
        for i in group:
            c = cards[i]
            top.append(f"- {link(i)} · {i}")
            page.append(f"- {link(i)}")
        top.append("")
        page.append("")
        for i in group:
            c = cards[i]
            page.extend([f"## {i}", "", "**" + md(c["title"]) + "**", "",
                         f"{c['date']} · {c['basis']}", "", md(c["intuition"]), ""])
            for caption, field in (("What survived", "realization"), ("Limit", "limit"), ("Try next", "probe")):
                page.extend([f"**{caption}**  ", md(c[field]), ""])
            page.extend([" · ".join(f"[{md(s['label'])}]({s['url']})" for s in c["sources"]), ""])
            if mentions[i]:
                page.extend(["Dated references · " + " · ".join(mentions[i]), ""])
            if related[i]:
                page.extend(["Compare · " + " · ".join(map(link, related[i])), ""])
            if c["aliases"]:
                page.extend(["Search terms · " + md(" · ".join(c["aliases"])), ""])
        yield topic + ".md", "\n".join(page)
    yield "index.md", "\n".join(top)


def offline(db):
    template = (HOME / "viewer.html").read_text(encoding="utf-8")
    marker = '<script type="application/json" id="archive"></script>'
    require(template.count(marker) == 1, "broken HTML template")
    payload = json.dumps(dict(db, topics=TOPICS), ensure_ascii=False).replace("<", r"\u003c")
    return template.replace(marker, marker.replace("></script>", ">" + payload + "</script>"))


def generate(db, write=False, folder=HOME):
    for name, value in pages(db):
        path = folder / name
        if write:
            path.write_bytes(value.encode("utf-8"))
        require(path.is_file() and path.read_bytes() == value.encode("utf-8"),
                f"stale {name}, run python scripts/intuition_index.py --write")


def main():
    db = read_data()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="*", help="words, card IDs, source names or prompt IDs")
    parser.add_argument("--topic", choices=TOPICS)
    parser.add_argument("--month", help="reported occurrence month, YYYY-MM")
    parser.add_argument("--family", choices=[*db["families"], "lead"])
    parser.add_argument("--json", action="store_true", help="return full matching cards with occurrences")
    parser.add_argument("--full", action="store_true", help="print details and pinned sources")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true", help="validate data and generated pages offline")
    group.add_argument("--write", action="store_true", help="regenerate Markdown views")
    group.add_argument("--html", type=Path, help="write a standalone searchable viewer")
    args = parser.parse_args()
    pins = validate(db)
    if args.month:
        date.fromisoformat(args.month + "-01")
    if args.html:
        require(args.html.suffix.lower() == ".html" and args.html.resolve() != (HOME / "viewer.html").resolve(),
                "choose an output HTML file separate from the template")
        args.html.write_text(offline(db), encoding="utf-8")
        return 0
    if args.write or args.check:
        generate(db, args.write)
        offline(db)
        print(f"{len(db['cards'])} cards, {len(db['events'])} dated references, {pins} source files")
        print(dict(Counter(e["family"] for e in db["events"])))
        return 0
    found = select(db, " ".join(args.terms), args.topic, args.month, args.family)
    if args.json:
        print(json.dumps(found, ensure_ascii=False, indent=2))
    else:
        for c in found:
            print(f"{c['id']}  {c['title']}  [{c['topic']}]")
            if args.full or len(found) == 1:
                print(f"  {c['date']} · {c['basis']}")
                for label, key in zip(("Idea", "Result", "Limit", "Probe"), FIELDS[1:]):
                    print(" ", label, "·", c[key])
                for s in c["sources"]:
                    print(" ", s["label"], s["url"])
                for e in c["events"]:
                    print(" ", e["id"], e["when"], e["kind"], e["text"], source(e, db) or "")
                print()
        if not found:
            print("No matching cards in this index.", file=sys.stderr)
    return 0 if found else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (KeyError, ValueError, OSError) as problem:
        sys.exit(str(problem))
