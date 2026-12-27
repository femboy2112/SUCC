"""Exact finite witness probes; no infinite or physical claim is certified."""
from __future__ import annotations

from fractions import Fraction
from itertools import product
import json
import random

from observational_succ.duck_bbp import lifted_orbit, partial_transport_residual


def profile_diagonal(words, addresses, width, alphabet=2, *, mutant=False):
    """Return full profiles, target and every separating member of its fiber.

    words is a finite, explicitly realized family, not a completion.
    Addresses follow that same ordered family.
    """
    words = tuple(map(tuple, words))
    addresses = tuple(addresses)
    if width < 1 or alphabet < 2 or len(words) != len(addresses):
        raise ValueError("invalid dimensions")
    if len(set(words)) != len(words) or any(
        len(w) != width or any(not 0 <= v < alphabet for v in w) for w in words
    ) or any(not 0 <= a < width for a in addresses):
        raise ValueError("invalid word/address")
    fibers = tuple(tuple(w for w, b in zip(words, addresses) if b == a)
                   for a in range(width))
    profiles = tuple(tuple(sorted({w[a] for w in fibers[a]})) for a in range(width))
    if mutant:
        target = tuple(v[0] if v else 0 for v in profiles)
    elif alphabet == 2:
        target = tuple(int(1 not in v) for v in profiles)
    else:
        target = tuple((v[0] + 1) % alphabet if len(v) == 1 else 0
                       for v in profiles)
    result = {"target": target, "profiles": profiles, "fibers": fibers}
    if target not in words:
        return dict(result, status="unrealized")
    c = addresses[words.index(target)]
    separating = tuple(w for w in fibers[c] if w[c] != target[c])
    return dict(result, status="collision" if separating else "no-collision",
                coordinate=c, separating=separating)


def verify_receipt(words, addresses, width, alphabet, receipt):
    """Independent verifier: rescan the incidence instead of trusting profiles."""
    words = tuple(map(tuple, words))
    addresses = tuple(addresses)
    target = tuple(receipt["target"])
    if len(target) != width:
        return False
    for a in range(width):
        actual = [w for i, w in enumerate(words) if addresses[i] == a]
        if tuple(receipt["fibers"][a]) != tuple(actual):
            return False
        values = set(w[a] for w in actual)
        if set(receipt["profiles"][a]) != values:
            return False
        if alphabet == 2:
            if target[a] != int(all(w[a] == 0 for w in actual)):
                return False
        elif target[a] != (0 if len(values) != 1 else (next(iter(values)) + 1) % alphabet):
            return False
    if target not in words:
        return receipt["status"] == "unrealized"
    c = addresses[words.index(target)]
    independent = tuple(w for w, b in zip(words, addresses)
                        if b == c and w[c] != target[c])
    return (receipt["status"] == "collision" and receipt["coordinate"] == c
            and bool(independent) and tuple(receipt["separating"]) == independent)


def boolean_seam(words, addresses, width):
    """Retain both anti-fiber diagonals and signed local occupancy defects."""
    fibers = [[w for w, b in zip(words, addresses) if b == a]
              for a in range(width)]
    minus = tuple(int(not any(w[a] for w in f)) for a, f in enumerate(fibers))
    plus = tuple(int(not all(w[a] for w in f)) for a, f in enumerate(fibers))
    signed = tuple(y-x for x, y in zip(minus, plus))
    for a, f in enumerate(fibers):
        expected = -1 if not f else int(len({w[a] for w in f}) == 2)
        if signed[a] != expected:
            raise AssertionError("signed seam")
    if plus in words:
        c = addresses[words.index(plus)]
        if plus[c] != 1 or not any(w[c] == 0 for w in fibers[c]):
            raise AssertionError("plus witness")
    excess = sum(max(len(f)-1, 0) for f in fibers)
    vacant = sum(not f for f in fibers)
    if excess-vacant != len(words)-width:
        raise AssertionError("incidence index")
    return {"minus": minus, "plus": plus, "signed": signed,
            "kernel_rank": excess, "cokernel_rank": vacant}

