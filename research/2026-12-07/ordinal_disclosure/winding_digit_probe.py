"""Check actual emitted winding digits, reverse carries and neutral-run controls."""
from fractions import Fraction
import json

from packet_decoder_probe import RANGES, lifted, model_numerators, read_streams


def winding(left, right):
    delta = lifted(left, right)-right+16*left
    assert delta % 256 == 0
    return delta//256


def run():
    clocks = [i for a,b in RANGES for i in range(a,b)]
    source = model_numerators(clocks)
    precision = max(clocks)+16
    (digits, _), _ = read_streams(precision)
    pi_floor = 3*16**precision+int(digits, 16)
    carry, wind = {}, {}
    resets = reads = restored = 0
    for n in clocks:
        # Independent exact interval test for the unknown carry, outside the decoder.
        denom = 16**(precision+1-n)
        assert pi_floor//denom == (pi_floor+1)//denom
        carry[n] = pi_floor//denom - source[n]//256
        assert carry[n] in (0,1)
    for begin, stop in RANGES:
        for n in range(begin, stop-1):
            k = winding(source[n] % 256, source[n+1] % 256)
            wind[n] = k
            d = int(digits[n-1],16)
            assert d == k-16*carry[n]+carry[n+1]
            assert (k+carry[n+1])//16 == carry[n]
            reads += 1
            resets += (k != 15)
        for n in range(begin,stop-2):
            j = n+1
            while j < stop-1 and wind[j] == 15:
                j += 1
            if j < stop-1:
                next_bit = wind[j]//16
                assert next_bit == carry[n+1]
                assert (wind[n]+next_bit) % 16 == int(digits[n-1],16)
                restored += 1
    # For an all-F run the same winding stream admits two backward digit histories.
    for terminal, digit in [(0,15),(1,0)]:
        c = terminal
        for _ in range(12):
            assert (15+c) % 16 == digit
            c = (15+c)//16
            assert c == terminal
    assert winding(232,232) == 15  # y=0 with the fixed offset 3/32
    return dict(actual_one_step_identities=reads, immediate_carry_resets=resets,
                earlier_digits_restored_at_observable_stops=restored,
                real_digits_consulted_by_decoder=0, neutral_hostile_histories=2)


if __name__ == "__main__":
    print(json.dumps(run(),indent=2))
