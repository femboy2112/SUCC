#!/bin/bash
# Resolve an in-progress merge conflict in docs/CLAIM_LEDGER.md where both sides only APPEND blocks
# after the same base line: keep ours (earlier PR) then theirs (later PR). Aborts if any other path conflicts.
set -euo pipefail
F=docs/CLAIM_LEDGER.md
others=$(git diff --name-only --diff-filter=U | grep -v "^$F$" || true)
[ -n "$others" ] && { echo "UNEXPECTED CONFLICTS: $others"; exit 2; }
git show :1:$F > /tmp/ledger.base; git show :2:$F > /tmp/ledger.ours; git show :3:$F > /tmp/ledger.theirs
# safety: both sides must be pure insertions relative to base
for s in ours theirs; do
  if diff /tmp/ledger.base /tmp/ledger.$s | grep -q '^<'; then echo "side $s deletes base lines; manual review required"; exit 3; fi
done
git merge-file --union -p /tmp/ledger.ours /tmp/ledger.base /tmp/ledger.theirs > $F
git add $F
echo "resolved $F blob $(git hash-object $F)"
