#!/usr/bin/env python3
"""Resolve a merge conflict where BOTH sides only insert one contiguous block at the same base position
(e.g. docs/CLAIM_LEDGER.md when two PR branches each append their ledger section after the same line).
Result = base[:k] + ours_block + blank separator (if missing) + theirs_block + base[k:].
Refuses (exit 3) if either side changes base lines or inserts at different positions.
Usage (inside a repo with an in-progress merge): python3 -I resolve_append_conflict.py <path>"""
import subprocess, sys
p = sys.argv[1]
def stage(n): return subprocess.run(['git', 'show', f':{n}:{p}'], capture_output=True, text=True, check=True).stdout.split('\n')
base, ours, theirs = stage(1), stage(2), stage(3)
def split(side):
    k = 0
    while k < len(base) and k < len(side) and base[k] == side[k]: k += 1
    tail = len(base) - k
    if side[len(side) - tail:] != base[k:]: sys.exit(f'side changes base lines near line {k+1}; manual review required') or 3
    return k, side[k:len(side) - tail]
k1, A = split(ours); k2, B = split(theirs)
if k1 != k2: sys.exit(f'insertions at different base lines ({k1+1} vs {k2+1}); manual review required')
sep = [''] if A and A[-1].strip() and B and B[0].strip() else []
open(p, 'w').write('\n'.join(base[:k1] + A + sep + B + base[k1:]))
subprocess.run(['git', 'add', p], check=True)
print('resolved', p, subprocess.run(['git', 'hash-object', p], capture_output=True, text=True).stdout.strip())
