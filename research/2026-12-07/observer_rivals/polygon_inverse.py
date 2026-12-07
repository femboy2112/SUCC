"""Enclose finite polygon inversions and cancel an exact negative-index alias."""
from fractions import Fraction
from functools import cache
import json
from pathlib import Path
import sys

from mpmath import iv

repo = next(p for p in (Path.cwd(), *Path(__file__).resolve().parents)
            if (p / "observational_succ" / "duck_bbp.py").is_file())
sys.path.insert(0, str(repo / "research/2026-12-07/ordinal_disclosure"))
from packet_decoder_probe import model_numerators, read_streams
from winding_digit_probe import winding

iv.dps = 40


def number(x):
    q = Fraction(x)
    return iv.mpf(q.numerator)/q.denominator


def character(x):
    return iv.exp(iv.mpc(0, 2*iv.pi*x))


def aliases(M):
    return [k for k in range(-M,M+1) if k!=1 and k%15==1]


def exact_alias_control():
    # Imaginary part for density 1+(1/2)sin(2*pi*14*x).
    def raw(h):
        return {14:Fraction(1,4),-14:Fraction(-1,4)}.get(h,0)
    def normalized(h):
        return sum(Fraction(raw(q),(q//h)**2) for q in (-14,14)
                   if q%h==0 and (q//h)%15==1)
    score = normalized(1)
    assert score==Fraction(-1,784) and raw(1)==0
    corrected = score - sum(Fraction(normalized(k),k**2) for k in aliases(16))
    assert corrected==0
    return dict(true_moment_at_one="0",uncorrected_imaginary_over_a=str(score),
                corrected_after_one_subtraction=str(corrected))


def run():
    # Fresh clocks for this inverse. Reference digits are kept outside the decoder.
    first, stop, u = 147,171,4
    Mmax, Rmax, hmax = 60,3,43
    needed = hmax*Mmax**(Rmax-1)*16**u
    max_depth = 0
    while 16**max_depth < needed:
        max_depth += 1
    clocks = list(range(first,stop+max_depth))
    source = model_numerators(clocks)
    wind = [winding(source[n]%256,source[n+1]%256)-15 for n in clocks[:-1]]
    length = stop-first
    vertices = [character(number(Fraction(j,15))) for j in range(15)]
    a = (15*iv.sin(iv.pi/15)/iv.pi)**2
    rho = 1/a-1
    lip = 30*iv.sin(iv.pi/15)
    assert rho.b < number(Fraction(15,1000)).a

    @cache
    def observed(h):
        depth = 0
        while 16**depth < abs(h)*16**u:
            depth += 1
        assert depth<=max_depth
        den = 16**depth
        weights = [0]*15
        for n in range(length):
            signed = 0
            for k in wind[n:n+depth]:
                signed = 16*signed+k
            edge, right = divmod(15*((h*signed)%den),den)
            weights[edge] += den-right
            weights[(edge+1)%15] += right
        assert sum(weights)==length*den
        return sum(v*number(Fraction(w,length*den)) for v,w in zip(vertices, weights))

    precision = max(clocks)+44
    (digits,_),_ = read_streams(precision)
    pi_floor = 3*16**precision + int(digits,16)
    @cache
    def true(h):
        total = iv.mpc(0)
        for n in range(first,stop):
            den = 16**(precision+1-n)
            base = h*pi_floor % den
            lo,hi = sorted((base,base+h))
            interval = iv.mpf([lo,hi])/den
            total += character(interval)
        return total/length

    rows = []
    for M in (16,60):
        ks = aliases(M)
        mass = sum(Fraction(1,k*k) for k in ks)
        @cache
        def inverted(h,R):
            val = observed(h)/a
            if R>1:
                val -= sum(inverted(h*k,R-1)/k**2 for k in ks)
            return val
        for R in (1,2,3):
            error = (number(mass)**R
                     + number(sum(mass**r for r in range(R)))*
                     (rho-number(mass)+lip/16**u/a))
            for h in (1,37,43):
                observed_error = abs(inverted(h,R)-true(h))
                assert observed_error.b < error.a
                rows.append(dict(h=h,alias_cutoff=M,inverse_terms=R,
                                 # Conservative display rounded UP in millionths.
                                 error_upper_millionths=1+int(float(observed_error.b)*10**6),
                                 certificate_millionths=1+int(float(error.b)*10**6)))
        inverted.cache_clear()
    # W(16h) is a shifted clock on the authentic orbit. On a smooth
    # finite-law control at frequencies ±16, the subtraction is exact.
    # Use real parts in this cosine control, and normalize by a.
    def smooth_score(h):
        return sum((Fraction(1,4*(q//h)**2) for q in (-16,16)
                    if q%h==0 and (q//h)%15==1), Fraction())
    assert smooth_score(1)==Fraction(1,1024)
    assert 256*smooth_score(1)-smooth_score(16)==0
    assert (255/(256*a)-1).b < number(Fraction(11,1000)).a
    return dict(first_clock=first,last_clock=stop-1,extra_hex_precision=u,
                distinct_observed_frequencies=observed.cache_info().currsize,
                true_digits_consulted_by_interpolator=0,calibrations=rows,
                negative_alias=exact_alias_control(),
                forward_alias_over_a=str(smooth_score(1)),forward_alias_after_filter="0")


if __name__ == "__main__":
    print(json.dumps(run(),indent=2))
