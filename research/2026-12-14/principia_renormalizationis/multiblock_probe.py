"""Independent literal shortened-clock oracle; Python 3 standard library."""
import hashlib
import json
from pathlib import Path


def block(n):
    while n % 2:
        n = (3 * n + 1) // 2
    while not n % 2:
        n //= 2
    return n


def run():
    seeds = list(range(1, 131072, 2))
    history = [seeds]
    owners = dict(zip(seeds, seeds))
    live_equal = set(seeds[1:])
    live_async = set(seeds[1:])
    rows = []
    for depth in range(1, 13):
        current = [block(x) for x in history[-1]]
        history.append(current)
        equal = {}
        for n, m in zip(seeds, current):
            equal.setdefault(m, n)
            owners[m] = min(n, owners.get(m, n))
        live_equal = {n for n in live_equal
                      if equal[current[n // 2]] == n and current[n // 2] >= n}
        live_async = {n for n in live_async
                      if all(owners[level[n // 2]] == n for level in history)}
        rows.append([depth, len(equal), len(live_equal), len(live_async),
                     current[15], equal[current[15]], owners[31]])
    path = [31]
    while path[-1] != 1:
        path.append(block(path[-1]))
        assert len(path) < 100
    assert block(27) == 31
    assert rows[0][2] == 12507 and rows[0][5] == 31
    assert rows[0][6] == 27 and rows[-1][2] == 216
    return {"sources": len(seeds), "columns": ["depth", "equal_fibers",
            "equal_live", "async_live", "31_endpoint", "31_equal_min", "31_async_owner"],
            "rows": rows, "31_path": path}


if __name__ == "__main__":
    data = Path(__file__).read_bytes()
    blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    print(json.dumps({"git_blob": blob, **run()}, indent=2))
