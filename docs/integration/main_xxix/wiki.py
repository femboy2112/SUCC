"""Render GitHub Wiki links as repository links and verify the reading set.

Usage from the root of SUCC, with a checkout of the staged wiki edition:
python docs/integration/main_xxix/wiki.py path/to/wiki [--write]
"""
import argparse
from collections import Counter
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "docs/wiki"
REPO = "https://github.com/femboy2112/SUCC"
REV = "6c211fc481bed3e93d2f94d0e140b83e52ce08ce"
REF = re.compile(r"\[\[([^\]\n]+)\]\]")
WIKI = re.compile(r"\]\(" + re.escape(REPO) + r"/wiki/([^)]+)\)")
SOURCE = re.compile(r"\]\(" + re.escape(REPO) + r"/(?:tree|blob)/([^/]+)/([^#)]+)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("wiki", type=Path)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    def fetch(*cmd):
        return subprocess.check_output(["git", "-C", str(args.wiki), *cmd]).decode()
    files = fetch("ls-tree", "--name-only", REV).splitlines()
    pages = {f[:-3]:fetch("show",REV+":"+f) for f in files if f.endswith(".md")}
    if args.write:
        OUT.mkdir(exist_ok=True)
    graph = {page:set() for page in pages}
    links = []
    objects = []
    for title, raw in pages.items():
        def target(value):
            name, marker, anchor = unquote(value).partition("#")
            name = name.replace(" ", "-")
            if name not in pages:
                raise ValueError((title, name))
            graph[title].add(name)
            links.append((title,name))
            return name + ".md" + marker + anchor

        def convert(match):
            part = match[1].rsplit("|", 1)
            label = part[0] if len(part) == 2 else part[0].replace("-", " ")
            return "[" + label + "](" + target(part[-1]) + ")"
        rendered = WIKI.sub(lambda m: "]("+target(m[1])+")", REF.sub(convert,raw))
        for ref, path in SOURCE.findall(rendered):
            if ref == "main":
                if not (ROOT/unquote(path)).exists():
                    raise ValueError(path)
            else:
                objects.append(ref+":"+unquote(path))
        rendered = rendered.replace(REPO+"/blob/main/","../../").replace(REPO+"/tree/main/","../../")
        p = OUT / (title + ".md")
        if args.write:
            p.write_text(rendered,encoding="utf-8")
        if p.read_text(encoding="utf-8") != rendered:
            raise ValueError(p)
    found = {"Home","_Sidebar","_Footer"}
    for _ in pages:
        found |= set.union(*(graph[t] for t in found))
    if found != pages.keys() or set(p.stem for p in OUT.glob("*.md")) != found:
        raise ValueError("page set or connectivity")
    result = subprocess.check_output(["git","cat-file","--batch-check"],cwd=ROOT,
        input="".join(x+"\n" for x in sorted(set(objects))),text=True)
    if any(x.endswith(" missing") for x in result.splitlines()):
        raise ValueError("historical reference missing")
    def urls(text):
        return re.findall(r"\]\((" + re.escape(REPO) + r"/blob/[^)]+)\)",text)
    wanted = Counter(urls(row)[0] for row in (ROOT/"docs/principia/PACKETS.md").read_text(
        encoding="utf8").splitlines() if row.startswith("| ["))
    absent = wanted-Counter(urls(pages["Bookset-Origin-Crosswalk"]))
    if absent:
        raise ValueError(absent)
    print(len(pages),"pages,", len(links),"navigation links,",len(objects),
          "historical references,", sum(wanted.values()),"registered entries")


if __name__ == "__main__":
    main()
