#!/usr/bin/env python3
"""Independent exact integer check of EJ-09's mod-3 stall budget."""
import json


def step(n):
    return (3*n+1)//2 if n%2 else n//2


def run():
    stalls=loops=skips=0
    certificates=coarse=0
    first=[]
    # Each initial point is on y=2; cap counts blocks, not T ticks.
    for n in range(5,15000,3):
        x=n
        c=l=o=0
        for _ in range(40):
            if x==2:
                break
            assert x>2 and x%3==2
            D=x-2
            if x%2:
                v=step(x);c+=1;stalls+=1
                assert v%3==2 and 2*(v-2)==3*D+3
                assert v-2<=2*D
            else:
                mid=step(x)
                assert mid%3==1
                v=step(mid);l+=1;loops+=1
                bonus=0 if mid%2 else 6
                skips+=int(not mid%2)
                o+=int(not mid%2)
                # If second step even then no odd multipliers, signed
                # discrepancy is -3 at the second tick, times 2.
                assert 4*(v-2)==(3 if mid%2 else 1)*D-bonus
                assert 4*(v-2)<=3*D
            assert v%3==2 and (v-2)*4**l<=2**c*3**(l-o)*(n-2)
            if 2**c*3**l*(n-2)<3*4**l:
                assert v==2
                coarse+=1
            if 2**c*3**(l-o)*(n-2)<3*4**l:
                assert v==2
                certificates+=1
                if len(first)<6:first.append([n,c,l,o,v])
            x=v
    return {"status":"PASS","initial_points":len(range(5,15000,3)),
            "max_blocks_per_initial_point":40,"stall_blocks":stalls,
            "two_tick_loops":loops,"all_even_loops":skips,
            "coarse_budget_capture_witnesses":coarse,"strict_budget_capture_witnesses":certificates,"first":first,
            "global_fate_inferred_for_censored_paths":False}


if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
