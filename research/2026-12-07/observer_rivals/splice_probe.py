"""Prescribe a word of authentic rational packet windings under a changed seed."""
from fractions import Fraction
from functools import cache
from itertools import product
from math import ceil, floor, gcd
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ordinal_carrier"))
from critical_packet_probe import compiled, grade


@cache
def packet(n):
    return compiled(n, grade(n))


def run(anchor, history, length, modulus):
    end = anchor + history
    lo, hi = Fraction(-1), Fraction(1)
    for n in range(anchor, end):
        y = packet(n)
        power = 16**(n-anchor)
        b = floor(256*y)
        lo = max(lo, (Fraction(b,256)-y)/power)
        hi = min(hi, (Fraction(b+1,256)-y)/power)
    assert lo <= 0 < hi
    gap = history
    while 16**gap*(hi-lo) < modulus:
        gap += 1

    def shifts(word, wait):
        end = anchor + wait + len(word)
        residue, step = 0, 1
        for i, digit in enumerate(reversed(word)):
            carry = floor(packet(end-i)+Fraction(residue,step))
            residue += ((digit-carry) % 16)*step
            step *= 16
        extra = ((-residue*pow(step,-1,modulus)) % modulus) if modulus>1 else 0
        scale = 16**(wait+len(word))
        first, stride = residue+step*extra, step*modulus
        low = ceil((scale*lo-first)/stride)
        high = ceil((scale*hi-first)/stride)
        return [Fraction(first+j*stride,scale) for j in range(low, high)]

    def readings(delta, n, kind):
        y = packet(n)+16**(n-anchor)*delta
        return floor(256*y)%256 if kind=="byte" else floor(y)%16

    # Keep the whole small alphabet product to catch a nonbijective or reversed lift.
    words = list(product(range(16), repeat=length))
    counts, short, wrong, finite = [], 0, 0, 0
    for word in words:
        for d in shifts(word,gap):
            assert lo<=d<hi and d.numerator % modulus==0
            assert all(readings(d,n,"byte")==readings(0,n,"byte") for n in range(anchor,end))
            terminal=anchor+gap+length
            observed=tuple(readings(d,n,"w") for n in range(anchor+gap+1,terminal+1))
            assert observed==word and (d*16**(terminal-anchor)).denominator==1
            assert all(readings(d,n,"byte")==readings(0,n,"byte") for n in range(terminal,terminal+3))
            wrong+=int(observed!=word[::-1])
        counts.append(len(shifts(word,gap)))
        short+=int(not shifts(word,gap-1))
    assert min(counts)>=1 and max(counts)-min(counts)<=1 and wrong>0
    # A noninteger 2-integral shift mimics a dyadic splice for a finite agreed future.
    for word in (words[0],words[len(words)//3],words[-1]):
        d=shifts(word,gap)[0]
        last=anchor+gap+length+4
        hi2=hi
        for n in range(anchor,last+1):
            power=16**(n-anchor)
            y=packet(n)+power*d
            hi2=min(hi2,d+(Fraction(floor(256*y)+1,256)-y)/power)
        unit=2**7*modulus
        q=ceil(Fraction(3*unit,hi2-d))
        while gcd(q,2*modulus)!=1:
            q+=1
        j=floor(q*d/unit)+1
        mimic=Fraction(unit*j,q)
        if mimic.denominator==1:
            mimic=Fraction(unit*(j+1),q)
        assert d<mimic<hi2 and mimic.denominator>1 and mimic.denominator%2==1
        assert mimic.numerator%(2**7*modulus)==0
        for n in range(anchor,last+1):
            assert readings(mimic,n,"byte")==readings(d,n,"byte")
            assert readings(mimic,n,"w")==readings(d,n,"w")
        finite+=1
    return dict(anchor=anchor, retained_bytes=history, word_length=length, odd_modulus=modulus,
                required_gap=gap, all_words=len(words), seed_count_range=[min(counts),max(counts)],
                missing_words_one_clock_earlier=short, reversed_word_mutations=wrong,
                nonmerging_dyadic_integral_mimics=finite)


if __name__=="__main__":
    rows=[run(19,3,2,1),run(57,4,2,43),run(71,2,2,37*73)]
    assert any(row["missing_words_one_clock_earlier"]>0 for row in rows)
    print(json.dumps(rows,indent=2))
