"""Deterministic exact receipt for virtual and selected arithmetic vacuum distinctions."""
from fractions import Fraction as Q
import json
import vacuum as V

def run():
    endpoints=[V.endpoint_box(j,9) for j in (0,1,7,23,61,127)]
    signed=[V.lane_condition(j) for j in (0,7,31,127,1023)]
    adelic=[V.adelic(j,d) for j,d in ((0,4),(1,2),(7,11),(23,8),(61,10),(127,16))]
    motion=[V.critical_motion(s,k,j) for s,k,j in ((0,1,1),(0,1,31),(0,1,63),(0,1,127),(17,3,23))]
    boundary=[V.boundary_energy(s,N,k,low_depth=2) for s,N,k in
              ((0,12,1),(3,13,3),(29,10,2),(61,7,1))]
    branches=[V.branch_debt(b) for b in boundary]
    fibers=[]
    for b in boundary:
        p=next(p for row in b["rows"] for p in row["pairs"] if p["dyadic_depth"]>=2)
        fibers.append(V.fiber_vacuum(p["phase"],p["crt"]))
    gauges=[V.gauge(j,p) for j in (0,1,7,23,61,127) for p in (0,1,2,3)]
    refined=[V.refined_energy(31,8,2,p) for p in (0,1,2,3)]
    assert all(x["reference_error"]>y["reference_error"] for x,y in zip(refined,refined[1:]))
    fields=[V.virtual_field(q,J,H) for q,J,H in
            ((1,20,8),(16**9,2,8),(15*16**18,V.C.critical(15*16**18),32))]
    assert fields[0]["constant_residual_norm_squared_cap"]<Q(1,100)
    assert fields[1]["fixed_band_mass_cap"]<Q(1,100)
    assert fields[2]["nearest_band_mass_lower"]>0
    # A counterfeit has exact large binary orders while phases are near identity.
    locked=V.locked_binary(0,30,1,5)
    assert locked["count"] and locked["average_kernel"]>V.K0-Q(1,100)
    a,d=V.C.aperture(37)
    cov=V.vacuum_covariance(a,0,24,1,(1,2,3))
    cov["J"]=37;cov["source_partial"]=a;cov["source_unknown"]=[Q(),d]
    return V.S.serial(dict(scope="native relative-vacuum formation and exact virtual fiber cancellation; selected global coherence open",
                           endpoint=endpoints,source_condition=signed,adelic=adelic,
                           critical_motion=motion,boundary=boundary,branch_debt=branches,
                           virtual_fibers=fibers,gauges=gauges,refinement=refined,
                           virtual_fields=fields,locked_binary=locked,covariance=cov))
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,separators=(",",":")))
