"""Discriminating probe for OM-S3 (stdlib, exact counts): is the bound
p_u(n) >= N_x(2^n) anywhere near tight on actual long survivors?

For every odd x <= LIMIT with shortened stopping time >= SIGMA_MIN, take the
path to the vacuum (length tau) and the mid scale n* = ceil(log2 tau) + 2,
where a random-looking sequence already shows ~tau distinct windows.  Report
p(n*)/tau (window richness; p counts windows starting on the path) and
N_x(2^n*)/tau (fraction of the path below 2^n*).  OM-S3 says p >= N always.
    python tightness_probe.py            # writes receipts/tightness_probe.json
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import om_core as c

LIMIT, SIGMA_MIN = 1 << 20, 100

def stopping_time(x, cap=400):
    y, j = x, 0
    while j < cap:
        y = c.T(y); j += 1
        if y < x:
            return j
    return cap

rows = []
for x in range(3, LIMIT, 4):                 # x = 3 mod 4 (x = 1 mod 4 stops in 2 steps)
    if stopping_time(x) < SIGMA_MIN:
        continue
    path = c.path_to_root(x)
    tau = len(path)
    bits = [v & 1 for v in path] + [0, 1] * 200      # the path ends at 4; the vacuum continuation is 2, 1, 2, 1, ... (parities 0, 1)
    assert bits == [v & 1 for v in c.orbit(x, tau + 399)]  # independent replay of the padded journal
    n = (tau - 1).bit_length() + 2
    N = sum(1 for v in path if v < (1 << n))
    p = len({tuple(bits[i:i + n]) for i in range(tau)})
    assert p >= N                              # OM-S2/S3
    rows.append([x, tau, n, p, N])
rich = sorted(r[3] / r[1] for r in rows)
low = sorted(r[4] / r[1] for r in rows)
ratio = sorted(r[3] / max(r[4], 1) for r in rows)
out = {"limit": LIMIT, "sigma_min": SIGMA_MIN, "survivors": len(rows),
       "p(n*)/tau  min, median": [rich[0], rich[len(rich) // 2]],
       "N(2^n*)/tau  median, max": [low[len(low) // 2], low[-1]],
       "p/N  min, median": [ratio[0], ratio[len(ratio) // 2]],
       "sample (x, tau, n*, p, N)": rows[:6]}
json.dump(out, open(os.path.join(HERE, "receipts", "tightness_probe.json"), "w"), indent=1)
print(json.dumps(out))
