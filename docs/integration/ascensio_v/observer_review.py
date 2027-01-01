"""Replay marked lifts, exact auxiliary symbols and paid finite continuations."""
from fractions import Fraction as Q
from itertools import product
import json
from math import prod

from observational_succ.ascensio_observers import JointFamily, gamma
from observational_succ.cucc import Context
from observational_succ.future_safe_quotient import (
    Edge, Machine, State, distinguishing_word, minimize,
    minimum_distinguishing_budget, trace, verify_certificate,
)
from observational_succ.marked_affine import MarkedPath, diagonal
from observational_succ.talisman_ehhs import modular_bit


def require(condition, message):
    if not condition:
        raise ValueError(message)


def parity_control():
    context = Context("parity triples", "declared finite table", "x,y,z")
    bits = tuple(product((0, 1), repeat=2))
    family = JointFamily(context, ("x", "y", "z"), tuple(
        ((a, b), (a, b, a ^ b)) for a, b in bits
    ))
    for left, right in (("x", "y"), ("x", "z"), ("y", "z")):
        require(family.pair(left, right).edges == frozenset(bits), "lost proper marginal")
    require(family.lifts((1, 1, 0)) == ((1, 1),), "lost common witness")
    require(family.lifts((1, 1, 1)) == (), "glued incompatible marginals")
    blind = family.restrict()
    split, = blind.refine({world: a ^ b for world, (a, b, _) in family.rows})
    require(split.classes == ((0, ((0, 0), (1, 1))), (1, ((0, 1), (1, 0)))),
            "wrong target partition")
    return {"same_old_report": list(split.report), "colliding_histories": split.collision,
            "auxiliary_symbols": len(split.classes), "simultaneous_parity_cells": len(family.image)}


def continuation_control():
    context = Context("paid two-step machine", "declared finite table", "reported labels")
    names = ("a", "b", "a_ready", "b_ready", "done")
    public = ("same", "same", "ready", "ready", "done")
    family = JointFamily(context, ("public",), tuple(zip(names, ((v,) for v in public))))
    machine = Machine(
        tuple(State(name, context.source, obs) for name, obs in zip(names, public)),
        ("prepare", "read", "inspect"),
        (Edge("a", "prepare", "a_ready", Q(2)), Edge("b", "prepare", "b_ready", Q(2)),
         Edge("a_ready", "read", "done", Q(3)), Edge("a", "inspect", "done", Q(8))),
    )
    certificate = minimize(machine)
    require(verify_certificate(machine, certificate), "unstable continuation quotient")
    short = distinguishing_word(machine, "a", "b")
    paid = minimum_distinguishing_budget(machine, "a", "b")
    require(short == ("inspect",) and paid is not None and
            (paid.budget, paid.word) == (Q(5), ("prepare", "read")), "wrong paid separator")
    words = tuple(word for length in range(3) for word in product(machine.actions, repeat=length))
    signatures = {name: tuple(trace(machine, name, word) for word in words) for name in names}
    ids = {state: i for i, block in enumerate(certificate.blocks) for state in block}
    require(all((signatures[x] == signatures[y]) == (ids[x] == ids[y])
                for x, y in product(names, repeat=2)), "literal replay disagrees")
    availability = tuple(trace(machine, name, paid.word) for name in ("a", "b"))
    require(availability[0][-1][0] == "step" and availability[1][-1] == ("unavailable", "read"),
            "lost enabledness witness")
    split = family.refine(signatures)
    require(split[0].collision == ("a", "b"), "missing marked collision")
    return {"shortest": short, "least_budget_word": paid.word, "least_budget": str(paid.budget),
            "trace": availability, "blocks": certificate.blocks,
            "auxiliary_symbols": max(len(fiber.classes) for fiber in split)}


def carry_and_phase_control():
    paths = [MarkedPath(diagonal(seed, f"literal start {seed}", 0), word) for seed, word in
             ((195, (1, 4)), (1041, (2, 3, 4)))]
    histories = tuple(tuple(point.arch for point in p.replay()) for p in paths)
    require(histories[0][-2:] == histories[1][-2:] == (293, 55), "last-arrow fixture drift")
    carries = tuple(p.transport.action.C for p in paths)
    require(carries[0] != carries[1], "same arrow erased chronological carry")
    lanes = tuple(gamma(p.labels, 2, Q(1, 3)) for p in paths)
    require(all(gamma(row, -2, Q(1, 3)) == p.labels for row, p in zip(lanes, paths)),
            "marked Gamma inversion failed")

    # Coherence on the |00>, |11> support is a declared input. Z acts
    # diagonally and X flips, so each simultaneous product can be evaluated
    # exactly on the same two prepared states.
    def expectation(left, right, population, coherence):
        density = ((population, coherence), (coherence, 1 - population))
        return sum(((-1) ** (a * ((left == "Z") + (right == "Z")))) * density[i][a]
                   for a, i in product((0, 1), repeat=2)
                   if (a ^ (left == "X"), a ^ (right == "X")) == (i, i))

    records = {
        name: {a + b: str(expectation(a, b, Q(1, 2), coherence))
               for a, b in product("ZX", repeat=2)}
        for name, coherence in (("coherent", Q(1, 2)), ("dephased", Q(0)),
                                ("opposite_phase", Q(-1, 2)))
    }
    native = modular_bit((Q(1, 2), Q(1, 2)))
    require(Q(records["coherent"]["XX"]) ** 2 == native["two_sided_xx_squared"]
            and Q(records["dephased"]["XX"]) ** 2 == native["dephased_xx_squared"],
            "native preparation mismatch")
    require(records["coherent"] == {"ZZ": "1", "ZX": "0", "XZ": "0", "XX": "1"} and
            records["dephased"]["XX"] == "0" and records["opposite_phase"]["XX"] == "-1",
            "unmarked phase or dephasing")
    # The selector is the already fixed joint X read. The new preparation
    # changes the population and retains the independent sign control.
    held_out = (Q(16, 25), Q(9, 25))
    coherence = Q(12, 25)
    require(coherence**2 == prod(held_out), "nonpure held-out input")
    signed = tuple(expectation("X", "X", held_out[0], sign * coherence) for sign in (1, 0, -1))
    require(signed == (Q(24, 25), Q(0), Q(-24, 25)), "failed held-out phase prediction")
    require(signed[0]**2 == modular_bit(held_out)["two_sided_xx_squared"],
            "held-out native transition strength disagrees")
    return {"affine_carries": list(map(str, carries)), "signed_gamma": [list(map(str, lane)) for lane in lanes],
            "prepared_model_expectations": records,
            "held_out_populations": held_out, "held_out_signed_XX": signed}


def main():
    result = {"joint": parity_control(), "availability": continuation_control(),
              "carry_and_phase": carry_and_phase_control()}
    print(json.dumps(result, default=str, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
