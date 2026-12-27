"""Exact native lag and odd conductor witnesses."""
from fractions import Fraction as Q
import json
import decorrelation as D

def run():
    charts=[D.lag_chart(r,n) for r,n in ((1,16),(2,20),(4,40),(15,64),(48,128))]
    sums=[D.lag_complete(n,r,h) for n,r,h in ((5,2,1),(8,1,1),(9,4,3),(10,8,4),(6,16,2))]
    arcs=[D.antipode(j,r,n,h) for j,r,n,h in ((-3,1,12,1),(19,2,17,3),(37,8,23,4))]
    contrasts=[D.weighted_antipode(10,2,1,lambda j:Q(j%8,11)),
               D.weighted_antipode(10,2,1,lambda j:Q(j%5,13))]
    packets=[D.conductor_receipt(J,r) for J,r in ((17,0),(31,1),(53,4),(101,2),(169,3))]
    native_pairs=[D.pair_protection(*c) for c in ((0,1,1,22),(7,2,5,34),(19,3,4,59))]
    native_lags=[D.native_lag(*c) for c in ((0,16,1,1),(11,10,2,2),(32,9,3,3))]
    gram=[D.column_gram(0,12,1,1),D.column_gram(17,8,2,2)]
    parity=[D.parity(x,n) for x,n in ((Q(0),1),(Q(3,17),2),(Q(-13,91),3),(Q(1,2),4))]
    parity.extend(D.parity(p["crt"]["phaseodd"],2) for p in native_pairs)
    return D.V.S.serial(dict(scope="exact lag-fold complete cancellation; native odd conductor and parity; selected sign OPEN",
                              charts=charts,lag_sums=sums,antipodes=arcs,weighted_contrasts=contrasts,
                              prime_packets=packets,pairs=native_pairs,lags=native_lags,
                              parity=parity,parity_control=D.parity_control(),column_gram=gram))
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,separators=(",",":")))