def decoder_diagonal(rows, alphabet):
    """Lawvere target; each diagonal coordinate directly certifies omission."""
    rows = tuple(map(tuple, rows))
    width = len(rows)
    if alphabet < 2 or any(len(row) != width for row in rows):
        raise ValueError("invalid decoder")
    result = tuple((rows[a][a] + 1) % alphabet for a in range(width))
    if any(result[a] == rows[a][a] for a in range(width)):
        raise AssertionError("fixed point")
    return result


def paired_receipt(words, addresses, decoder, alphabet):
    """Omission carried to collision or explicit local address drift."""
    target = decoder_diagonal(decoder, alphabet)
    if target not in words:
        return {"status": "unrealized", "target": target}
    c = addresses[words.index(target)]
    other = tuple(decoder[c])
    other_address = addresses[words.index(other)]
    return {"target": target, "address": c, "decoded": other,
            "decoded_address": other_address, "values": (target[c], other[c]),
            "status": "collision" if c == other_address else "drift"}


def section_bijection(words, addresses):
    """A declared finite first-in-order section and exact marked inverse."""
    section = {}
    for w, a in zip(words, addresses):
        section.setdefault(a, w)
    omitted = tuple(w for w in words if w not in section.values())
    carries = tuple((a, w, section[a]) for w, a in zip(words, addresses)
                    if w != section[a])
    if tuple(c[1] for c in carries) != omitted:
        raise AssertionError("section witnesses lost")
    return omitted, carries


def variance_ledger(words, addresses, coordinate, weights):
    """Independent centered and pairwise variance forms, exact rational."""
    centered = pairwise = Fraction()
    for a in set(addresses):
        points = [(w[coordinate], q) for w, b, q in zip(words, addresses, weights)
                  if b == a]
        mass = sum(q for _, q in points)
        mean = sum(v*q for v, q in points) / mass
        centered += sum(q*(v-mean)**2 for v, q in points)
        pairwise += sum(q*r*(v-u)**2 / mass for i, (v, q) in enumerate(points)
                        for u, r in points[i+1:])
    if centered != pairwise:
        raise AssertionError("variance identity failed")
    return centered


def native_clock(width):
    words = tuple(tuple((n >> a) & 1 for a in range(width))
                  for n in range(2**width))
    addresses = tuple(n % width for n in range(len(words)))
    p = profile_diagonal(words, addresses, width)
    if not verify_receipt(words, addresses, width, 2, p):
        raise AssertionError("native witness rejected")
    D = words.index(p["target"])
    S = words.index(p["separating"][0])
    c = p["coordinate"]
    mu = Fraction(1, len(words))
    energy = variance_ledger(words, addresses, c, (mu,)*len(words))
    lower = mu / len(p["fibers"][c])
    if not energy >= lower > 0:
        raise AssertionError("variance lower bound failed")
    states = [lifted_orbit(n) for n in (D, S)]
    # Independent recomputation from the literal signed four-pole forcing.
    def literal(n):
        return sum((16**(n-j)*(Fraction(4, 8*j-7)-Fraction(2, 8*j-4)
                                  -Fraction(1, 8*j-3)-Fraction(1, 8*j-2))
                    for j in range(1, n+1)), Fraction())
    for n, u in zip((D, S), states):
        if literal(n) != u or (n and partial_transport_residual(n, 3) != 0):
            raise AssertionError("source passport mismatch")
    return {"width": width, "encoder": "n mod width", "target_index": D,
            "other_index": S, "coordinate": c, "values": [words[D][c], words[S][c]],
            "profiles": p["profiles"], "seam": boolean_seam(words, addresses, width),
            "local_fiber": [words.index(w) for w in p["fibers"][c]],
            "separating_indices": [words.index(w) for w in p["separating"]],
            "unwrapped_BBP_states": [str(v) for v in states],
            "variance": str(energy), "lower_bound": str(lower),
            "kernel_rank": len(words)-len(set(addresses))}


