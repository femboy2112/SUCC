"""Offline Bitcoin-inspired *source receipt* model, not Bitcoin consensus/security.

Exact source checks use two different rational formulas. Hashes commit to
canonical records; neither PoW nor a Merkle opening verifies arithmetic.
No network, coins, keys, live mining, or assumed random hash distribution.
"""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from math import floor
from struct import pack, unpack, error as StructError
import json

BASE = 16
SOURCE = "BBP:literal-four-poles:U0=0:pi/16:spine@08c107e1"
SOURCE_BLOB = "34cb7b64f6975e05586ec220a4655961a8e7b636"
BITS = 0x207fffff  # deliberately trivial synthetic work, not mainnet
VERSION = 0x43554343
ZERO = bytes(32)


def pole(j):
    if type(j) is not int or j < 1:
        raise ValueError("positive chronological tick")
    s = 8*j-7
    return Q(4,s)-Q(2,s+3)-Q(1,s+4)-Q(1,s+5)


def positive_pole(j):
    if type(j) is not int or j < 1:
        raise ValueError("positive chronological tick")
    s = 8*j-7
    return Q(6,s*(s+3))+Q(4,s*(s+4))+Q(5,s*(s+5))


def lifted(n):
    u = Q()
    for j in range(1,n+1):
        u = 16*u+pole(j)
    return u


def fp(x):
    return [str(x.numerator),str(x.denominator)]


def admissible(n,width,J):
    if any(type(v) is not int for v in (n,width,J)) or n < 0 or width < 1 or J < n:
        raise ValueError("invalid address")


def record(n,width,depth=0):
    """Produce a certified word or increase the common finite tail horizon.
    At every step the remaining tail is positive and geometrically bounded.
    """
    admissible(n,width,n+depth)
    u = lifted(n)
    J = n+depth
    t = sum((pole(j)/16**(j-n) for j in range(n+1,J+1)),Q())
    while True:
        R = pole(J+1)/15/16**(J-n)
        lo,hi = u+t,u+t+R
        a,b = floor(16**width*lo),floor(16**width*hi)
        if a == b:
            return {"source":SOURCE,"source_blob":SOURCE_BLOB,"n":n,"width":width,"J":J,
                    "U":fp(u),"deck":str(floor(u)),"tail":fp(t),"omitted_upper":fp(R),
                    "completed_floor":str(a),"word":a%16**width}
        J += 1
        t += pole(J)/16**(J-n)


def verify_record(r):
    """Independent direct positive split and scaled sum, no producer call.
    Requires exact raw U, deck and tail witness, not only matching word.
    """
    try:
        n,w,J = r["n"],r["width"],r["J"]
        admissible(n,w,J)
        # All integer lane and phase distinctions remain reconstructible
        # from the literal source, marks and these unreduced witnesses.
        u = sum((16**(n-j)*positive_pole(j) for j in range(1,n+1)),Q())
        c = sum((positive_pole(j)*(16**(n-j) if j<=n else Q(1,16**(j-n)))
                 for j in range(1,J+1)),Q())
        R = positive_pole(J+1)/15/16**(J-n)
        a,b = floor(16**w*c),floor(16**w*(c+R))
        expect={"source":SOURCE,"source_blob":SOURCE_BLOB,"n":n,"width":w,"J":J,
                "U":fp(u),"deck":str(floor(u)),"tail":fp(c-u),"omitted_upper":fp(R),
                "completed_floor":str(a),"word":a%16**w}
        return a==b and canonical(r)==canonical(expect)
    except (ArithmeticError,KeyError,ValueError,TypeError,OverflowError):
        return False


def canonical(x):
    return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=True,
                      allow_nan=False).encode("ascii")


def h256(x):
    return sha256(sha256(x).digest()).digest()


def merkle_leaves(rows):
    return [h256(b"SUCC/AGREE/LEAF/v1\x00"+pack("<QQ",len(rows),i)+canonical(r))
            for i,r in enumerate(rows)]


