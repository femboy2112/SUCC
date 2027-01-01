#!/usr/bin/env python3
"""Replay paid return and interval boundaries at authenticated raw clocks."""

import argparse
from fractions import Fraction

from observational_succ.talisman_mantissa_transport import return_step
from observational_succ.talisman_primitive_conductance import (
    conductance_trace,
    conductance_window,
)


def check(actual, expected):
    if actual != expected:
        raise AssertionError(f"expected {expected!r}, got {actual!r}")


def window_with_spanning(trace, start, stop, *, require_native_spanning=False):
    """Keep the pinned native ledger and expose a link spanning the entire cut."""
    window = conductance_window(trace, start, stop)
    spanning = tuple(
        link["mark"] for link in trace["links"]
        if link["clocks"][0] < start <= stop < link["clocks"][1]
    )
    if require_native_spanning or "spanning" in window:
        check(window.get("spanning"), spanning)
    return {**window, "spanning": spanning}


def paid_returns(origin, length):
    """Join only returns whose closing arrow occurs in the paid raw prefix."""
    trace = conductance_trace(origin, length)
    events = {event["landing"]: event for event in trace["events"]}
    value = return_source = origin
    start = 0
    for landing in range(1, length+1):
        numerator = 3*value+1
        a = (numerator & -numerator).bit_length()-1
        target = numerator >> a
        if a != 1:
            replay = return_step(return_source)
            check((replay["h"], replay["g"], replay["target"]),
                  (landing-start, a-1, target))
            p, power, carry = replay["original_gamma"]
            check(p*target, power*return_source+carry)
            if landing in events:
                event = events[landing]
                check((event["clock"], event["arrow"]["source"],
                       event["arrow"]["target"]), (landing-1, value, target))
                check(event["form"]["letter"], a)
                check(replay["compensates"], True)
                check(3*replay["source_rank"]-16*replay["target_rank"] >= 6, True)
                check(paid_g_is_allowed(replay["h"], replay["g"]), True)
                event = {**event, "return_start": start, "return": replay}
                events[landing] = event
            start = landing
            return_source = target
        value = target
    check(all("return" in event for event in events.values()), True)
    return trace, events, value


def paid_g_is_allowed(h, g):
    if h == 1:
        return g >= 3
    depth = 3**(h-1)
    if g % depth:
        return False
    residue = (g // depth) % 3
    return residue in (0, 1 if h % 2 else 2)


def check_link_cuts(require_native_spanning):
    trace, events, _ = paid_returns(18207, 15)
    check(tuple(events), (7, 15))
    check((events[7]["arrow"]["primitive_after"],
           events[15]["arrow"]["primitive_before"],
           events[15]["arrow"]["primitive_after"]), (5, 433, 1))
    (link,) = trace["links"]
    mark = link["mark"]
    check(link["clocks"], (7, 15))
    check((link["gross"], link["net"], link["toll"]),
          (Fraction(433, 5), Fraction(1, 5), Fraction(433)))
    check((events[7]["return_start"], events[15]["return_start"]), (6, 14))
    cases = {
        (8, 14): "spanning",
        (7, 15): "links",
        (8, 15): "crossing",
        (7, 14): "outgoing",
        (10, 10): "spanning",
        (0, 6): None,
    }
    fields = ("links", "crossing", "outgoing", "spanning")
    for (start, stop), expected in cases.items():
        window = window_with_spanning(
            trace, start, stop, require_native_spanning=require_native_spanning,
        )
        for field in fields:
            check(window[field], (mark,) if field == expected else ())
        complete = expected == "links"
        check(window["complete_links"], int(complete))
        check((window["gross"], window["net"], window["toll"]),
              (link["gross"], link["net"], link["toll"]) if complete else (1, 1, 1))
    return "spanning" in conductance_window(trace, 8, 14)


def check_return_controls():
    _, events, target = paid_returns(195, 2)
    check((tuple(events), target), ((), 55))
    capped = return_step(195)
    check((capped["theta"], capped["target"]), (Fraction(32, 9), 55))
    for n in (1, 2, 17):
        _, events, target = paid_returns(17+1024*n, 3)
        check(tuple(events), (3,))
        event = events[3]
        replay = event["return"]
        check((replay["origin"], target, replay["theta"]),
              (5+288*n, 1+54*n, Fraction(16, 3)))
        check(3*replay["source_rank"]-16*replay["target_rank"], 6)
        check(tuple(share["anchor"] for share in event["shares"]), (0,))
    for seed, length, expected in (
        (4017, 3, (565, 53, 1, 4, 47)),
        (2009, 3, (1507, 53, 2, 6, 377)),
        (32969, 4, (24727, 163, 3, 9, 3091)),
        (2301098476272925033, 5, (1725823857204693775, 485, 4, 54,
                                  107863991075293361)),
    ):
        _, events, target = paid_returns(seed, length)
        check(tuple(events), (length,))
        event = events[length]
        replay = event["return"]
        check((replay["origin"], target, replay["h"], replay["g"],
               event["arrow"]["toll"]), expected)
        check(tuple(share["anchor"] for share in event["shares"]), (0,))
    for seed, length in ((27, 41), (871, 65)):
        _, events, target = paid_returns(seed, length)
        check((tuple(events), target), ((), 1))


def check_unbounded_refill_family():
    primitive = 227
    for depth in (3, 67):
        n = 3**(depth-3)*primitive
        trace, events, target = paid_returns(17+1024*n, 5)
        check(tuple(events), (3, 5))
        first, second = events.values()
        check((first["arrow"]["target"], first["arrow"]["primitive_after"],
               first["form"]["new_h"], first["paid_extra"]),
              (1+2*3**depth*primitive, primitive, depth, 1))
        check((second["return_start"], second["return"]["h"],
               second["form"]["letter"], second["form"]["old_h"],
               second["form"]["new_h"]), (3, 2, 7, 1, 3))
        check(target, (7+9*3**depth*primitive)//128)
        (link,) = trace["links"]
        check(link["clocks"], (3, 5))
        check(link["gross"], Fraction(1+3**depth*primitive, 2*primitive))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-native-spanning", action="store_true")
    args = parser.parse_args()
    native = check_link_cuts(args.require_native_spanning)
    check_return_controls()
    check_unbounded_refill_family()
    print("Paid return and interval controls passed.")
    print(f"Native conductance window reports spanning links: {native}")


if __name__ == "__main__":
    main()
