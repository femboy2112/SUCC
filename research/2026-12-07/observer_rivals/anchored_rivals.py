"""Finite packet fibers, uniform winding words and a sparse observer-relative rival."""
from collections import Counter, defaultdict
from fractions import Fraction
from math import ceil, comb, floor, gcd, lcm, prod
from pathlib import Path
import json
import sys

roots = [Path.cwd(), *Path(__file__).resolve().parents]
repo = next(p for p in roots if (p / "provenance/IMPORT_MANIFEST.json").exists())
notes = repo / "research/2026-12-07"
sys.path.insert(0, str(notes / "ordinal_disclosure"))
from packet_decoder_probe import model_numerators, read_streams
from critical_packet_probe import compiled, grade


def state(n):
    return compiled(n, grade(n))


def byte_fiber(first, length):
    """Unwrap the transcript containing comparison seed zero."""
    lower, upper = Fraction(-1), Fraction(1)
    for i in range(length):
        full = state(first+i)
        byte_floor = floor(256*full)
        left = (Fraction(byte_floor,256)-full) / (16**i)
        right = left + Fraction(1, 256*16**i)
        lower, upper = max(left,lower), min(right,upper)
        assert lower <= 0 < upper and upper-lower <= Fraction(1,256*16**i)
    for point in (lower, (lower+upper)/2):
        assert all(floor(256*(state(first+i)+16**i*point))%256 ==
                   floor(256*state(first+i))%256 for i in range(length))
    assert any(floor(256*(state(first+i)+16**i*upper))%256 !=
               floor(256*state(first+i))%256 for i in range(length))
    return lower,upper


