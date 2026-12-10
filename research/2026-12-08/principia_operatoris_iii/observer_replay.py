"""Exact Helstrom benchmark through SUCC's existing observer entry points.

From the repository root run
PYTHONPATH=. python research/2026-12-08/principia_operatoris_iii/observer_replay.py
"""

import json
from fractions import Fraction as Q

from observational_succ.principia_observatoris import (
    bbp_forcing, predictive_completion, quotient_defect
)
from observational_succ.quantum_records import (
    INITIAL_ZERO, Instrument, QuantumObserver, measure_x, measure_z
)


def branch_map(matrix):
    """rho -> K rho K^t on (rho00,rho11,rho01), for symmetric real rho."""
    (a, b), (c, d) = matrix
    return ((a*a, b*b, 2*a*b), (c*c, d*d, 2*c*d), (a*c, b*d, a*d+b*c))


def success(instrument, alternative, reference, alt_label):
    other, = [k for k, _ in instrument.outcomes if k != alt_label]
    reference_success = instrument.probabilities(reference)[other]
    return (instrument.probabilities(alternative)[alt_label] + reference_success) / 2


def test_observer():
    # The authentic observer API counts BBP lanes from n=1.
    expected = Q(4) - Q(2, 4) - Q(1, 5) - Q(1, 6)
    assert bbp_forcing(1) == expected

    weight, separation = Q(9, 10), Q(1, 3)
    j = weight**2 * 2*separation*(1-separation)
    assert j == Q(9, 25)
    sine, cosine = Q(3, 5), Q(4, 5)
    assert sine**2 == j and cosine**2 == 1-j
    cross = cosine * sine
    def state(coherence):
        return ((1-j, coherence), (coherence, j))
    plus, minus, dephased = state(cross), state(-cross), state(0)

    positive = ((Q(1, 5), Q(2, 5)), (Q(2, 5), Q(4, 5)))
    negative = ((Q(4, 5), Q(-2, 5)), (Q(-2, 5), Q(1, 5)))
    helstrom = Instrument("OilyHelstrom", (("signal", positive), ("vacuum", negative)))
    z, x = measure_z(), measure_x()

    expected_coherent = (1+sine)/2
    expected_dephased = (1+j)/2
    assert success(helstrom, plus, INITIAL_ZERO, "signal") == expected_coherent == Q(4, 5)
    assert success(z, dephased, INITIAL_ZERO, "one") == expected_dephased == Q(17, 25)
    assert z.probabilities(plus) == z.probabilities(minus) == z.probabilities(dephased)
    assert success(helstrom, minus, INITIAL_ZERO, "signal") == Q(52, 125)
    assert success(x, plus, minus, "plus") == Q(49, 50)

    replays = 0
    for preparation in (INITIAL_ZERO, plus, minus, dephased):
        observer = QuantumObserver.initial_state(preparation)
        for label, _ in helstrom.outcomes:
            first = observer.advance(helstrom, label)
            second = first.advance(helstrom, label)
            assert second.joint_probability == first.joint_probability
            assert second.records[-1].conditional_probability == 1
            assert second.verify({helstrom.name: helstrom})
            replays += 1

    readout = ((1, 0, 0), (0, 1, 0))
    population_actions = tuple(branch_map(k) for _, k in z.outcomes)
    coherent_actions = tuple(branch_map(k) for _, k in helstrom.outcomes)
    assert all(quotient_defect(readout, a)["descends"] for a in population_actions)
    assert all(not quotient_defect(readout, a)["descends"] for a in coherent_actions)
    closed = predictive_completion(readout, population_actions)
    refined = predictive_completion(readout, population_actions + coherent_actions)
    assert closed["ranks"] == (2,) and refined["ranks"] == (2, 3)
    return {"source": "9/10 times (delta[1/3] - delta[0])",
            "energy": str(j), "coherent_optimum": str(expected_coherent),
            "dephased_optimum": str(expected_dephased), "wrong_orientation": "52/125",
            "sign_discrimination": "49/50", "repeated_records_verified": replays,
            "population_action_ranks": closed["ranks"],
            "ranks_after_helstrom_added": refined["ranks"]}


if __name__ == "__main__":
    print(json.dumps(test_observer(), indent=2))
