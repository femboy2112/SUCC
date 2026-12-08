"""Exact real phases and the hidden 0/F orientation of the fifteen-cell trace."""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import sys

repo = next(p for p in (Path.cwd(), *Path(__file__).resolve().parents)
            if (p/"observational_succ"/"duck_bbp.py").is_file())
sys.path.insert(0, str(repo/"research/2026-12-07/inferential_dichotomies"))
from marked_holdout import read_streams


def labels_and_digits(y, length):
    labels, digits = [], []
    for _ in range(length+1):
        scaled = 15*y
        j = scaled.numerator//scaled.denominator
        dpart = 16*(scaled-j)
        digits.append(dpart.numerator//dpart.denominator)
        labels.append(j)
        y = (16*y)%1
    return labels, digits[:-1]


def finite_lift(j, digits):
    num = 0
    for digit in digits:
        num = 16*num+digit
    return (j+Fraction(num,16**len(digits)))/15


def source():
    length = 512
    precision = length+35
    (hexadecimal,_),_ = read_streams(precision)
    den = 16**precision
    lo = Fraction(int(hexadecimal,16),den)
    hi = lo+Fraction(1,den)
    assert 16**length*(hi-lo)<Fraction(1,240)  # At most one local digit boundary.
    j,d = labels_and_digits(lo,length)
    assert (j,d)==labels_and_digits(hi,length)
    v = [(b-a)%15 for a,b in zip(j,j[1:])]
    assert v==[digit%15 for digit in d]
    stays = [i for i,x in enumerate(v) if x==0]
    rows = []
    for prefix in (0,27,127,283):
        changed = d[:prefix]+v[prefix:]
        test = finite_lift(j[0],changed)
        assert labels_and_digits(test,length)==(j,changed)
        delta = sum(16**(length-1-i) for i in range(prefix,length) if d[i]==15)
        assert finite_lift(j[0],d)-test == Fraction(delta,16**length)
        removed = sum(a!=b for a,b in zip(d,changed))
        assert removed and 15 not in changed[prefix:]
        rows.append(dict(genuine_digits_retained=prefix,correct_common_cell_labels=len(j),
                         changed_hidden_digits=removed))
    return dict(first_clock=1,source_digits=length,stays=len(stays),
                hidden_zero=sum(d[i]==0 for i in stays),
                hidden_F=sum(d[i]==15 for i in stays),after_prefix=rows)


def controls():
    # Both s cycles are two-digit repetitions; the J walk advances by one per two ticks.
    left = (2+Fraction(1,255))/15
    right = (2+Fraction(241,255))/15
    jl,dl = labels_and_digits(left,30)
    jr,dr = labels_and_digits(right,30)
    assert left!=right and jl==jr and dl!=dr
    assert (16**30*left)%1==left and (16**30*right)%1==right
    # Every prefix on a known visible word is attained. Check all orientations.
    v = [0,2,0,0,1,0,13,0,0]
    j = [8]
    for x in v:
        j.append((j[-1]+x)%15)
    names = []
    count = 0
    for orientation in product((0,15),repeat=v.count(0)):
        marks = iter(orientation)
        d = [x if x else next(marks) for x in v]
        assert labels_and_digits(finite_lift(j[0],d),len(v))==(j,d)
        names.append((d,finite_lift(j[0],d)))
        count+=1
    separated = 0
    for li,(d,x) in enumerate(names):
        for alt,z in names[li+1:]:
            first = next(i+1 for i,(a,b) in enumerate(zip(d,alt)) if a!=b)
            assert abs(x-z)>=Fraction(14,15*16**first)
            separated += 1
    # All F forever would give s=1 and change the initial cell immediately.
    assert labels_and_digits(Fraction(8+1,15),1)[0][0]==9
    assert labels_and_digits(finite_lift(8,[15]*30),30)[0]==[8]*31
    # For IID uniform digits, direct enumeration reproduces every projected class size.
    projected = {}
    for d in product(range(16),repeat=3):
        v3 = tuple(x%15 for x in d)
        projected[v3] = projected.get(v3,0)+1
    assert len(projected)==15**3 and all(m==2**v3.count(0) for v3,m in projected.items())
    return dict(joint_period_of_infinite_rivals=30,
                distinct_private_digits_in_one_period=sum(a!=b for a,b in zip(dl,dr)),
                all_orientations_checked=count,separated_pairs_checked=separated,endpoint_control=True,
                reduced_three_digit_words=len(projected))


if __name__=="__main__":
    print(json.dumps(dict(genuine=source(),controls=controls()),indent=2))