def word_partition(first, length, frozen_power=False):
    """Common integer grid containing all real preimages of moving seams."""
    v = [state(first+i+1) for i in range(length)]
    powers = [16 if frozen_power else 16**(i+1) for i in range(length)]
    mesh = lcm(*(power*x.denominator for x,power in zip(v,powers)))
    cuts = {0,mesh}
    for x,power in zip(v,powers):
        den,frac = x.denominator,x.numerator % x.denominator
        step = mesh//(den*power)
        cuts.update((j*den-frac)*step for j in range(1,power+1))
    bounds = sorted(cuts)
    cells, mass = [], Counter()
    offsets = [int(x*mesh) for x in v]
    for left,right in zip(bounds,bounds[1:]):
        word = tuple(((x+t*left)//mesh)%16 for x,t in zip(offsets,powers))
        mass[word] += right-left
        cells.append((Fraction(left,mesh),Fraction(right,mesh),word))
    return cells,mass,mesh


def primitive(x, a, b):
    """Integral from 0 to x of the periodic indicator [a,b)."""
    k = floor(x)
    return k*(b-a)+min(max(x-k-a,0),b-a)


def conditional_word_law(first, horizon, delay, length):
    low, high = byte_fiber(first,horizon)
    low, high = low*16**delay,high*16**delay
    turns = high-low
    cells,mass,total = word_partition(first+delay,length)
    assert len(mass)==16**length and set(mass.values())=={total//16**length}
    weighted, shells = Counter(),Counter()
    for left,right,word in cells:
        weighted[word] += primitive(high,left,right)-primitive(low,left,right)
        shells[sum(d!=15 for d in word)] += right-left
    assert sum(weighted.values()) == turns
    for r in range(length+1):
        assert shells[r] == Fraction(comb(length,r)*15**r,16**length)
    minratio=min(weighted.values())*16**length/turns
    maxratio=max(weighted.values())*16**length/turns
    assert floor(turns)/turns <= minratio <= maxratio <= ceil(turns)/turns
    assert floor(turns)>=1 and all(x>0 for x in weighted.values())
    return dict(first=first,horizon=horizon,delay=delay,length=length,
                words=len(mass),complete_turns=floor(turns),
                min_ratio_millionths=floor(minratio*10**6),
                max_ratio_millionths=ceil(maxratio*10**6))


def sparse_check():
    """Use the authenticated reference only to place and validate the hostile seed."""
    horizon,last,precision=5,94,148
    lo,hi=byte_fiber(1,horizon)
    (digits,_),_=read_streams(precision)
    pi_lo=Fraction(int(digits,16),16**precision)
    pi_hi=pi_lo+Fraction(1,16**precision)
    k=0
    while True:
        denominator=16**k
        prefix=ceil((pi_hi+lo)*denominator)
        if Fraction(prefix+1,denominator)<pi_lo+hi:
            break
        k+=1
    assert 0<=prefix<16**k and prefix!=floor(pi_lo*16**k)
    beta_lo=Fraction(prefix,16**k)
    j=1
    positions=[]
    while k+2**j <= precision:
        pos=k+2**j
        positions.append(pos)
        beta_lo+=Fraction(1,16**pos)
        j+=1
    beta_hi=beta_lo+Fraction(1,16**precision)
    assert lo <= beta_lo-pi_hi < beta_hi-pi_lo < hi
    source=model_numerators(list(range(1,last+2)))
    resets=[]
    for n in range(16,last+1):
        scale=16**n
        raw=floor(Fraction(source[n+1],256)+scale*(beta_lo-pi_hi))
        upper=Fraction(source[n+1]+1,256)+scale*(beta_hi-pi_lo)
        assert raw+1 >= upper
        w=raw%16
        assert w == (0 if n in positions else 15)
        if w!=15:
            resets.append(n)
    return dict(retained_genuine_bytes=horizon,interior_prefix_hex=format(prefix,'x').zfill(k),
                checked_window=[16,last],exact_rival_resets=resets)


def inverse_pieces(first, word):
    # On [a,b), the input to the next reverse branch is (code+u)/power.
    pieces, power = [(Fraction(0),Fraction(1),0)], 1
    for i in reversed(range(len(word))):
        v=state(first+i+1)
        new=[]
        for a,b,code in pieces:
            cut=power*(1-(v%1))-code
            cell=[a,cut,b] if a<cut<b else [a,b]
            for left,right in zip(cell,cell[1:]):
                digit=(word[i]-floor(v+(code+left)/power))%16
                new.append((left,right,code+digit*power))
        pieces,power=new,power*16
    assert len(pieces)<=len(word)+1
    return [((code+a)/power,(code+b)/power) for a,b,code in pieces]


def rational_rival(first, word):
    lo,hi=byte_fiber(1,5)
    precision={2:12,5:4,37:2,43:1,73:2}
    M=prod(p**k for p,k in precision.items())
    scale=16**(first-1)
    turn=ceil(scale*lo)
    assert lo*scale<=turn<turn+1<=hi*scale
    regions=inverse_pieces(first,word)
    a,b=max(regions,key=lambda ab:ab[1]-ab[0])
    a,b=(turn+a)/scale,(turn+b)/scale
    assert b-a >= Fraction(1,(len(word)+1)*16**(first+len(word)-1))
    q=M*ceil(5/(b-a))+1
    grid_index=ceil(a*q/M)+1
    if not grid_index:
        grid_index+=1
    seed=Fraction(M*grid_index,q)
    assert a<seed<b and seed and gcd(seed.denominator,M)==1
    assert all(floor(256*(state(n)+16**(n-1)*seed))%256==
               floor(256*state(n))%256 for n in range(1,6))
    actual=[floor(state(first+i+1)+16**(first+i)*seed)%16 for i in range(len(word))]
    assert actual==word
    for n in range(1,129):
        diff=16**(n-1)*seed
        assert all(diff.numerator%(p**k)==0 and diff.denominator%p for p,k in precision.items())
    return dict(first=first,word_length=len(word),resets=sum(w!=15 for w in word),
                retained_bytes=5,certified_congruences=128*len(precision),
                inverse_pieces=len(regions),seed_height_bits=max(abs(seed.numerator),seed.denominator).bit_length())


def run():
    cells,mass,mesh=word_partition(14,3)
    assert len(mass)==4096 and all(x*4096==mesh for x in mass.values())
    # A terminal phase slice for each native three-digit cylinder.
    native_pieces=defaultdict(list)
    for left,right,word in cells:
        for prefix in range(floor(4096*left),ceil(4096*right)):
            a,b=max(4096*left-prefix,0),min(4096*right-prefix,1)
            if a<b:
                native_pieces[word].append((a,b))
    assert len(native_pieces)==4096
    for pieces in native_pieces.values():
        pieces.sort()
        assert pieces[0][0]==0 and pieces[-1][1]==1
        assert all(x[1]==y[0] for x,y in zip(pieces,pieces[1:]))
        assert len(pieces)<=4 and max(b-a for a,b in pieces)>=Fraction(1,4)
    _,wrong,_=word_partition(14,3,True)
    assert len(wrong)<4096
    return dict(exact_three_digit_words=len(mass),exact_cells=len(cells),
                max_inverse_pieces=max(map(len,native_pieces.values())),
                frozen_clock_word_support=len(wrong),
                conditional=[conditional_word_law(1,2,4,2),conditional_word_law(1,3,5,2),conditional_word_law(23,3,5,2)],
                sparse=sparse_check(),
                rational=[rational_rival(11,[15]*24),
                          rational_rival(34,[0,15,7,12,3,5,9]*3)])


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
