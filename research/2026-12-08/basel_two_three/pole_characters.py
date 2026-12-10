"""Test full p-primary folded BBP numerators against Hensel-lifted pole characters."""
import json
from observer_modulus import LANES, fold, valuation


def lift(p, root, degree, complex_lane):
    modulus = p
    for _ in range(1,degree):
        new_modulus = modulus*p
        polynomial = root*root - 2*root + 2 if complex_lane else root*root - 2
        derivative = 2*root - 2 if complex_lane else 2*root
        root = (root - polynomial*pow(derivative,-1,new_modulus)) % new_modulus
        modulus = new_modulus
    return root


def fold_mod(length, n, modulus):
    result=[0]*length
    radial=1
    for r in reversed(range(length)):
        for j,w in LANES:
            a=(8*(n+r)+j)%length
            result[a]=(result[a]+radial*w)%modulus
        radial=16*radial%modulus
    return result


def check_one(p, length, n, single, root=0, complex_lane=False):
    # All the selected examples have a non-Wieferich first resonant period.
    degree = 1+valuation(length,p)
    modulus = p**degree
    assert pow(16,length,modulus)==1 and pow(16,length,p*modulus)!=1
    direct = fold_mod(length,n,modulus)
    if length<=128:
        nums, _=fold(length,n)
        assert [u%modulus for u in nums]==direct
    if single:
        alpha=lift(p,root,degree,complex_lane)
        assert pow(alpha,length,modulus)==1
        first=pow(alpha,8*n,modulus)*(alpha if complex_lane else -1)%modulus
        ratio=pow(alpha,-1,modulus)
        expected=[]
        for _ in range(length):
            expected.append(first)
            first=first*ratio%modulus
    else:
        expected=[-2*pow(2,4*n-a//2,modulus)%modulus if a%2==0 else 0
                  for a in range(length)]
    assert expected==direct
    assert len([v for v in direct if v%p==0])==(0 if single else length//2)
    return len(direct)


def main():
    totals={}
    for p,period,root,complex_lane in ((5,2,4,True),(37,9,7,True),(73,9,32,False)):
        n_cells=0
        for multiplier in (1,3,p,p*p):
            for n in (0,17):
                n_cells+=check_one(p,period*multiplier,n,True,root,complex_lane)
        totals[str(p)]=n_cells
    for p,period in ((3,4),(43,28)):
        n_cells=0
        for multiplier in (1,3,p,p*p):
            for n in (0,17):
                n_cells+=check_one(p,period*multiplier,n,False)
        totals[str(p)]=n_cells
    nums,_=fold(9)
    print(json.dumps({"fully_checked_cells":totals,"at_nine_37":[u%37 for u in nums],
        "at_nine_73":[u%73 for u in nums],
        "clock_and_precision_controls":"two authentic clocks; degree up to three"},indent=2))


if __name__=="__main__":
    main()
