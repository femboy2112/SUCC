"""Direct selected numerator replay, independent of the completed-phase filter."""
import json
from fractions import Fraction as F
from math import lcm,isqrt
from pathlib import Path


def forcing(n):
    den=(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3)
    return F(120*n*n-89*n+16,den)


def distance(x):
    x %= 1
    return min(x,1-x)


def main():
    sizes=(79,211,298,299,312,313,559,560,810,811,1264,1370,1675,1676)
    x, H = F(0), 1
    nums=[0]
    history=[1]
    for n in range(1,2*max(sizes)):
        x=(16*x+forcing(n))%1
        H=lcm(H,3,2*n-1)
        nums.append((H*x).__floor__())
        history.append(H)
    expected=json.loads(Path(__file__).with_name("all_shell_tracking_receipt.json").read_text())
    exact=[]
    total=0
    for B in sizes:
        D=history[2*B-1]
        p=[k*(D//h) for k,h in zip(nums[B:2*B],history[B:2*B])]
        r=[forcing(n+1)/15 for n in range(B,2*B)]
        births=[0]
        for n in range(B+1,2*B):
            prime=all((2*n-1)%d for d in range(2,isqrt(2*n-1)+1))
            births.append(births[-1]+prime)
        common=F(1,B*B*B.bit_length())
        # Even the largest centered common-radius hit must satisfy this
        # uncentered necessary bound, by the monotonicity of the forcing.
        cap=(D*(r[0]-r[-1]+common)).__floor__()
        hits=[]
        wide=reverse=uncentered=0
        signed_total = signed_tracked = 0
        far_in_shell = 0
        for j in range(1,B):
            for i in range(j):
                if (births[j]-births[i])**5 <= B:
                    continue
                total+=1
                gap=p[j]-p[i]
                u=abs(gap)
                circular = min(u,D-u)
                # The exact signed kernel times the common odd denominator.
                signed = 16 * max(0, D - 16*circular) - D
                signed_total += signed
                far_in_shell += 1
                if circular>cap:
                    continue
                t=F(gap,D)
                h=j-i
                g=r[i]-r[j]
                small=h*common/B
                err=distance(t-g)
                wide+=err<=common
                reverse+=distance(t+g)<=small
                uncentered+=distance(t)<=small
                if err<=small:
                    signed_tracked += signed
                    hits.append([B+i,B+j])
        reference=[e['clocks'] for e in expected['exact_selected_pairs']
                   if e['shell_starts'][0]<=B<=e['shell_starts'][1]]
        assert sorted(hits)==sorted(reference)
        scale = 2 * 10**6
        denominator = D * B**2
        exact.append({"B":B,"unordered_far_pairs":far_in_shell,
                      "signed_far_floor_ppm":scale*signed_total//denominator,
                      "tracked_signed_floor_ppm":scale*signed_tracked//denominator,
                      "remaining_signed_floor_ppm":scale*(signed_total-signed_tracked)//denominator,"actual":sorted(hits),"common_ruler":wide,
                      "opposite_center":reverse,"uncentered":uncentered})
    assert any(d["actual"] for d in exact)
    assert any(len(d["actual"]) != d["opposite_center"] for d in exact)
    print(json.dumps({"direct_far_pairs":total,"shells":exact},indent=2))


if __name__ == "__main__":
    main()