def run():
    cases = {}
    for width, alphabet in [(1, 2), (2, 2), (3, 2), (1, 3), (2, 3)]:
        words = tuple(product(range(alphabet), repeat=width))
        n = 0
        for addresses in product(range(width), repeat=len(words)):
            receipt = profile_diagonal(words, addresses, width, alphabet)
            if not verify_receipt(words, addresses, width, alphabet, receipt):
                raise AssertionError((width, alphabet, addresses, receipt))
            omitted, carry = section_bijection(words, addresses)
            if len(omitted) != len(words)-len(set(addresses)) or len(carry) != len(omitted):
                raise AssertionError("fiber count")
            if alphabet == 2:
                seam = boolean_seam(words, addresses, width)
                if seam["minus"] != receipt["target"]:
                    raise AssertionError("orientation disagreement")
            n += 1
        # Independent decoder enumeration: every omission must be absent.
        decoders = 0
        for rows in product(words, repeat=width):
            if decoder_diagonal(rows, alphabet) in rows:
                raise AssertionError("decoder escape failed")
            decoders += 1
        cases[f"{width}x{alphabet}"] = {"encoders": n, "decoders": decoders}
    # Holdout across larger address sets and non-Boolean alphabets.
    rnd = random.Random(20261224)
    holdout = 0
    for width, alphabet in [(4, 2), (5, 2), (6, 2), (3, 3), (3, 4)]:
        words = tuple(product(range(alphabet), repeat=width))
        for _ in range(80):
            addresses = tuple(rnd.randrange(width) for _ in words)
            receipt = profile_diagonal(words, addresses, width, alphabet)
            if not verify_receipt(words, addresses, width, alphabet, receipt):
                raise AssertionError("holdout rejected")
            section = {}
            for w, a in zip(words, addresses):
                section.setdefault(a, w)
            # Fill empty address slots arbitrarily; occupied slots are honest.
            decoder = tuple(section.get(a, words[0]) for a in range(width))
            if paired_receipt(words, addresses, decoder, alphabet)["status"] != "collision":
                raise AssertionError("section reversal")
            holdout += 1
    # Adversarial controls: wrong singleton law and omitted realization.
    words = tuple(product(range(2), repeat=2))
    mutant = profile_diagonal(words, (0, 0, 0, 1), 2, mutant=True)
    if verify_receipt(words, (0, 0, 0, 1), 2, 2, mutant):
        raise AssertionError("mutation survived")
    truncated = profile_diagonal(((0,),), (0,), 1)
    if truncated["status"] != "unrealized" or not verify_receipt(((0,),), (0,), 1, 2, truncated):
        raise AssertionError("closure control")
    words = tuple(product(range(2), repeat=2))
    drift = paired_receipt(words, (1, 0, 0, 0), ((0,0), (0,0)), 2)
    if drift["status"] != "drift":
        raise AssertionError("drift hidden")
    exact_native = [native_clock(m) for m in (1, 2, 3, 4, 5, 6, 7)]
    seam = [{"width": m, "realizing_index": 2**m-1,
             "next_bit": ((2**m-1) >> m)&1} for m in (1, 2, 8, 32, 64)]
    queries = (0, 1, 5, 18)
    k = 19
    p0 = lambda n: n+1
    p1 = lambda n: 0 if n == k else n+1
    if tuple(map(p0, queries)) != tuple(map(p1, queries)) or p0(k) == p1(k):
        raise AssertionError("finite query control")
    # Finite envelope checks the two local profiles; the text proves the
    # infinite claim from the explicit formulas, not a numerical limit.
    if any(p0(n) == 0 for n in range(k+1)) or p1(k) != 0:
        raise AssertionError("query mutation did not flip vacancy")
    return {"finite_exhaustive": cases, "holdout_seed": 20261224,
            "holdout_count": holdout, "mutation_rejected": True,
            "restricted_family_control": truncated, "address_drift": drift,
            "native_clock": exact_native, "completion_seam": seam,
            "finite_query_control": {"queried_indices": queries,
                                     "mutated_index": k,
                                     "p0_at_mutation": p0(k), "p1_at_mutation": p1(k),
                                     "h_minus0": [1, 0]},
            "scope": "finite exact probes only; proofs in MANUSCRIPT.md"}


if __name__ == "__main__":
    payload = run()
    print(json.dumps(payload, sort_keys=True, indent=2))
