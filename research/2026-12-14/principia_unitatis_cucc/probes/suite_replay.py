"""Optional Linux fork replay of the same discovered tests by module, after editable install."""
from multiprocessing import get_context
import io
import json
import sys
import unittest
from pathlib import Path

def flatten(suite):
    for test in suite:
        if isinstance(test,unittest.TestSuite):
            yield from flatten(test)
        else:
            yield test

def run_module(name):
    stream=io.StringIO()
    res=unittest.TextTestRunner(stream=stream,verbosity=0).run(unittest.TestSuite(bank[name]))
    record = dict(module=name,tests=res.testsRun,skips=[(x.id(),why) for x,why in res.skipped],
                  ok=res.wasSuccessful(),expectedFailures=len(res.expectedFailures))
    if not res.wasSuccessful():
        record["output"]=stream.getvalue()
    return record

if __name__=="__main__":
    assert Path("tests").is_dir(), "Run from the repository root"
    sys.path.insert(0,str(Path.cwd()))
    bank={}
    for t in flatten(unittest.defaultTestLoader.discover("tests",pattern="test_*.py")):
        bank.setdefault(type(t).__module__,[]).append(t)
    with get_context("fork").Pool(6,maxtasksperchild=25) as pool:
        rows=[]
        for result in pool.imap_unordered(run_module,sorted(bank),chunksize=1):
            rows.append(result)
            if len(rows)%100==0 or not result["ok"]:
                print(len(rows),result["module"],result["ok"],file=sys.stderr,flush=True)
    rows.sort(key=lambda x:x["module"])
    print(json.dumps(dict(total=sum(r["tests"] for r in rows),ok=all(r["ok"] for r in rows),
          skipped=sum(len(r["skips"]) for r in rows),modules=rows),sort_keys=True))
    sys.exit(int(not all(r["ok"] for r in rows)))
