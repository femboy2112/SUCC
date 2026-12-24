#!/usr/bin/env python3
"""Insert new numeric-origin rows into docs/principia/SOURCES.tsv keeping numeric order, named origins last.
Usage: python3 -I insert_sources_rows.py docs/principia/SOURCES.tsv rows.tsv"""
import sys
p, newf = sys.argv[1], sys.argv[2]
L = open(p).read().rstrip('\n').split('\n'); hdr, rows = L[0], L[1:]
new = [r for r in open(newf).read().rstrip('\n').split('\n') if r]
have = {r.split('\t')[0] for r in rows}
dup = [r.split('\t')[0] for r in new if r.split('\t')[0] in have]
if dup: sys.exit(f'origins already present: {dup}')
num = [r for r in rows if r.split('\t')[0].isdigit()]; named = [r for r in rows if not r.split('\t')[0].isdigit()]
out = [hdr] + sorted(num + new, key=lambda r: int(r.split('\t')[0])) + named
open(p, 'w').write('\n'.join(out) + '\n'); print(len(out) - 1, 'origins')
