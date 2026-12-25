"""Exact native Gamma fold and collision receipt; no numerical normality claim."""
from fractions import Fraction as Q
import json
import collision as C

def run():
    critical=[C.critical_chart(n) for n in (4,8,13,20,32,64,128)]
    local=[]
    for r in (0,1,2,5,9):
        x=C.alpha(40)+2**r;y=x+2**(r+2)
        local.append(C.local_fold(x,y,40))
    fibers=[C.fold_fiber(n,y) for n,y in ((8,19),(10,63),(12,15),(32, C.U(73,32)),
                   (48,C.U(C.alpha(48),48)),(64,C.U(123456789,64)))]
    sums=[C.gauss_check(n,h,a) for n,h,a in ((7,3,0),(8,1,8),(9,5,3),(10,-15,32),(12,17,56))]
    arcs=[(Q(0),Q(1,16)),(Q(7,19),Q(1,9)),(Q(31,32),Q(1,8))]
    discrepancy=[C.complete_discrepancy(n,arcs) for n in (6,8,10,12)]
    actual=[C.knockout(s,N,k,H) for s,N,k,H in ((0,12,1,3),(11,9,2,4),(41,8,3,3))]
    mutant=C.odd_alignment_control(0,15,1)
    differencing=[C.differencing(s,N,k,h,R) for s,N,k,h,R in ((0,9,1,1,3),(13,7,2,3,2))]
    return C.V.S.serial(dict(scope="native dyadic exact fold and selected finite budget; near-collision limit OPEN",
                critical=critical,local=local,fibers=fibers,stationary=sums,
                complete_discrepancy=discrepancy,actual=actual,odd_alignment=mutant,differencing=differencing))
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,separators=(",",":")))