def parent(a,b):
    return h256(b"SUCC/AGREE/NODE/v1\x00"+a+b)


def root(rows):
    level=merkle_leaves(rows)
    if not level:
        raise ValueError("empty commitment")
    while len(level)>1:
        if len(level)%2: level.append(level[-1])
        level=[parent(a,b) for a,b in zip(level[::2],level[1::2])]
    return level[0]


def opening(rows,i):
    if not 0<=i<len(rows):
        raise ValueError("index")
    level=merkle_leaves(rows)
    siblings=[]
    while len(level)>1:
        if len(level)%2: level.append(level[-1])
        siblings.append(level[i^1].hex())
        level=[parent(a,b) for a,b in zip(level[::2],level[1::2])]
        i//=2
    return siblings


def verify_opening(row,i,count,siblings,expected):
    try:
        if type(count) is not int or type(i) is not int or not 0<=i<count:
            return False
        d=h256(b"SUCC/AGREE/LEAF/v1\x00"+pack("<QQ",count,i)+canonical(row))
        pos=0
        while count>1:
            s=bytes.fromhex(siblings[pos])
            if len(s)!=32 or (i==count-1 and count%2 and s!=d):return False
            d=parent(s,d) if i%2 else parent(d,s)
            i//=2
            count=(count+1)//2
            pos+=1
        return pos==len(siblings) and d==expected
    except (IndexError,TypeError,ValueError,OverflowError,StructError):
        return False


def compact(bits):
    """Decode positive nonoverflow compact target; fixture subset only."""
    if type(bits) is not int or not 0<=bits<2**32:raise ValueError("bits")
    e=bits>>24
    mant=bits&0x7fffff
    if bits&0x800000:raise ValueError("negative compact")
    target=mant<<(8*(e-3)) if e>=3 else mant>>(8*(3-e))
    if not 0<target<2**256:raise ValueError("target")
    return target


def chainwork(bits):
    return 2**256//(compact(bits)+1)


def header(version,prev,merkle,time,bits,nonce):
    if len(prev)!=32 or len(merkle)!=32:raise ValueError("digest size")
    return pack("<I32s32sIII",version,prev,merkle,time,bits,nonce)


def bitcoin_genesis():
    """Public known mainnet header control; no network state claimed."""
    merkle=bytes.fromhex("4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b")[::-1]
    raw=header(1,ZERO,merkle,1231006505,0x1d00ffff,2083236893)
    assert len(raw)==80 and int.from_bytes(h256(raw),"little")<=compact(0x1d00ffff)
    assert h256(raw)[::-1].hex()=="000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f"
    return raw.hex()


def make_block(rows,prev=ZERO,height=0):
    if not rows:raise ValueError("empty block")
    meta={"protocol":"source-receipt-v1","height":height,"source":SOURCE,
          "start":rows[0]["n"],"count":len(rows),"width":rows[0]["width"]}
    mr=root([meta,*rows])
    # Bounded trivial local nonce search only; no Bitcoin network mining.
    for nonce in range(4096):
        raw=header(VERSION,prev,mr,height,BITS,nonce)
        digest=h256(raw)
        if int.from_bytes(digest,"little")<=compact(BITS):
            return {"meta":meta,"rows":rows,"header":raw.hex(),"hash":digest.hex()}
    raise RuntimeError("local fixture search exhausted")


def check_commitment(block,prev,height):
    """Envelope/PoW validity only. Does not check source truth."""
    try:
        raw=bytes.fromhex(block["header"])
        v,p,mr,t,bits,nonce=unpack("<I32s32sIII",raw)
        digest=h256(raw)
        return (v==VERSION and p==prev and t==height and bits==BITS and
                mr==root([block["meta"],*block["rows"]]) and
                digest.hex()==block["hash"] and int.from_bytes(digest,"little")<=compact(bits))
    except (ValueError,KeyError,TypeError,OverflowError,StructError):
        return False


