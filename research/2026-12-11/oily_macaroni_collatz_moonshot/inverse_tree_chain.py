"""Exponent chain: positive subsolutions for EVERY real a in (0, A_TOP].

    python inverse_tree_chain.py            # writes receipts/inverse_tree_chain.json

A single certificate (k, a0, u) with exact multiplicative margin R = R1*R2,
    R u <= F_cert(u)      (F_cert uses verified dyadic lower weights at a0),
stays valid with margin R2 for every real a' with
    2^-a' >= W2/(2^B R1)   and   (3/2)^a' >= W3/(2^B R1),
an interval [Plo/DEN, Phi/DEN] computed by exact big-integer comparisons
(om_core.validity_interval).  The chain below is accepted only if consecutive
intervals overlap and the first one starts at <= 0, so the union is (0, A_TOP].

numpy is used only to propose vectors; each node is then verified by the
stdlib-only exact routine om_core.verify_tree_certificate_margin.
"""
from __future__ import annotations

import json
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import om_core as c  # noqa: E402
from inverse_tree_bigk import run  # noqa: E402

THR = {2: 0.4365, 3: 0.6112, 4: 0.6891, 5: 0.7335, 6: 0.7608, 7: 0.7825, 8: 0.8031, 9: 0.8168, 10: 0.8295, 11: 0.8417}  # OBSERVED floats, search hints only
DEN = 2000
S, B = 36, 25
RD = 1 << 24


def node(k: int, P: int):
    """Try exponent a0 = P/DEN at level k.  Returns dict or None."""
    p, q = P, DEN
    try:
        U, facts = run(k, p, q, S, B)
    except AssertionError:
        return None
    r = facts["float_ratio_bounds"][0]
    if r <= 1.0 + 4e-6:
        return None
    Rn = RD + int((r - 1) * 0.97 * RD)            # total margin R (exactly verified below)
    R1n = RD + int((r - 1) * 0.60 * RD)           # part spent on the exponent interval
    Ul = [int(t) for t in U]
    if not c.verify_tree_certificate_margin(k, p, q, Ul, S, B, Rn, RD):
        return None
    Plo, Phi = c.validity_interval(facts["W2"], facts["W3"], B, R1n, RD, DEN)
    R2 = Fraction(Rn, R1n)
    umin = Fraction(facts["min_live_U"], 1 << S)
    cnode = (R2 - 1) * umin
    return {"k": k, "a0": [p, q], "R_total": [Rn, RD], "R1": [R1n, RD], "interval": [Plo, Phi, DEN],
            "min_live_U": facts["min_live_U"], "c_node": [cnode.numerator, cnode.denominator],
            "c_node_float": float(cnode), "sha256_U": facts["sha256_U"], "float_ratio": r}


def build(a_top: float = 0.84, kmax: int = 11):
    nodes = []
    cover = 0                                     # in units 1/DEN; (0, cover/DEN] is covered
    P_top = int(round(a_top * DEN))
    while cover < P_top:
        placed = None
        for delta in (0.25, 0.15, 0.1, 0.06, 0.04, 0.025, 0.015, 0.01, 0.006, 0.004, 0.0025, 0.0015, 0.001, 0.0005):
            P = min(cover + int(round(delta * DEN)), P_top) if nodes else int(0.15 * DEN)
            a0 = P / DEN
            ks = [k for k in range(4, kmax + 1) if THR[k] >= a0 + 0.03] or [kmax]
            nd = node(ks[0], P)
            if nd is None and ks[0] != kmax:
                nd = node(kmax, P)
            if nd is None:
                continue
            Plo, Phi, _ = nd["interval"]
            if Plo <= cover and Phi > cover:
                placed = nd
                break
        if placed is None:
            raise RuntimeError(f"chain stuck at {cover}/{DEN}")
        nodes.append(placed)
        cover = placed["interval"][1]
        print(f"node k={placed['k']} a0={placed['a0'][0]/DEN:.4f} covers ({max(placed['interval'][0],0)/DEN:.4f}, {cover/DEN:.4f}]  c={placed['c_node_float']:.3e}", flush=True)
    # final exact acceptance test of the union
    lo_prev = 0
    for i, nd in enumerate(nodes):
        Plo, Phi, _ = nd["interval"]
        assert Plo <= lo_prev and Phi > lo_prev, "gap in chain"
        lo_prev = Phi
    assert lo_prev >= P_top
    cmin = min(Fraction(*nd["c_node"]) for nd in nodes)
    return {"claim": f"for every real a in (0, {P_top}/{DEN}] a positive margin subsolution exists",
            "A_TOP": [P_top, DEN], "nodes": nodes, "c_min": [cmin.numerator, cmin.denominator], "c_min_float": float(cmin),
            "S": S, "B": B}


if __name__ == "__main__":
    res = build()
    with open(os.path.join(HERE, "receipts", "inverse_tree_chain.json"), "w") as fh:
        json.dump(res, fh, indent=1)
        fh.write("\n")
    print("chain nodes:", len(res["nodes"]), "c_min:", res["c_min_float"])
