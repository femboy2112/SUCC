"""The exact raw integer BBP tape and the 17-state support-minus-one model."""
import json
from collections import Counter
from fractions import Fraction as F
from itertools import pairwise
from math import gcd


def kick(n):
    return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)


def raw_tape(last):
    # Work modulo the real period 17 while retaining exact fractional parts.
    state=F(0)
    labels=[0]
    digits=[]
    for n in range(1,last+1):
        x=state%1
        next_state=(16*state+kick(n))%17
        digit=(16*x+kick(n)).__floor__()
        label=next_state.__floor__()
        assert digit==(labels[-1]+label)%17
        labels.append(label)
        digits.append(digit)
        state=next_state
    return labels,digits


def graph_orbit():
    # Directed Euler tour through all 272 allowed edges.
    adj={a:[b for b in range(17) if (a+b)%17!=16] for a in range(17)}
    stack=[0]
    trail=[]
    while stack:
        v=stack[-1]
        if adj[v]:
            stack.append(adj[v].pop())
        else:
            trail.append(stack.pop())
    trail.reverse()
    assert trail[0]==trail[-1] and len(trail)==273
    edges=Counter(pairwise(trail))
    assert len(edges)==272 and set(edges.values())=={1}
    block=[(a+b)%17 for a,b in pairwise(trail)]
    value=0
    for d in block:
        value=16*value+d
    phase=F(value,16**len(block)-1)
    coordinate=trail[0]+phase
    for a in trail[:-1]:
        assert coordinate.__floor__()==a
        coordinate=16*coordinate%17
    assert coordinate==trail[0]+phase
    return {"period":len(block),"distinct_edges":len(edges),
            "positive_length_three_words":len(set(zip(trail[:-1],trail[1:],trail[2:]+trail[1:2]))),
            "allowed_length_three_words":17*16**2}


def engineered_overflow(B):
    # A rational change of initial seed can set the exact phase at B to x.
    # Certify the first finite gap using T_B <= 1/(64 B²).
    x=1-kick(B+1)/32
    L=0
    while 2*16**(L+1)<=64*B**2:
        L+=1
    values=[]
    for i in range(L+1):
        v=16*x+kick(B+i+1)
        values.append(v.__floor__())
        x=v%1
    assert values[0]==16 and 16 not in values[1:]
    return {"B":B,"following_exclusion_ticks":L,"raw_digits":values}



def closed_path_test():
    tests=0
    for H in (1,3,5,9,15,17,21,37,43,73):
        power=[[int(a==b) for b in range(H)] for a in range(H)]
        for h in range(1,10):
            nxt=[[0]*H for _ in range(H)]
            for i,row in enumerate(power):
                for a,count in enumerate(row):
                    if count:
                        for j in range(16):
                            nxt[i][(16*a+j)%H]+=count
            power=nxt
            trace=sum(power[a][a] for a in range(H))
            assert trace==16**h-1+gcd(H,16**h-1)
            tests+=1
    return tests

def main():
    labels,digits=raw_tape(1200)
    blocks=[]
    for B in (64,127,257,599):
        counts=Counter(zip(labels[B:2*B],labels[B+1:2*B+1]))
        overflow=sum(c for (a,b),c in counts.items() if (a+b)%17==16)
        assert overflow==sum(d==16 for d in digits[B:2*B])
        blocks.append({"B":B,"distinct_raw_edges":len(counts),"forbidden":overflow})
    print(json.dumps({"closed_path_trace_checks":closed_path_test(),"source_shells":blocks,"engineered":[engineered_overflow(B) for B in (64,257,599)],
                      "periodic_control":graph_orbit()},indent=2))

if __name__=="__main__":
    main()
