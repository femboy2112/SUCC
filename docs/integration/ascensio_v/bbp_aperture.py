"""Retain both orientations and ordered symbolic log-prime charge on BBP fixtures."""
import argparse
from fractions import Fraction as Q
import json
from math import prod

from observational_succ.defect_realization import common_bank_probe, distance


def require(condition, message):
    if not condition:
        raise ValueError(message)


def aperture_report(scale, tags, detail=False):
    fixture = common_bank_probe(scale, mode=3, D=4)
    clock = fixture["overlap"].start
    size = len(fixture["raw"])
    primes = fixture["bank"]["ports"]
    h, mode = fixture["H"], fixture["mode"]
    tower = fixture["tower"]
    base = tuple(Q(tower[n].scaled, tower[n].D) for n in range(clock, clock + size))
    descendant = tuple(Q(tower[n + h].scaled, tower[n + h].D)
                       for n in range(clock, clock + size))
    phase = tuple((mode * x) % 1 for x in descendant)
    labels = tuple(x * tags // 1 for x in phase)
    radius = Q(1, tags)
    classes = ("echo", "cheap", "residual")
    splits = ("all", "tags", "aperture")
    vectors = {split: {kind: [[0] * len(primes) for _ in base] for kind in classes}
               for split in splits}
    counts = {split: dict.fromkeys(classes, 0) for split in splits}
    details = []
    for row in fixture["pairs"]:
        i, j, kind = row["i"], row["j"], row["classification"]
        same_tag = labels[i] == labels[j]
        near = distance(phase[j] - phase[i]) <= radius
        require(not same_tag or near, "same phase tag outside the circle aperture")
        for split, use in zip(splits, (True, same_tag, near)):
            if use:
                counts[split][kind] += 2
                for p in row["bank_indices"]:
                    vectors[split][kind][i][p] += 1
                    vectors[split][kind][j][p] += 1
        if detail:
            details.append({**row, "clocks": (clock + i, clock + j),
                            "raw": (base[i], base[j]), "descendants": (descendant[i], descendant[j]),
                            "same_tag": same_tag, "in_aperture": near,
                            "reverse_integer_carry": -row["carry"]})
    require(vectors["all"] == fixture["symbolic_log_exponents"], "ordered charge disagrees with native")
    for kind in classes:
        for i, (full, same, near) in enumerate(zip(
                vectors["all"][kind], vectors["tags"][kind], vectors["aperture"][kind])):
            require(all(0 <= b <= c <= a for a, b, c in zip(full, same, near)),
                    f"negative or reordered charge at {clock + i}")
    total = {split: {kind: [sum(column) for column in zip(*vectors[split][kind])]
                     for kind in classes} for split in splits}
    require(counts["all"]["residual"] == 2 * fixture["counts"]["residual"],
            "missing orientation")
    result = {"scale": scale, "window": [clock, clock + size - 1], "tag_count": tags,
              "radius": str(radius), "mode": mode, "shift": h, "old_normalizer": fixture["M"],
              "primes_and_orders": [[p.p, p.order] for p in primes],
              "ordered_counts": counts, "log_prime_exponent_totals": total}
    if detail:
        result["per_start_log_prime_exponents"] = vectors
        result["forward_pair_marks"] = details
    return result


def controls():
    # One old cell of size N, Q=M equal subcells. Exact rooted products
    # reproduce the full-resolution loss without floating logarithms.
    m, n = 16, 32
    sizes = [n // m] * m
    refined = prod((n + m * size) ** size for size in sizes)
    require((n + m * n) ** n * 2 ** n == refined * (1 + m) ** n, "wrong sharp raw loss")
    # A parity return kernel has dense uncharged returns. A parity refinement
    # removes the whole complementary charge even with a two-valued tag.
    partner_residues = tuple(i % 2 for i in range(n))
    counts = tuple(sum(1 for partner in partner_residues if partner != source)
                   for source in partner_residues)
    require(set(counts) == {n // 2}, "wrong parity return control")
    return {"raw_full_resolution_ratio": str(Q(1 + m, 2)),
            "dense_return_full_charge": str(Q(m, 2)), "dense_return_tagged_charge": "0"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scale", type=int, default=1024)
    parser.add_argument("--tags", type=int, default=3)
    parser.add_argument("--detail", action="store_true")
    args = parser.parse_args()
    if args.tags < 1:
        parser.error("tags must be positive")
    report = aperture_report(args.scale, args.tags, args.detail)
    report["controls"] = controls()
    print(json.dumps(report, default=str, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
