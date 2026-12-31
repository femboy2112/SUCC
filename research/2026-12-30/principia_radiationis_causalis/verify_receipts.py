"""Compare exact full mode replay to committed compact digests and fields."""
from pathlib import Path
import sys,json
from probe import digest
P=Path(__file__).resolve().parent

def verify(complete,compact,groups):
    counts={}
    for g in groups:
        raw=complete[g];want=compact[g]
        assert len(raw)==len(want)
        for a,b in zip(raw,want):
            assert {k:v for k,v in a.items() if k not in ("full","native","raw","completed")}==b
            if "full" in a:assert digest(a["full"])==b["digest"],g
            else:
                assert digest(a["native"])==b["native_digest"]
                assert digest(a["raw"])==b["raw_digest"]
                assert digest(a["completed"])==b["completed_digest"]
        counts[g]=len(raw)
    assert {k:v for k,v in complete.items() if k not in groups}=={k:v for k,v in compact.items() if k not in groups}
    return counts

if __name__=="__main__":
    if len(sys.argv)!=3:raise SystemExit("usage: verify_receipts.py MAIN_FULL SISTER_FULL")
    if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
    for path,compact,groups in ((sys.argv[1],"RECEIPT.json",("reference","fibonacci","silent","bank","holdouts")),
        (sys.argv[2],"SISTER_RECEIPT.json",("native","controls","jstar"))):
        # Load separately; full streams not committed; deterministic replay available.
        a=json.loads(Path(path).read_text());b=json.loads((P/compact).read_text())
        print(compact,verify(a,b,groups))
        del a,b