def verify_chain(blocks,start,width,semantic=True):
    prev=ZERO
    cursor=start
    if not blocks:return False
    for height,block in enumerate(blocks):
        if not check_commitment(block,prev,height):return False
        if semantic:
            rows=block["rows"]
            meta={"protocol":"source-receipt-v1","height":height,"source":SOURCE,
                  "start":cursor,"count":len(rows),"width":width}
            if not rows or canonical(meta)!=canonical(block["meta"]):return False
            for r in rows:
                if not isinstance(r,dict) or r.get("n")!=cursor or r.get("width")!=width or not verify_record(r):return False
                cursor+=1
        prev=bytes.fromhex(block["hash"])
    return True


def exact_digit_pair_energy(words,alphabet):
    """Finite indicator Gram deficiency from ordered-pair coincidences."""
    if type(alphabet) is not int or alphabet<1 or not words or any(type(w) is not int or not 0<=w<alphabet for w in words):
        raise ValueError("alphabet")
    counts=Counter(words)
    return sum((Q(c*c,len(words)**2) for c in counts.values()),Q())-Q(1,alphabet)


def budget(words,reports):
    """Finite maximum guessing success and unconditional rank lower bound."""
    if not words or len(words)!=len(reports):raise ValueError("joint sample")
    cells={}
    for w,r in zip(words,reports):
        cells.setdefault(r,Counter())[w]+=1
    guess=Q(sum(max(c.values()) for c in cells.values()),len(words))
    maxmass=Q(max(Counter(words).values()),len(words))
    return guess,min(Q(1),len(cells)*maxmass),len(cells)


def unpack_q(v):
    return Q(int(v[0]),int(v[1]))


def phase_interval(r):
    if not verify_record(r):raise ValueError("unverified source endpoint")
    return unpack_q(r["U"])+unpack_q(r["tail"]),unpack_q(r["omitted_upper"])


def B2(x):
    x=x%1
    return x*x-x+Q(1,6)


def kernel(x,m):
    if type(m) is not int or m<1:raise ValueError("fold order")
    return B2(x)-B2(m*x)/m**2


def pair_interval(lag_i,lag_j,m):
    """All-mode signed Green pair interval, exact arithmetic.
    Each lag is an ordered pair of original source endpoint receipts.
    """
    u,eu=phase_interval(lag_i[0]);v,ev=phase_interval(lag_i[1])
    x,ex=phase_interval(lag_j[0]);y,ey=phase_interval(lag_j[1])
    if lag_i[0]["n"]>=lag_i[1]["n"] or lag_j[0]["n"]>=lag_j[1]["n"]:
        raise ValueError("chronological lag")
    z=kernel((v-u)-(y-x),m)
    e=(1-Q(1,m))*(eu+ev+ex+ey)
    cap=(1-Q(1,m*m))/6
    return max(-cap,z-e), min(cap,z+e)


def chart_interval(lags,m):
    if not lags:raise ValueError("empty chart")
    boxes=[pair_interval(a,b,m) for a in lags for b in lags]
    return max(Q(),sum(a for a,b in boxes)/len(boxes)),sum(b for a,b in boxes)/len(boxes)


def debt(words,reports,alphabet):
    """Exact empirical square-debt Pythagoras, in the uniform word basis.

    Returns (marginal source defect, report-dependent variation, total).
    All omitted alphabet cells cancel analytically; no floating log estimate.
    """
    marginal=exact_digit_pair_energy(words,alphabet)
    if len(words)!=len(reports): raise ValueError("joint sample")
    cells={}
    for w,r in zip(words,reports):cells.setdefault(r,Counter())[w]+=1
    N=len(words)
    total=sum((Q(sum(c*c for c in row.values()),N*sum(row.values()))
               for row in cells.values()),Q())-Q(1,alphabet)
    # Independent sum-of-squared differences across actual support.
    counts=Counter(words)
    variation=sum((Q(sum(row.values()),N)*sum(
        (Q(row[w],sum(row.values()))-Q(c,N))**2 for w,c in counts.items())
        for row in cells.values()),Q())
    assert marginal>=0 and variation>=0 and total==marginal+variation
    return marginal,variation,total
