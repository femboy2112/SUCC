"""Run from this directory or repository root. Prints a canonical JSON receipt."""
from hashlib import sha256
from itertools import product
import json
from random import Random

import reserve as R


def literal(x):
    path = [x]
    while x % 2:
        x = (3*x+1)//2
        path.append(x)
    while x % 2 == 0:
        x //= 2
        path.append(x)
    return path


def run():
    seed = 0xC0211110
    rng = Random(seed)
    starts = list(range(1, 8192, 2)) + [rng.getrandbits(173) | 2**172 | 1 for _ in range(256)]
    digest = sha256()
    ties = matches = 0
    for x in starts:
        z = R.local(x)
        v = R.PCC.run(x)
        ties += v["chi"] is not None
        path = literal(x)
        assert path == v["replay"]["path"]
        digest.update((str(path)+"\n").encode())
        if z["copies"] is None:
            assert path[-1] == x
            continue
        count, y = 0, x
        while True:
            path = literal(y)
            a = sum(t % 2 for t in path[:-1])
            y = path[-1]
            if (a, len(path)-a-1, R.v2(y+1)) != (z["a"], z["e"], z["a"]):
                break
            count += 1
        assert z["copies"] == count
        matches += count
    examples = []
    for xs, terminal in [([83,47,121,91,103,175,445],167),
                         ([47,121,91,103,351,83],47), ([1,9],1), ([55,47],121)]:
        trace = R.PCC.sew(xs, terminal)
        rows = trace["rows"]
        examples.append(dict(starts=xs, end=terminal, faithful=trace["faithful"],
            surplus=[5*z["run"]["credit"]-z["run"]["before"][0] for z in rows],
            J=[z["J"] for z in rows], delta=[z["delta"] for z in rows],
            eta=[z["seam"][0] for z in rows]))
    words = [((2,1),), ((3,1),), ((4,2),), ((3,1),(2,1)), ((2,1),(3,1)), ((7,4),)]
    triples = []
    for a,b,c in product(words, repeat=3):
        if a == b or b == c:
            continue
        for ns in [(1,1,1), (2,4,3), tuple(rng.randrange(2,30) for _ in range(3))]:
            runs = list(zip((a,b,c), ns))
            x, step = R.cylinder(runs)
            t = R.triple(x+rng.randrange(0,16)*step, runs)
            for row in t["runs"]:
                y = row["x"]
                for u,e in row["word"]*row["n"]:
                    path = literal(y)
                    assert [v%2 for v in path[:-1]] == [1]*u+[0]*e
                    y = path[-1]
                assert y == row["y"]
            triples.append(t)
    return dict(seed=seed, ordered_paths_sha256=digest.hexdigest(), starts=len(starts),
                ties=ties, matched_edges=matches, examples=examples,
                core_paths=R.core(), slack=256*33**5-100**5,
                triples=len(triples), zeros=sum(t["numerator"]==0 for t in triples),
                triples_sha256=sha256(json.dumps(triples,sort_keys=True,default=str).encode()).hexdigest(),
                first=triples[0], last=triples[-1],
                small_first=R.triple(229638139, [(words[0],6),(words[1],1),(words[0],1)]))


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2, default=str))
