"""Check forward real decoding and backward native low-bit decoding."""
from fractions import Fraction
from itertools import product
import json


def weights(k):
    return Fraction(3, 8*k+1), Fraction(1, 8*k+4)


def residue(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def replay(program):
    raw = real = Fraction(0)
    for k,(u,v) in enumerate(program):
        a,b = weights(k)
        delta = a*u-b*v
        raw = 16*raw+4*delta
        real += delta / 16**k
    return real,raw


def backward(raw, last, length):
    bits = 4*length-1
    value = residue(raw, 2**bits)
    recovered = []
    for k in range(last,last-length,-1):
        mod = 2**bits
        a,b = weights(k)
        v = value % 2
        remainder = (value+residue(4*b*v,mod)) % mod
        u = (remainder//4) % 2
        recovered.append((u,v))
        if bits>3:
            value = (remainder-residue(4*a*u,mod)) % mod // 16
            bits -= 4
    return tuple(reversed(recovered))


def forward(y, length):
    digits = tuple(product(range(2),repeat=2))
    output = []
    for k in range(length):
        a,b = weights(k)
        # After removing this tap the actual local tail is in (−b/15,3b/15).
        matches = [(u,v) for u,v in digits if -b/15 <= y-a*u+b*v <= 3*b/15]
        assert len(matches)==1
        u,v = matches[0]
        output.append((u,v))
        y = 16*(y-a*u+b*v)
    return tuple(output)


def run():
    programs = list(product(product(range(2),repeat=2),repeat=5))
    circle, real_codes, count = {}, set(), 0
    for program in programs:
        x,r = replay(program)
        assert forward(x,len(program))==program
        for length in range(1,len(program)+1):
            assert backward(r,len(program)-1,length)==program[-length:]
            count+=1
        real_codes.add(x)
        circle.setdefault(x%1,[]).append(program)
    assert len(real_codes)==len(programs)
    for a,b in circle.values():
        assert a[1:]==b[1:] and a[0][0]!=b[0][0] and a[0][1]==b[0][1]
    for length in range(1,25):
        _,r=replay(((1,0),)+((0,0),)*(length-1))
        assert residue(r,2**(4*length-2))==0
        assert residue(r,2**(4*length-1))!=0
    return dict(five_clock_schedules=len(real_codes),fractional_classes=len(circle),
                decoded_native_windows=count,one_bit_short_collisions=24)


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
