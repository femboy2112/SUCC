"""Run the root unittest files, preserving discovery and splitting by module name."""
import hashlib
from pathlib import Path
import sys
import unittest


def leaves(suite):
    for test in suite:
        if isinstance(test, unittest.TestSuite):
            yield from leaves(test)
        else:
            yield test


if __name__ == "__main__":
    if not Path("tests").is_dir():
        raise SystemExit("Run from SUCC root with PYTHONPATH set to root.")
    shard, total = map(int, sys.argv[1:])
    if not 0 <= shard < total:
        raise SystemExit("Require 0 <= shard < total.")
    groups = unittest.defaultTestLoader.discover("tests", pattern="test_*.py")
    cases = list(leaves(groups))
    ordered = sorted({t.__class__.__module__ for t in cases})
    names = set(ordered[shard::total])
    selected = [t for t in cases if t.__class__.__module__ in names]
    digest = hashlib.sha256("\n".join(t.id() for t in selected).encode()).hexdigest()
    print("shard", shard, "of", total, "total discovered", len(cases),
          "selected", len(selected), "id sha256", digest, file=sys.stderr, flush=True)
    result = unittest.TextTestRunner(verbosity=1).run(unittest.TestSuite(selected))
    print("skips", [(t.id(), reason) for t, reason in result.skipped], file=sys.stderr)
    sys.exit(0 if result.wasSuccessful() else 1)
